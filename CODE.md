# directory set up 
.
├── CODE.md
├── DockerFile
├── README.md
├── data
│   └── metadata
│       └── papers.jsonl
├── requirements.txt
├── src
│   ├── api_connections
│   │   ├── api.py
│   │   ├── openalex.py
│   │   └── payload.py
│   ├── config.py
│   ├── inference
│   ├── ingestion
│   │   ├── chunking_methods
│   │   │   ├── baseline_chunker.py
│   │   │   └── section_aware_chunker.py
│   │   ├── collect.py
│   │   ├── processing_paper
│   │   │   ├── downloader.py
│   │   │   ├── parser.py
│   │   │   ├── process.py
│   │   │   └── quality.py
│   │   └── vector_embedding.py
│   ├── logger.log
│   ├── pipeline
│   │   ├── driver.py
│   │   ├── inference.py
│   │   ├── ingestion.py
│   │   ├── logger.py
│   │   └── retrieval.py
│   ├── retrieval
│   ├── settings.py
│   └── utils
│       ├── create_filepaths.py
│       ├── filepaths_enum.py
│       ├── helper.py
│       └── ingestion_basemodel.py
└── tests
    ├── test_chunking.py
    ├── test_collect.py
    ├── test_document_loading.py
    ├── test_driver.py
    ├── test_ingestion.py
    └── test_setup.py


## workflow: 
ingestion portion are mainly done 
    gets api call 
    downloads pdf, parses pdf, cleans/quality-checks pdf 
    chunks pdf 
work on embeddings now 



# terminal commands 
tree -I "*.pyc|__pycache__|.venv|env|venv"
python -m pytest tests/test_setup.py -sv 
    -s means --capture=no, see print statements 
    -sv means capture=no and verbose 
    -x means stop after first failure 
uvicorn src.utils.api:app OR python -m uvicorn src.api_connections.api:app

