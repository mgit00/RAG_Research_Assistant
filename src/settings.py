'''
settings for RAG system 
can be updated by the API interactions

uses configuration from payload.py
'''

from pydantic import BaseModel, Field
from enum import Enum 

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



class ChunkingMethods(str, Enum): 
    '''
    need str and enum so that serializing state/variable to json file 
    means that the string is saved rather then object description
    '''
    BASELINE= 'baseline'
    SECTION_AWARE= 'section_aware'

class TokenizationMethods(str, Enum): 
    SIMPLE= 'simple'

class UserSettings(BaseModel): 
    '''
    configuration setttings from the user 

    configuration for the code 
    note, need to instantate for it to work properly at all times 
    '''
    response_count: int = 2 # default openalex api response count 

    chunk_size: int = 1500
    chunk_overlap: int= 200 

    # chunking_method: ChunkingMethods = ChunkingMethods.ALL # instantiate with string eg. 'baseline'
    # chunking_method: set[ChunkingMethods] = Field(..., min_length=1 ) # ... means default setting which indicates that this has to be provided by user 
    # chunking_method: set[ChunkingMethods] = Field(default_factory=set, min_length=1 ) # empty default 
    chunking_method: set[ChunkingMethods] = Field(default_factory=lambda: {ChunkingMethods.BASELINE}, min_length=1 ) # default of baseline, allowing for more choices 

    tokenization_method: TokenizationMethods= TokenizationMethods.SIMPLE
    # retrival_k : int = 5 
    


# python -m src.settings 

# us= UserSettings(chunking_method = {'section_aware'})
# print(us.model_dump())