# '''
# settings for RAG system 
# can be updated by the API interactions

# uses configuration from payload.py
# '''
# from pydantic_settings import BaseSettings, SettingsConfigDict

# from enum import Enum 



# # FIXME: removed from use 

# # [x] : reads from env.settings 
# class UserSettings(BaseSettings): 
#     '''
#     configuration setttings from the user 

#     i intend for it to be adjusted with api user input 
#         user_settings = app_settings.user_settings.model_copy(update= update) can assign directly 
#         however, this bypasses top-level root validators and only runs field-level validation on the child
#         which is fine for this app 

#     if using basemodel: 
#         this class should be basemodel, not basesettings, as it will be a subclass in configsettings
#         the best way to keep these in config settings is to nest the variables within .env 
#             this requires the use of env_nested_delimiter in SettingsConfigDict
#         using basemodel rather than dataclass to allow for data validation 
#     '''
#     response_count: int = 2 # default openalex api response count 

#     chunk_size: int = 1500
#     chunk_overlap: int= 200 

#     retrival_k : int = 5 

#     model_config = SettingsConfigDict(
#         frozen= False,
#         env_nested_delimiter = '__', 
#         env_file='.env', 
#         env_file_encoding='utf-8', 
#         extra='ignore'
#     )

#     # if referencing methods: 
#     # chunking_method: ChunkingMethods = ChunkingMethods.ALL # instantiate with string eg. 'baseline'
#     # chunking_method: set[ChunkingMethods] = Field(..., min_length=1 ) # ... means default setting which indicates that this has to be provided by user 
#     # chunking_method: set[ChunkingMethods] = Field(default_factory=set, min_length=1 ) # empty default 
#     # chunking_method: set[ChunkingMethods] = Field(default_factory=lambda: {ChunkingMethods.BASELINE}, min_length=1 ) # default of baseline, allowing for more choices 

    
# #---- 
# # user_settings= UserSettings() # way to access the user settings --- WANT IT TO BE AMENDED BY PAYLOAD .... 


