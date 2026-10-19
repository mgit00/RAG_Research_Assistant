

'''
this inherits from the abstract base class to create a base driver for the application 
'''

from src.pipeline.abc_driver import ABCDriver


from src.utils.create_filepaths import make_filepaths
from src.config.data_management import data_manager

from src.rag_scripts.data_ingestion.paper_db import PaperDB
from src.rag_scripts.inference.retrievers.bm25 import RetrieverBM25

from src.config.config_settings import config_settings
from src.config.rag_settings import rag_settings

from src.pipeline.ingestion import Ingestion

import logging 
import uvicorn

class AppStart(ABCDriver): 
    ''' 
    contains inheriting logger, makes files, api spin up code 

    # CALL: process of calling should be as follows 
        run_driver 
        api_spinup/ ingestion_phase/ ... / other workings .... 
        close_driver
    '''
    # init is inherted, logger comes along with it, no need to override init here
        # if choosing to override, use super() to get ahold of self.logger 
    def run_driver(self) -> None:
        '''
        spins up the start of the application 
        logger is already made 
        '''
        # .env and .env.settings are already read in 
        self.logger.info(f'.env files read into config and rag settings: \n username is {config_settings.user_name}, chunk size is {rag_settings.chunk_size}')

        # make filepaths 
        make_filepaths()

        # initalize the memory manager 
        self.open_data_manager()
        self.logger.info('all datamodels are opened up to main code')




        # spin up api connection 
        # self.api_spinup()
        # FIXME add the api.py endpoint 

    
    def close_driver(self) -> None: 
        '''
        this closes up the code lifecycle 
        '''
        self.close_data_manager()

        self.logger.info(' app is properly closed down')


    ### data managers ---- 
    # DONE: create open_data_manager for lifecycle where seen_papers db and retrievers are placed into working memory at start 
    def open_data_manager(self) -> None: 
        '''
        # TODO: can peridocically call close_data_manager, open_data_manager to sync working data model to disk data 
        this opens all the datamodels which will be used during code 
        use the data_manager instance to do all adjustments 
        '''

        # FIXME done in data_management, no need to do here 
        # # first get the proper references and also instantiate here 
        # pdb = PaperDB() 
        # # ret_bm25_baseline, ret_bm25_section_aware= RetrieverBM25(), RetrieverBM25() - no need to do, don
        # data_manager.paperdb_class= pdb
        # data_manager.retrieverbm25_class_baseline_chunking = ret_bm25_baseline
        # data_manager.retrieverbm25_class_section_aware_chunking = ret_bm25_section_aware



        # establish connections to data holders  
        # open and get db table 
        data_manager.paperdb_class.open_db()
        data_manager.paperdb_class.get_table() # NOTE: this has to be done only once here, no need to do again when inputing new rows

        # get or make bm25 retrievers 
            # baseline 
        data_manager.retrieverbm25_class_baseline_chunking.get_init_retriever()
            # section_aware 
        data_manager.retrieverbm25_class_section_aware_chunking.get_init_retriever()

        #TODO: add more as needed 
        
        pass 

    # DONE: create close_data_manager which closes up the connections of the working memory stored data 
    def close_data_manager(self) -> None: 
        '''
        this closes all the datamodels which were be used during code 
        use the data_manager instance to do all adjustments 
        ensure that the updated data in working memory is used to update disk data 
        '''
        # close db to free up memory 
        data_manager.paperdb_class.close_db()

        # save bm25 retriever to preserve updates 
        data_manager.retrieverbm25_class_baseline_chunking.save_retriever()
        data_manager.retrieverbm25_class_section_aware_chunking.save_retriever()

        # TODO: add more as needed 
        pass 

    # TODO: figure out how to easily periodically save the updated data files so that work is not lost if rag crashes during code 
    # def periodical_updates(self): 
        # pass 


    ### main internal code controllers ---- 
    def api_spinup(self) -> None: 
        '''
        create the endpoint that the user can use to interact with the application
        careful with calling this function 
        uvicorn.run() is a blocking call, code pauses here forever until the server stops
            running other background things while the server runs is not possible unless threading is used 
            FIXME learn more about threading.Thread or multiprocessing.Process 

        # TODO: when it comes to dockerization, use CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"] 
        '''
        self.logger.info(f'using fastapi host {config_settings.host} at port {config_settings.port} ')

        uvicorn.run(
            'src.rag_scripts.api_connections.api:app', # NOTE: this format requires that this file be called from src. ... as py module 
            host = config_settings.host, 
            port = config_settings.port, 
            reload = False 
        )


    # TODO: figure out connection to ingestion driver 
    def ingestion_phase(self, queries: list[str]): 
        ingestion = Ingestion(queries) # give queries to get retriver updated 

        ingestion.run_driver()
        self.logger.info('ingestion phase for queries complete')

        
        
    # TODO: retrieval phase 
    def retrieval_phase(self): 
        pass 




# QUERIES= [
#             "retrieval augmented generation",
#             "large language models",
#             # "transformers",
#             # "text embeddings",
#             # "vector databases",
#             # "LLM agents",
#             # "RAG evaluation",
#         ]
# ap= AppStart()
# ap.run_driver()
# ap.api_spinup()
# ap.ingestion_phase(QUERIES)

# d= AppStart().run_driver()
# python -m src.pipeline.app_start
