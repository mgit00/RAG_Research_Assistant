from pydantic import BaseModel, Field 

from src.settings import ChunkingMethods 
'''
this configures api payloads 

references UserSettings from settings.py as well 
    the endpoint can mutate the settings 
'''

class UpdateSettings(BaseModel): 
    '''
    new info, which is used to mutate config_settings
    '''
    model_config = {
        "extra": "ignore"  # ensures extra junk keys are silently discarded
    }

    response_count: int | None = None 
    chunk_size: int| None = None 
    chunk_overlap: int| None = None 
    chunking_method: None | set[ChunkingMethods] = None 


