
'''
this driver deals with the ingestion step 
will inherit from the abc driver class 

since ingestion requires a lot of coordination, the code is 
best maintained by using sub-drivers within this ingestion driver 
'''

from src.rag_scripts.pipeline.abc_driver import ABCDriver

from src.rag_scripts.data_ingestion.collect import Collect

from tqdm import tqdm 

class Ingestion(ABCDriver): 
    '''
    ingestion step driver 
    collects papers from openalex query 
    then for each paper, 
        downloads, parses, and does quality check 
        this step is further controlled by another driver for better code organization 

    # TODO: more steps to add like chunking, tokenization, and retriver formation 
    '''
    def __init__(self, queries: list[str]) -> None:
        super().__init__()

        self.logger.info('entered the ingestion driver')
        self.collect = Collect()

        self.queries = queries 


    def run_driver(self) -> None:
        '''
        ingestion phase is walked through here 
        '''
        # CALL: given a list of queries when init, add the info to the retrievers 

        # TODO: if the query is out of bounds for topic, figure out what to do- will this automatically be handled by not enough info response?
        
        # collect the papers from openalexquery 
        collect = Collect()
        paper_responses = collect.driver(self.queries) 
        collect.write_collected_papers(paper_responses) # save responses to disk at papers.jsonl
        
        # there is now a list of papers which should be processed 
            # this includes: downloading, parsing, and quality check
            # from this processed, the full text will be extracted 
        full_texts= [] # list of Document objects 
        for paper in tqdm(paper_responses, desc= 'Ingestion Progress'): 
            # since there are many steps to extracting the full text, use another driver 
            create_document= CreateDocument(paper)
            document= create_document.run_driver()  

            if document: # ensure that a document can be processed from url link 
                # save document 
                create_document.save_document(document)
                # place into live letter queue 
                pass # TODO 
            else: 
                self.logger.warning(f'{paper.paper_id} in dlq, it cannot be downloaded and processsed ')
                # place into dead letter queue 
                pass # TODO 
            # 



from src.schemas.ingestion_basemodel import OpenAlexPaper, Document
from src.constants.filepaths import FilePaths

from src.rag_scripts.data_ingestion.document_ingestion.downloader import Downloader
from src.rag_scripts.data_ingestion.document_ingestion.parser import Parser 
from src.rag_scripts.data_ingestion.document_ingestion.quality import Quality

from pathlib import Path 
import json 

class CreateDocument(ABCDriver): 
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




# FIXME remove code below 















# from src.ingestion.collect import Collect
# from rag_scripts.data_ingestion.document_ingestion.process import Process 

# from rag_scripts.data_ingestion.chunking.baseline_chunker import BaselineChunker 
# from rag_scripts.data_ingestion.chunking.section_aware_chunker import SectionAwareChunker 

# from config.config_settings import config_settings
# from config.user_settings import ChunkingMethods

# from schemas.ingestion_basemodel import OpenAlexPaper
# from src.utils.helper import append_json_dict
# from config.user_settings import FilePaths

# from tqdm import tqdm
# import logging 
# from pathlib import Path 

# # XXX migrate code over and remove 

# class Ingestion: 
#     '''
#     this class sees through: 
#         pulling papers from openalex api 
#         downloading them 
#         processing and doing a quality check on them 
#         chunking them 
#             either with baseline or section-aware chunker 
#     '''
#     def __init__(self):
#         self.logger = logging.getLogger('main_logger')
#         self.collect = Collect()
#         self.process = Process()
#         self.baseline_chunker= BaselineChunker()
#         self.section_aware_chunker= SectionAwareChunker()



#     def driver(self, queries: list[str]) -> None : 
#         '''
#         driver for ingestion 
#         if the paper cannot be ingested properly, place metadata in dead letter queue
#         '''
#         # get all the OpenAlexPapers 
#         paper_responses = self.collect.driver(queries)
#         for paper in tqdm(paper_responses, desc= 'Ingestion Progress'): 
#             # download and process the paper 
#             document= self.process.driver(paper)
#             if not document : 
#                 self.logger.warning(f'{paper.paper_id} cannot be downloaded and processsed ')
#                 # add this to dead letter queue 
#                 self.dead_letter_queue(paper)
#                 return 
#             self.logger.info(f'{paper.paper_id} is successfully downloaded and processsed to {document.directory_processed_pdf}')


#             # chunk the text 
#             self.logger.debug('chunking text')
#                 # choose mode 
        
#             if ChunkingMethods.BASELINE == config_settings.user_settings.chunking_method : 
#                 self.baseline_chunker.driver(document)
#                 pass 

#             if ChunkingMethods.SECTION_AWARE == config_settings.user_settings.chunking_method : 
#                 self.section_aware_chunker.driver(document)
#                 pass 

#             self.logger.debug('chunking done for document')




#     def dead_letter_queue(self, paper: OpenAlexPaper ) -> None: 
#         ''' add paper to .jsonl file for later analysis '''
#         append_json_dict(info = paper.model_dump(), path = Path(FilePaths.DEAD_LETTER_QUEUE + '/ingestion_DLQ.jsonl'))
#         self.logger.info(f'{paper.paper_id} placed into ingestion dead letter queue')
#         return 