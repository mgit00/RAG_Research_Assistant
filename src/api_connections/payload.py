from pydantic import BaseModel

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
    ALL = 'all'

class SettingsConfig(BaseModel): 
    '''
    configuration for the code 
    note, need to instantate for it to work properly at all times 
    '''
    response_count: int = 1 # openalex api response count 

    chunk_size: int = 1500
    chunk_overlap: int= 200 

    chunking_method: ChunkingMethods = ChunkingMethods.SECTION_AWARE # instantiate with string eg. 'baseline'



    
