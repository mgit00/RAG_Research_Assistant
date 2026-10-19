# '''
# main driver 
# '''
# from rag_scripts.pipeline.logger import make_logger
# from pipeline.ingestion import Ingestion
# import logging 
# from src.utils.create_filepaths import make_filepaths
# # FIXME delete file, not needed anymore 

# # [ ] migrate code over and remove 
# QUERIES= [
#             "retrieval augmented generation",
#             "large language models",
#             # "transformers",
#             # "text embeddings",
#             # "vector databases",
#             # "LLM agents",
#             # "RAG evaluation",
#         ]

# class Driver: 
#     def __init__(self):
#         pass 


#     def start(self, queries: list[str] = QUERIES): 
#         # create logger 
#         make_logger()
#         # grab logger, not meant to be called through instances from the creation 
#         logger= logging.getLogger('main_logger')
#         logger.debug('driver code started')

#         # # set up personal api connection 
#         # logger.debug('create api connection')
#         # # no need to do this now

#         '''
#         make all filepaths
#         '''
#         make_filepaths()


#         ''' 
#         ingestion = preparation 
#         documents are chopped up, converted into numbers (embeddings), and stored in a database
#             - done beforehand 
#         '''
#         logger.info('do document ingestion')

#         # get response from api, get raw pdf, and then process pdf 
#             # afterwards do chunking method (from settings )
#             # then embeddings are created and stored in database 
#         Ingestion().driver(queries)

#         '''
#         retrieval = search 
#         ask a question, and the system pulls the most relevant document chunks out of the database
#             - done at runtime 
#         '''
#         logger.info('do retrieval')


#         '''
#         inference = generation 
#         system hands your question plus the retrieved documents to the LLM
#         the LLM reads both and generates the final, natural-language answer
#             - done at runtime 
#         '''
#         logger.info('do inference')


#         pass 