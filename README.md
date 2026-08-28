# RAG_SEC_Filing_Research_Assistant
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


# ingestion 
## getting search query data 
to ingest files, i have to connect to openalex. 
this is done with collect.py. 
collect.py calls openalex.py for api connection. 
then, for each query, it gets the search results and places into papers.json file. 

## working with pdf from the search query 
from the query results, the pdf path is taken, and downloaded with download.py 
then, the pdf's text is extracted (safely st it is deleted if needed)
the text quality is judged by quality.py
the calls to download, parser, quality are controlled by process.py  


# command line 
command line runs from src 

### python command 
python -m RAG.app.del
python -m RAG.ingestion.openalex

### pytest 
python -m pytest tests/test_del.py
python -m pytest tests/test_del.py --collect-only

run with python -m so that import package issue doens't appear 

# TBD 
- requirements.txt from conda freeze 
