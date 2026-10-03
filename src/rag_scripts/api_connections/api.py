from fastapi import FastAPI

from src.config.app_settings import app_settings 
from src.schemas.payload import UpdateSettings

# TODO: add lifecycle for api app 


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
def get_model_settings(): 
    settings= app_settings.user_settings.model_dump()
    return settings


@app.patch('/set_settings')
def set_model_settings(payload :UpdateSettings): 
    # mutate app_settings.user_settings  
    
    # grab validated data 
    updates= payload.model_dump(exclude_unset=True) # drops valid optional keys that the user omitts from their request

    # user settings is not frozen 
        # so no need to use model_copy and reassign new object to app_settings 
        # can also do overwriting attribute reference on the app settings class with a brand-new, safely validated instance if frozen 
        # app_settings.user_settings = app_settings.user_settings.model_copy(update= update) # note values validated, even thrugh it is already done in UpdateSettings 
    for update, new_val in updates.items(): # there are few updates so it is ok to do this
        setattr(app_settings.user_settings, update, new_val)  # app_settings.user_settings.update= new_val
        
    return get_model_settings()




# --- 

# uvicorn src.utils.api:app 
# python -m uvicorn src.rag_scripts.api_connections.api:app --port 8000


# python -m src.api_connections.api