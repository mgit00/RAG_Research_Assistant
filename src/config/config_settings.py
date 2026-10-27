from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal
from pydantic import Field

'''
config_settings file 
reads .env from directory 
'''

# DONE 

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

    # fastapi 
    host: Literal[ "127.0.0.1", "0.0.0.0" ] = Field( 
        default = "127.0.0.1", 
        description= ' options are localhost or the any address')
    port: int = 8000 



    model_config = SettingsConfigDict(
        env_nested_delimiter = '__', 
        env_file='.env', 
        env_file_encoding='utf-8', 
        extra='ignore'
    )


    # # if wanting to uee subclasses basemodels for another settings option 
    # # putting as seperate .env for now- will keep env cleaner 
    # ''' 
    # can have mode : DeveloperSettings = DeveloperSettings() 
    # however, this means that the sub object/instance is spun up at the time the code script is loaded, not when basesettings class initally called 
    # if there are multiple calls of SettingsConfigDict, they all might end up mutating the same developersettings instance 
    # best practice is to spin up sub object at the time of ConfigSettings 
    # '''
    # developer_settings: DeveloperSettings = Field(default_factory = DeveloperSettings) 
    # # spins up new DeveloperSettings instance each time ConfigSettings is called 

    # user_settings: UserSettings= Field(default_factory= UserSettings) # default factory to get fresh object each time config settings is called 
    # # controlled by api endpoint user 
    # # spin up default for initial usage, and mutate as determiend by the api endpoint user 



#---- 
config_settings= ConfigSettings() # make instance, can be called from other files 

# python -m src.config.config_settings
