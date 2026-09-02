from pydantic_settings import BaseSettings, SettingsConfigDict

from RAG.utils.filepaths_enum import FilePaths

'''
config_settings file 
reads .env.example from src 
'''

class ConfigSettings(BaseSettings): 
    '''
    configuration settings and env variables loaded in 
    '''
    # scans OS system, then .env file, then secrets directory 
        # note "local OS system" or "environment variables,"  means variables stored in memory for the current terminal session (or the active IDE / Docker container)
        # system variable overrides .env file variables (in terminal)
    
    user_name: str 

    # folderpaths 
    filepaths: FilePaths = FilePaths.METADATA # default example

    # ingesting 
    openalex_api_url:str = "https://api.openalex.org/works"
    openalex_api_key: str 
    secure_ingestion : bool = False 

    # embedding model 
    embedding_model_name: str = "sentence-transformers/all-MiniLM-L6-v2"

    # fastapi 
    port: int = 8000 




    model_config = SettingsConfigDict(
        env_file='.env.example', 
        env_file_encoding='utf-8', 
        extra='ignore'
    )

config_settings= ConfigSettings() # make instance, can be called from other files 
