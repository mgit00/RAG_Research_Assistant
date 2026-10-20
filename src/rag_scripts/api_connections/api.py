from fastapi import FastAPI

from src.config.rag_settings import rag_settings
from src.schemas.payload import UpdateSettings

from src.pipeline.app_start import AppCalls

# TODO: add lifecycle for api app 
# TODO: add command to update corpus 


# calling from terminal is filepath: FastAPI app name --> uvicorn app.api:app 
app = FastAPI(
    title = 'RAG for Research', 
    description=' Retrieval Augmented Generation', 
    version= '0.1.0' # labels application, doesn't change routing
    # to change routing, use API router
)

@app.get('/')
def base_check(): 
    return 'connected to app'

@app.get('/health')
def check_health(): 
    info={
        'status': 'good', 
        'project': app.title, 
        'version': app.version, 
        # 'pydantic_settings': settings, 
    }
    return  info 

@app.get('/get_settings')
def get_rag_settings(): 
    settings= rag_settings.model_dump()
    return settings



@app.patch('/update_settings')
def update_rag_settings(payload: UpdateSettings): 
    ''' 
    this updates the rag settings basemodel 
    '''
    # NOTE: keep the reference to rag_settings as defined by the rag_settings.py file 
    # to do this, update the fields one by one 
        # this can be done since frozen is false 
    # otherwise, the settings will have to be re-initalized with the updated dict data 
    
    filtered_payload = payload.model_dump(exclude_unset=True )
    # NOTE: exclude unset different than exlude none 
        # if null is specified by user, then the payload model dump still includes it when exclude unset is kept true 
        # if exlude none is used, then the key doesn't show up in model dump 

    for key, updated_value in filtered_payload.items(): 
        setattr(rag_settings, key, updated_value) # same as rag_settings.key= updated value 

    return get_rag_settings() 

@app.post('/retrieval/querying')
def retrieval_query(query: str): 



# @app.post('/ingestion/grow_corpus')
# def ingestion_grow_corpus(queries: list[str] = ["retrieval augmented generation"] ): 
#     '''
#     this is used for the ingestion part of the rag model 
#     normally, the rag retrivers will be periodically updated with new data
#         # TODO: periodically update corpus 
#     but i want the user to be able to manually force this update with their own queries 
#         # TODO: ? excess functionality? eventually phase this st. the updates are done with the queries in memory
#     '''
#     # FIXME, figure out how to deal with muli users, error from threads: sqlite3.ProgrammingError: SQLite objects created in a thread can only be used in that same thread. 

#     # given list of queries and rag_settings alredy present, call the ingestion pipeline 

#     print(queries)
#     AppCalls.ingestion_phase(queries)
    
#     return queries 
    
# FIXME data management opening and closing in fastapi 
    

# --- 

# uvicorn src.utils.api:app 
# python -m uvicorn src.rag_scripts.api_connections.api:app --port 8000 --reload

# python -m src.api_connections.api