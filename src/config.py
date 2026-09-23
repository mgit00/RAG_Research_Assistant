from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel, Field



class DeveloperSettings(BaseModel): 
    '''
    I want there to be optional developer settings 
    
    this class should be basemodel, not basesettings, as it will be a subclass in configsettings
    the best way to keep these in config settings is to nest the variables within .env 
        this requires the use of env_nested_delimiter in SettingsConfigDict
    using basemodel rather than dataclass to allow for data validation 
    '''
    readable_processed_pdf:  bool = False 
    readable_chunks: bool = False 



'''
config_settings file 
reads .env from directory 
'''
class ConfigSettings(BaseSettings): 
    '''
    configuration settings from the env 

    configuration settings and env variables loaded in 
    '''
    # scans OS system, then .env file, then secrets directory 
        # note "local OS system" or "environment variables,"  means variables stored in memory for the current terminal session (or the active IDE / Docker container)
        # system variable overrides .env file variables (in terminal)
    
    user_name: str 
    # mode 
    ''' 
    can have mode : DeveloperSettings = DeveloperSettings() 
    however, this means that the sub object/instance is spun up at the time the code script is loaded, not when basesettings class initally called 
    if there are multiple calls of SettingsConfigDict, they all might end up mutating the same developersettings instance 
    best practice is to spin up sub object at the time of ConfigSettings 
    '''
    developing_mode: DeveloperSettings = Field(default_factory = DeveloperSettings) 
    # spins up new DeveloperSettings instance each time ConfigSettings is called 

    # user settings 
        # controlled by api endpoint user 
        # spin up default for initial usage, and mutate as determiend by the api endpoint user 
    

    # ingesting 
    openalex_api_url:str = "https://api.openalex.org/works"
    openalex_api_key: str
    secure_ingestion : bool = False 

    # embedding model 
    embedding_model_name: str = "sentence-transformers/all-MiniLM-L6-v2"

    # fastapi 
    port: int = 8000 




    model_config = SettingsConfigDict(
        env_nested_delimiter = '__', 
        env_file='.env', 
        env_file_encoding='utf-8', 
        extra='ignore'
    )




config_settings= ConfigSettings() # make instance, can be called from other files 
