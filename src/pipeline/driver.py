'''
main driver 
'''
from src.pipeline.logger import make_logger
from src.pipeline.get_documents import GetDocuments 
import logging 
from src.utils.create_filepaths import make_filepaths
from src.ingestion.chunking import Chunking


QUERIES= [
            "retrieval augmented generation",
            "large language models",
            # "transformers",
            # "text embeddings",
            # "vector databases",
            # "LLM agents",
            # "RAG evaluation",
        ]

class Driver: 
    def __init__(self):
        pass 


    def start(self): 
        # create logger 
        make_logger()
        # grab logger, not meant to be called through instances from the creation 
        logger= logging.getLogger('main_logger')
        logger.debug('driver code started')

        # # set up personal api connection 
        # logger.debug('create api connection')
        # # no need to do this now

        '''
        make all filepaths
        '''
        make_filepaths()


        '''
        document ingestion
        ''' 
        logger.debug('do document ingestion')

        logger.debug('load documents')
        # get response from api, get raw pdf, and then process pdf 
        GetDocuments().driver(QUERIES) #.... 

        logger.debug('chunk text')
        # chunk the processed pdfs 
        Chunking().driver()


        logger.debug('vector embedding ')
        logger.debug('storage in vector database ')

        # do inference 
        '''
        inference
        '''

        # end 

        pass 