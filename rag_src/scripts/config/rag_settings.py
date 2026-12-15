from pydantic_settings import BaseSettings, SettingsConfigDict

# DONE: create class which can be used for the customizable rag settings 
# CALL: from this py file import rag_settings 
# TODO: add more settings options as needed 

class RAGSettings(BaseSettings): 
    '''
    rag settings 
    it will be passed around in code 

    some of these settings will be the customizable rag settings 
    this means that the settings are not frozen 
    customization will be done with api endpoint, by the user 
    customizable keys are in payload.py
    '''

    response_count: int = 2 # default openalex api response count 

    limit_processing: int = 10 
    limit_chunking: int = 10 
    limit_retriver_updates : int= 10 

    chunk_size: int = 200
    chunk_overlap: int= 20 

    response_k : int = 1 
    retrival_k : int = 25 # retrieval count 

    rrf_constant: int = 60 

    cutoff_k: int = 500 
    crossencoder_cutoff_k: int= 25  # was 50, but bc section_aware_hybrid_retriever already achieves well with k= 20, this can be reduced 
        # this reduces latency by half 

    # model_config = SettingsConfigDict(
    #     frozen= False,
    #     env_nested_delimiter = '__', 
    #     env_file='.env.settings', 
    #     env_file_encoding='utf-8', 
    #     extra='ignore', # set to allow if wanted 
    #     validate_assignment=True # force validatation when a field is updated, good for api updates 
    # )



rag_settings = RAGSettings()
'''
settings can be imported 
updates are configured in payload.py 
updates can be done with ex: settings.response_count= 8
all updates are type validated
'''

# python -m config.rag_settings
# print(rag_settings.model_dump())