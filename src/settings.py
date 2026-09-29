'''
settings for RAG system 
can be updated by the API interactions

uses configuration from payload.py
'''

from pydantic import BaseModel, Field
from enum import Enum 

class FilePaths(str,Enum): # inherit str to make environment string parsing error-free 
    '''
    tracks all the filepaths in an easily accessible way 
    '''
    # HOLD= 'hold' # default value for config settings
    #     # need this since i cannot assign the class itself as a default value 
    #     # rest of vars will still be accessible 
        
    METADATA= 'data/metadata'
    RAW_PDFS= 'data/raw'

    DEAD_LETTER_QUEUE= 'data/dead_letter_queue'

    PROCESSED_PDFS = 'data/processed'
    PROCESSED_PDFS_READABLE= 'data/processed/readable'

    CHUNKS = 'data/chunks'
    CHUNKS_READABLE = 'data/chunks/readable'
    SECTION_AWARE_CHUNKS = 'data/section_chunks'
    SECTION_AWARE_CHUNKS_READABLE = 'data/section_chunks/readable'
  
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

    filepaths= FilePaths # alias the enum class for easier reference 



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
    # chunking_method: set[ChunkingMethods] = Field(default_factory=lambda: {ChunkingMethods.BASELINE}, min_length=1 ) # default of baseline, allowing for more choices 
    chunking_method: ChunkingMethods = ChunkingMethods.BASELINE

    tokenization_method: TokenizationMethods= TokenizationMethods.SIMPLE
    # retrival_k : int = 5 
    


# python -m src.settings 

# us= UserSettings(chunking_method = {'section_aware'})
# print(us.model_dump())