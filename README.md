# RAG_SEC_Filing_Research_Assistant
RAG has 2 phases: 
ingestion 
inference 

### ingestion 
document loading 
chunking 
vector embedding 
storage in vector database 

### inference 
query embedding 
vector retrieval (search) - R
reranking 
promp augmentation -A
generation -G


# NOTES 
## current parsing quality 
PDF extraction: good
Section headings: very good
Two-column ordering: poor 
References: noisy





















to use, create adjust the .env.example file in src- or add one in src. 


# TBD 
process st. : 
Eventually our metadata should look approximately like:

{
  "paper_id": "https://openalex.org/W123",
  "title": "...",
  "year": 2024,
  "doi": "https://doi.org/...",
  "citation_count": 142,
  "pdf_url": "...",
  "source": "openalex"
}




# directory 




- src 
    - contains data, RAG, tests 

RAG
- contains py files 

tests 
- contains py files to test files in RAG 

data
- created by RAG py files 
- contains documents 
    - metadata 
    - raw pdfs 
    - processed pdfs 




# command line 
command line runs from src 

### python command 
python -m RAG.app.del
python -m tests.test_ingest

### pytest 
python -m pytest tests/test_del.py
python -m pytest tests/test_del.py --collect-only

run with python -m so that import package issue doens't appear 

# TBD 
- requirements.txt from conda freeze 
