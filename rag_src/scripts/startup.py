import uvicorn 
# from api_framework.fastapi_setup import app # runs the script first before func below 

if __name__ == '__main__': 
    # working directory is app, due to containerization 

    # for local host, default host 
    # uvicorn.run("scripts.api:app", port=8000,  log_config = None,  reload=False) # current name # logging from uvicorn 

    # for docker image 
    uvicorn.run("scripts.api:app",host="0.0.0.0", port=8000,  log_config = None,  reload=False, timeout_keep_alive=1200, workers= 1) # current name # logging from uvicorn 
        # uvicorn.run(__name__+":app", log_config = None,  reload=False) # current name # logging from uvicorn 
    

# python -m scripts.startup