from fastapi import FastAPI

from src.config import config_settings
from src.api_connections.payload import UpdateSettings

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
    developerset= config_settings.developer_settings.model_dump()
    userset= config_settings.user_settings.model_dump()

    settings= {**developerset, **userset}
    return settings


@app.patch('/set_settings')
def set_model_settings(payload :UpdateSettings): 
    # mutate ... 

    update= payload.model_dump(exclude_unset=True) # drops valid optional keys that the user omitts from their request

    config_settings.user_settings = config_settings.user_settings.model_copy(update= update)# note values not validated, so it has to be done in UpdateSettings 
    # this method may cause issues with nested submodels by dropping unspecified fields 

    return get_model_settings()


# uvicorn src.utils.api:app 
# python -m uvicorn src.api_connections.api:app --port 8000




# python -m src.api_connections.api