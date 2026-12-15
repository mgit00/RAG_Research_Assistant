# TODO: do # python base image 

FROM python:3.10 

# have to change working directory, not a flat layout 
WORKDIR /rag_src 
# image directory to be creates 

# add requirements 
    # note .yml is best used by conda, switch to pip with .txt file 
COPY ./rag_src/requirements.txt /rag_src/requirements.txt
# copy from current directory to within the image 

# do installatiion of libraries 
    # --no-cache-dir since no need to cache inside 
    # pip install will be run once in the container, so keeping cache is taking uncessary space 
    # prevents bloated image 
# lightweight CPU-only PyTorch first (~200 MB instead of ~2.5 GB)
RUN pip install --no-cache-dir torch --extra-index-url https://download.pytorch.org/whl/cpu
RUN pip install --no-cache-dir -r /rag_src/requirements.txt # awslambdaric #  mangum 
    # awslambdaric (required so images run on AWS Lambda)
    # mangum so that the aws json can interact with fastapi 

# have to add python path, since commands should be run base directory of code 
    # note file structure creaed by below command: code/api_framework/main.py
ENV PYTHONPATH "${PYTHONPATH}:/rag_src/"


# add python code to image , rebuild is easy 
COPY ./rag_src/ /rag_src/
# COPY app/ . #  . means /code -- or 

EXPOSE 8000 

# # with lambda, there is no 8000 portl like regular web server 
#     # lambda spins up special internal http
#     # awslambdaric is needed as bridge for code 
#     # entrupoint  = every time the contiainer tarts, do this exact command of going to the 
#     # full path of the python interpreter inside the docker image 
#     # and "-m", "awslambdaric" runs awslambdaric as the script 
# # entry point and command work together 
# # first lambda will have existing CMD, second will override it but keep the entry point 
# ENTRYPOINT [ "/usr/local/bin/python", "-m", "awslambdaric" ]

# # point to default handler 
# CMD ['src.api.api_handle'r]
CMD ["python", "-m", "scripts.startup"] 