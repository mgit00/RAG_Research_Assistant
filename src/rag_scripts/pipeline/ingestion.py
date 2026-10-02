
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