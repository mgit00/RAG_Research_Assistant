from pydantic import BaseModel, Field 

from enum import Enum

'''
this configures api payloads 
'''

class ChunkingMethods(str, Enum): 
    '''
    need str and enum so that serializing state/variable to json file 
    means that the string is saved rather then object description
    '''
    BASELINE= 'baseline'
    SECTION_AWARE= 'section_aware'

class SettingsConfig(BaseModel): 
    '''
    configuration setttings from the user 

    configuration for the code 
    note, need to instantate for it to work properly at all times 
    '''
    response_count: int = 5 # openalex api response count 

    chunk_size: int = 1500
    chunk_overlap: int= 200 

    # chunking_method: ChunkingMethods = ChunkingMethods.ALL # instantiate with string eg. 'baseline'
    # chunking_method: set[ChunkingMethods] = Field(..., min_length=1 ) # ... means default setting which indicates that this has to be provided by user 
    # chunking_method: set[ChunkingMethods] = Field(default_factory=set, min_length=1 ) # empty default 
    chunking_method: set[ChunkingMethods] = Field(default_factory=lambda: {ChunkingMethods.BASELINE}, min_length=1 ) # default of baseline, allowing for more choices 




    
# python -m src.api_connections.payload 
# rules = {'chunking_method': {'section_aware', 'baseline'}}
# sc= SettingsConfig(**rules)
# print(sc.model_dump())

# if ChunkingMethods.SECTION_AWARE in sc.chunking_method: 
#     print('here')