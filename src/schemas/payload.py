from pydantic import BaseModel 

'''
this configures api payloads 

references UserSettings from settings.py as well 
    the endpoint can mutate the settings 
'''

# TODO add as necessary 
class UpdateSettings(BaseModel): 
    '''
    new info, which is used to mutate config_settings
    '''
    model_config = {
        "extra": "forbid"  # can use ingnore too, this ensures extra junk keys are silently discarded
        # forbid raises error 
    }

    response_count: int | None = None 
    chunk_size: int| None = None 
    chunk_overlap: int| None = None 
    retrival_k: int|None = None 


