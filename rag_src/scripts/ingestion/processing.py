


import logging 
from pathlib import Path 
import json 
from tqdm import tqdm 


from scripts.data_management.paper_db import paper_table_instance
from scripts.utils.schemas import OpenAlexPaper, Document
from scripts.ingestion.steps.downloader import Downloader
from scripts.ingestion.steps.parser import Parser
from scripts.ingestion.steps.quality import Quality
from scripts.config.rag_settings import rag_settings

class Processing: 
    '''
    this file takes the paper table db and looks for papers which havent been processed yet 
        they are in the queried status 

    then, the processing is applied 
        downloading
        parsing
        quality checks 
        
    afterwards, the rows in the data are adjusted to include whether or not the paper was processed well 
        it will say success_processing or failutre_processing 
        if success, then the row will have the full text/metadata column populated 
    '''
    # TODO 
    # get all the paper info which is in status 'queried' 
        # convert back to openaledpaper 
        # do processing 

    def __init__(self) -> None:
        self.logger= logging.getLogger('main_logger')

    def driver(self): 
        self.process(self.grab_unprocessed())
        return 


    def grab_unprocessed(self) -> list[OpenAlexPaper]: 
        '''
        this gets the papers in the paper table database which are in status 'queried' 
        '''
        if not paper_table_instance.connection: 
            raise Exception('code called connection when it wasnt defined ')
        
        # open up cursor 
        cursor = paper_table_instance.connection.cursor()

        # get the rows which are of status queried 
        command = f"""SELECT * FROM {paper_table_instance.db_name}
                WHERE status = 'queried'
                LIMIT {rag_settings.limit_processing} """ 

        queried = cursor.execute(command).fetchall() # fetchall for rows rather than cursor object 
        cursor.close()

        current_set = []
        # convert the rows into the basemodel form 
        for (status, paper_id, title, doi, year, citation_count, openalex_url, first_pdf_url, source, metadata, pages, pdf_header, text) in queried: 
            openalexpaper= OpenAlexPaper(
                paper_id=paper_id,
                title=title,
                doi=doi,
                year=year,
                citation_count=citation_count,
                openalex_url=openalex_url,
                first_pdf_url=first_pdf_url,
                source=source,
            )

            current_set.append(openalexpaper)

        return current_set


    def process(self, paper_responses: list[OpenAlexPaper]) -> list[Document]: 
        '''
        this function takes the openalex papers and makes documents out of it 
        this will then be used to update the db 
        '''


        full_texts= [] # list of Document objects
        
        # NOTE the successful or failed tag will be used in the paper_db to track seen papers 
        seen_papers = [] # dictionary

        # opening and getting db table is done in app_start with data_management.py 

        for paper in tqdm(paper_responses, desc= 'Ingestion Progress: extract full text'): 
            # it is automatic that skip processing paper if it is already seen by rag, check if in db 
                # this is because paper_responses is already filtered to unprocessed 

            # since there are many steps to extracting the full text, use another driver 
            create_document= ProcessPaper(paper)
            document= create_document.run_driver()  

            if document: # ensure that a document can be processed from url link 
                # save document if wanted  
                
                # place to documents list 
                full_texts.append(document)

                # track this:  metadata TEXT, 
                                # pages INTEGER, 
                                # pdf_header TEXT, 
                                # text TEXT
                                # and paper id as primary key 
                row_data = {'status': 'successful_document', 
                            'paper_id': paper.paper_id, 'metadata':json.dumps(document.metadata), 
                            'pages': document.pages, 'pdf_header': document.pdf_header, 
                            'text': document.text}
                seen_papers.append(row_data)
            else: 
                self.logger.warning(f'{paper.paper_id} in dlq, it cannot be downloaded and processsed ')


                row_data = {'status': 'failed_document', 
                            'paper_id': paper.paper_id, 'metadata':None, 
                            'pages': None, 'pdf_header': None, 
                            'text': None}
                seen_papers.append(row_data)
  


            self.logger.debug(f'text extracted from {paper.paper_id}')
        # now, all the papers which are not previously inserted into corpus, are put through processing 
        # if possible, the full text is extracted and put into Document object 
        # either way, the success of the text extraction is noted in SeenPapersInfo object 
        # update db with this info, and continue onto Document chunking phase 

        # update db with currently seen papers
        paper_table_instance.batch_update_documents(seen_papers)

        return full_texts


class ProcessPaper: 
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

        self.logger= logging.getLogger('main_logger')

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
                            directory_raw_pdf=None, 
                            directory_processed_pdf= None)
        
        return document 
            


