# Steps 
- document ingestion 
- parsing 
- chunking 
- embedding generation 
- vector storage 

# Scripts 
A query is given to ingestion. 

The query is passed to Collect. 
    This collects responses from openalex api connection. 
    The responses are stored in data/metadata/papers.jsonl

Then each paper in the papers.jsonl is processed. 
    The raw paper is downloaded by downloader.py. -> data/raw
    The downlodaed paper is parsed by parser.py -> data/processed 
    The parsed paper is checked for quality in quality.py. 

# Notes 
At each step in processing, the paper can be taken out of corpus if the paper cannot be downloaded, safely parsed, or is found to be bad quality. 
In this case, the paper can be removed completely (secure_ingestion if wanted) and put into dead letter queue. -> data/dead_letter_queue


---- WORK ON THIS!!!!! 
when is it completely removed? dont want remnants of each step????? 
If paper cannot be downloaded, nothing is saved to disk. 
If paper cannot be parsed safely, then the downloaded paper is removed (and written over if secure ingestion is True)
If paper is of bad quality, then both the downloaded paper and processed paper are removed !!!!!!! 


# Flow 
collect and process are the main files to be called by driver 

query -> collect.py --> process.py 
    process.py is: downloader -> parser -> quality 