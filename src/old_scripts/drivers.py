
# # TODO: make app start up pipeline 
# # TODO: make ingestion driver pipeline 
# # TODO: make retrieval pipeline 

# # CALL: given queries/topics, ensure the returned papers are in the retriever 
# # TODO handle different chunker, tokenization, and retriever creation 

# '''
# start with querying openalex 
# '''
# # FIXME del file, not needd anymore 
# from src.utils.logger import make_logger 
# from src.utils.create_filepaths import make_filepaths

# from src.config.config_settings import config_settings
# from src.config.rag_settings import rag_settings


# import logging 
# import uvicorn




# class Drivers: 
#     def __init__(self) -> None:
#         # make logger 
#         make_logger()
#         self.logger= logging.getLogger('main_logger')

#         self.app_start()


#     def app_start(self) -> None : 
#         '''
#         spins up the start of the application 
#         logger is already made 
#         '''
#         # .env and .env.settings are already read in 
#         self.logger.info(f'.env files read into config and rag settings: \n username is {config_settings.user_name}, chunk size is {rag_settings.chunk_size}')

#         # make filepaths 
#         make_filepaths()

#         # spin up api connection 
#         # self.api_spinup()
#         # FIXME add the api.py endpoint 
        

#     def api_spinup(self) -> None: 
#         '''
#         create the endpoint that the user can use to interact with the application
#         careful with calling this function 
#         uvicorn.run() is a blocking call, code pauses here forever until the server stops
#             running other background things while the server runs is not possible unless threading is used 
#             FIXME learn more about threading.Thread or multiprocessing.Process 

#         # TODO: when it comes to dockerization, use CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"] 
#         '''
#         self.logger.info(f'using fastapi host {config_settings.host} at port {config_settings.port} ')

#         uvicorn.run(
#             'src.rag_scripts.api_connections.api:app', # NOTE: this format requires that this file be called from src. ... as py module 
#             host = config_settings.host, 
#             port = config_settings.port, 
#             reload = False 
#         )

#     # TODO: figure out connection to ingestion driver 



# from pydantic import validate_call

# from tqdm import tqdm 
# from src.rag_scripts.data_ingestion.collect import Collect
# from src.schemas.ingestion_basemodel import OpenAlexPaper, Document
# from src.constants.filepaths import FilePaths


# from src.rag_scripts.data_ingestion.document_ingestion.downloader import Downloader
# from src.rag_scripts.data_ingestion.document_ingestion.parser import Parser 
# from src.rag_scripts.data_ingestion.document_ingestion.quality import Quality

# class IngestionDriver: 
#     '''
#     driver for the ingestion phase of the rag
#     '''
#     def __init__(self) -> None:
#         self.logger= logging.getLogger('main_logger')

#         self.downloader = Downloader()
#         self.parser = Parser()
#         self.quality = Quality()
 
#     def get_papers
#     # TODO: save the procesed paper - doc ingestion driver 
#     @validate_call
#     def process_paper(self, paper: OpenAlexPaper) -> Document | None : 
#         '''
#         given the openalexpaper info:  
#             download the paper 
#             parse paper
#             do quality check for paper 
#             if all is passed, add to live letter queue and save to disk as processed/paper_id
#             otherwise, add to deadletterqueue

#         downloading, parsing, quailty check all have breakpoints 
#             - may need to break because unable to download from network 
#             - may need to break because paper text is dangerous/invalid 
#             - may need to break because paper text is bad quality 
#         '''

#         # download and save to disk 
#         raw_pdf_path = self.downloader.driver(paper.paper_id, paper.first_pdf_url)
#         if not raw_pdf_path: 
#             self.logger.debug(f'download failed for {paper.paper_id}')
#             return 

#         # parse 
#         parsedtext = self.parser.driver(raw_pdf_path)
#         if not parsedtext: 
#             self.logger.debug(f'text extraction failed for {paper.paper_id}')
#             return

#         # now, raw pdf path and ParsedText exist
#         # see if the text is worth keeping 

#         # quality check 
#         cleaned_text = self.quality.clean_text(parsedtext.text)
#         if not self.quality.good_quality(cleaned_text): 
#             # bad quality text, discard 
#             self.logger.debug(f'bad quality parsed text for {paper.paper_id}')
#             return 
#         # text is worth keeping 
        
#         # make Document 
#         document = Document(**paper.model_dump(),
#                             **parsedtext.model_dump(), 
#                             directory_raw_pdf=str(raw_pdf_path), 
#                             directory_processed_pdf= FilePaths.PROCESSED_PDFS.value +'/'+ paper.paper_id.split(sep= '/')[-1] + '.jsonl')

        
#         return document 











#     def query_openalex(self, queries:list[str]  ) -> list[OpenAlexPaper]: 
#         '''
#         ingestion phase of the system 
#         '''
#         # CALL given queries, processes info into retriever data storage 

#         # query openalex 
#         # TODO: if the query is out of bounds for topic, figure out what to do- will this automatically be handled by not enough info response?

#         collect = Collect()
#         paper_responses = collect.driver(queries) 
#         collect.write_collected_papers(paper_responses) # save responses to papers.jsonl
        

#         # pass each unprocessed paper to paper_processor 
#         for openalexpaper in tqdm(paper_responses, desc= 'Ingestion Progress'): 
#             self.paper_processor(openalexpaper)

#     ### ingestion phases 
#     def paper_processor(self, paper: OpenAlexPaper) -> : 
#         '''
#         # CALL: given paper, returns fulltext 
#         process each paper 
#         download
#         parse 
#         quality check 
#         save to disk 

#         downloading, parsing, quailty check all have breakpoints 
#             - may need to break because unable to download from network 
#             - may need to break because paper text is dangerous/invalid 
#             - may need to break because paper text is bad quality 
#         '''

#         pass 


# d= Drivers()


# # python -m src.rag_scripts.pipeline.drivers
