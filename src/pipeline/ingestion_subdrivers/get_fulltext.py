'''
pipeline driver to query and process full text 
pipeline sub driver to get full text from url
''' 


from src.pipeline.abc_driver import ABCDriver
from src.config.data_management import data_manager

from src.schemas.db_basemodel import SeenPapersInfo
from src.schemas.ingestion_basemodel import OpenAlexPaper, Document
from src.constants.filepaths import FilePaths

from src.rag_scripts.data_ingestion.collect import Collect

from src.rag_scripts.data_ingestion.document_ingestion.downloader import Downloader
from src.rag_scripts.data_ingestion.document_ingestion.parser import Parser 
from src.rag_scripts.data_ingestion.document_ingestion.quality import Quality

from pathlib import Path 
import json 
from tqdm import tqdm 


# TODO: make GetFulltext class. collects from openalex and applies ProcessPaper to each paper 

class GetFulltext(ABCDriver): 
    '''
    # CALL getfulltext with queries supplied, get back list of documents 
    ingestion step driver, give the queries to get processed paper 
    collects papers from openalex query 
    then for each paper, 
        downloads, parses, and does quality check 
        saves the document to disk 
    '''
    def __init__(self, queries: list[str]) -> None:
        # NOTE can use super().__init__() here now, fixed reinits logger issue in parent class 
        super().__init__()
        self.logger.info('entered the ingestion driver')

        self.queries = queries 


    def run_driver(self): 
        '''
        collects papers to be downloaded 
        then downloads and parses the papers 
        '''
        # TODO: if the query is out of bounds for topic, figure out what to do- will this automatically be handled by not enough info response?
        
        # DONE collect the papers from openalexquery 
        collect = Collect()
        paper_responses = collect.driver(self.queries) 
        collect.write_collected_papers(paper_responses) # save responses to disk at papers.jsonl
        self.logger.info(f'{len(paper_responses)} collected for queries: {self.queries}')


        # DONE there is now a list of papers which should be processed to extract full text 
            # this includes: downloading, parsing, and quality check
            # from this processed, the full text will be extracted 
        documents= self.process_paper_responses(paper_responses)
        if not documents: 
            self.logger.info(f'no full text extracted documents, retreivers have no update to be done')
            return # if there are no extracted texts, exit ingestion
        self.logger.info(f'all full text documents extracted out of paper responses from queries set')

        return documents 

    def process_paper_responses(self, paper_responses: list[OpenAlexPaper]) -> list[Document]: 
        '''
        process paper to get full text 
        update seen_papers database as needed 
        '''
        full_texts= [] # list of Document objects
        
        # NOTE the successful or failed tag will be used in the paper_db to track seen papers 
        seen_papers = [] # 

        # opening and getting db table is done in app_start with data_management.py 

        for paper in tqdm(paper_responses, desc= 'Ingestion Progress: extract full text'): 
            # skip processing paper if it is already seen by rag, check if in db 
            seen = data_manager.paperdb_class.search(paper.paper_id)

            if seen != None: # so that paper has already been seen by rag 
                self.logger.warning(f'paper {seen[1]} already seen by corpus, status: {seen[2]}')
                continue 


            # since there are many steps to extracting the full text, use another driver 
            create_document= ProcessPaper(paper)
            document= create_document.run_driver()  

            if document: # ensure that a document can be processed from url link 
                # save document 
                create_document.save_document(document)
                # place to documents list 
                full_texts.append(document)
                # add seen_papers entry, place into live letter queue 
                # seen_papers.append(SeenPapersInfo(
                #     paper_id = paper.paper_id, 
                #     status= 'successful', 
                #     url= paper.first_pdf_url, doi= paper.doi, year= paper.year, citation_count=paper.citation_count
                # ))
                seen_papers.append(SeenPapersInfo(**{'status':'successful'}, **paper.model_dump()))
            else: 
                self.logger.warning(f'{paper.paper_id} in dlq, it cannot be downloaded and processsed ')
                # add seen_papers entry, place into dead letter queue 
                # seen_papers.append(SeenPapersInfo(
                #     paper_id = paper.paper_id, 
                #     status= 'failed', 
                #     url= paper.first_pdf_url, doi= paper.doi, year= paper.year, citation_count=paper.citation_count
                # ))
                seen_papers.append(SeenPapersInfo(**{'status':'failed'}, **paper.model_dump()))

            self.logger.debug(f'text extracted from {paper.paper_id}')
        # now, all the papers which are not previously inserted into corpus, are put through processing 
        # if possible, the full text is extracted and put into Document object 
        # either way, the success of the text extraction is noted in SeenPapersInfo object 
        # update db with this info, and continue onto Document chunking phase 

        # update db with currently seen papers
        data_manager.paperdb_class.batch_insert_papers(seen_papers)

        return full_texts


# TODO: change to ProcessPaper class 
class ProcessPaper(ABCDriver): 
    '''
    # CALL: given paper, extracts fulltext 
    process each paper 
        download
        parse 
        quality check 
        save to disk 
    '''

    def __init__(self, paper: OpenAlexPaper) -> None:
        '''
        instantiating with paper will automatically do all processes needed 
        '''
        super().__init__()

        self.paper = paper 

        self.logger.info(f'driver processing paper {paper.paper_id}')

        self.downloader = Downloader()
        self.parser = Parser()
        self.quality = Quality()
        

    def run_driver(self) -> None| Document :
        '''
        downloading, parsing, quailty check all have breakpoints 
            - may need to break because unable to download from network 
            - may need to break because paper text is dangerous/invalid 
            - may need to break because paper text is bad quality 
        '''
        paper = self.paper

        # TODO: check if paper should be processed in the first place- has it already been inserted into letter queue???

        # download and save to disk 
        raw_pdf_path = self.downloader.driver(paper.paper_id, paper.first_pdf_url)
        if not raw_pdf_path: 
            self.logger.debug(f'download failed for {paper.paper_id}')
            return 

        # parse 
        parsedtext = self.parser.driver(raw_pdf_path)
        if not parsedtext: 
            self.logger.debug(f'text extraction failed for {paper.paper_id}')
            return

        # now, raw pdf path and ParsedText exist
        # see if the text is worth keeping 

        # quality check 
        cleaned_text = self.quality.clean_text(parsedtext.text)
        if not self.quality.good_quality(cleaned_text): 
            # bad quality text, discard 
            self.logger.debug(f'bad quality parsed text for {paper.paper_id}')
            return 

        
        # text is worth keeping, can return a non null value 
        
        # make Document 
        document = Document(**paper.model_dump(),
                            **parsedtext.model_dump(), 
                            directory_raw_pdf=str(raw_pdf_path), 
                            directory_processed_pdf= FilePaths.PROCESSED_PDFS.value +'/'+ paper.paper_id.split(sep= '/')[-1] + '.jsonl')
        
        return document 
         

    def save_document(self, document: Document) -> None: 
        path = Path(document.directory_processed_pdf)
    
        # can also use write json dict from helper.py 
        with open(path, 'w', encoding = 'utf-8') as file: # write wipes exisitng info, otherwise use append 'a'
            # file.write(json.dumps(document.__dict__, indent = 4) )
            file.write(json.dumps(document.model_dump(), indent = 4) ) # ensures preserved order 
        return 

