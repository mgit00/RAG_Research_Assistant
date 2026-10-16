

'''
this inherits from the abstract base class to create a base driver for the application 
'''

from src.pipeline.abc_driver import ABCDriver


from src.utils.create_filepaths import make_filepaths

from src.config.config_settings import config_settings
from src.config.rag_settings import rag_settings

from src.pipeline.ingestion import Ingestion

import logging 
import uvicorn

class AppStart(ABCDriver): 
    ''' 
    contains inheriting logger, makes files, api spin up code 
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

        # spin up api connection 
        # self.api_spinup()
        # FIXME add the api.py endpoint 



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

        temp = ingestion.run_driver()
        self.logger.info('ingestion phase for queries complete')

        for t in temp: 
            print(t.paper_id)

        # TODO work on placing documents in chunker 

        
    # TODO: retrieval phase 
    def retrieval_phase(self): 
        pass 

QUERIES= [
            "retrieval augmented generation",
            "large language models",
            # "transformers",
            # "text embeddings",
            # "vector databases",
            # "LLM agents",
            # "RAG evaluation",
        ]
ap= AppStart()
ap.run_driver()
ap.api_spinup()
ap.ingestion_phase(QUERIES)

# d= AppStart().run_driver()
# python -m src.pipeline.app_start
