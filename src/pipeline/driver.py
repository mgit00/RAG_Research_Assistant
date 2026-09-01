'''
main driver 
'''
from src.pipeline.logger import make_logger
from src.pipeline.get_documents import GetDocuments 
import logging 
from src.utils.create_filepaths import make_filepaths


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
        # call get_documents
        GetDocuments().driver() #.... 

        # do inference 

        # end 

        pass 