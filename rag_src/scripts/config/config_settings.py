from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal
from pydantic import Field
from pathlib import Path 

'''
config_settings file 
reads .env from directory 
'''

# DONE 

BASE_DIR = Path(__file__).cwd().parent # resolve for current file, cwd for current working dir, which is rag_src 

class ConfigSettings(BaseSettings): 
    '''
    configuration settings from the env 
    configuration settings and env variables loaded in 
    '''
    # scans OS system, then .env file, then secrets directory 
        # note "local OS system" or "environment variables,"  means variables stored in memory for the current terminal session (or the active IDE / Docker container)
        # system variable overrides .env file variables (in terminal)
    
    user_name: str 
    

    # ingesting 
    openalex_api_url:str = "https://api.openalex.org/works"
    openalex_api_key: str
    secure_ingestion : bool = False 

    # embedding model 
    embedding_model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    crossencoder_model_name: str= "cross-encoder/ms-marco-MiniLM-L-6-v2"

    # api key 
    openai_api_key: str 
    temperature : float = 0.0

    # fastapi 
    host: Literal[ "127.0.0.1", "0.0.0.0" ] = Field( 
        default = "127.0.0.1", 
        description= ' options are localhost or the any address')
    port: int = 8000 



    model_config = SettingsConfigDict(
        # env_nested_delimiter = '__', 
        env_file='.env', 
        env_file_encoding='utf-8', 
        extra='ignore', 
    )



#---- 
config_settings= ConfigSettings() # make instance, can be called from other files 

# python -m config.config_settings
# print(config_settings.model_dump)
