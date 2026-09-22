'''
settings for RAG system 
can be updated by the API interactions

uses configuration from payload.py
'''

from src.api_connections.payload import SettingsConfig
from pydantic import validate_call

class SettingsManager: 
    '''
    call SettingsManager.settings to get current settings 
    '''
    def __init__(self) -> None:
        self.settings = SettingsConfig()

    @validate_call
    def update(self, new_values: dict ) -> None: 
        ''' merge the old settings with updated values '''
        new = {**self.settings.model_dump(), **new_values} # updates old values 
        self.settings= SettingsConfig(**new) # no need to recreate instance, updates it 
        return 



settings_manager = SettingsManager() # instance to keep in memory 
# call this to mutate settings as api needs 
