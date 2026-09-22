# directory set up 
├── CODE.md : code info 
├── DockerFile
├── README.md : project info 
├── data : data folder 
├── requirements.txt
├── src -- script files 
│   ├── config.py: settings file 
│   ├── inference: inference folder 
│   ├── ingestion: ingesting documents folder 
│   │   ├── chunking.py
│   │   └── document_loading: load from api 
│   │       ├── collect.py: collect urls from api 
│   │       ├── downloader.py: download pdfs given url 
│   │       ├── parser.py: parse downloaded pdf 
│   │       └── quality.py: check parsed pdf quality 
│   ├── pipeline: keeps all pipeline calling scripts 
│   │   └── ingest.py
│   └── utils: variable classes, others 
│       ├── filepaths_enum.py
│       └── ingestion_basemodel.py
            api connection .... 
            openalex connection.... 
│
│
└── tests -- files for testing 


## workflow: 
call ingest.py 
    calls document loading: 



# terminal commands 
tree -I "*.pyc|__pycache__|.venv|env|venv"
python -m pytest tests/test_setup.py -sv 
    -s means --capture=no, see print statements 
    -sv means capture=no and verbose 
    -x means stop after first failure 
uvicorn src.utils.api:app OR python -m uvicorn src.api_connections.api:app

