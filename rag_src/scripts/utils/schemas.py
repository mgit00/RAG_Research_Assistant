'''
holds all the pydantic base model classes for the ingestion pipeline 
holds templates which specify exactly how data must be organized, formatted, and validated 
'''
from typing import Any, Literal
from pydantic import BaseModel , Field , ConfigDict

from rank_bm25 import BM25Okapi
import numpy as np 


'''
document_loading 
'''

# [x] : document ingestion complete 
class OpenAlexPaper(BaseModel): 
    '''
    can be used in collect.py
    each paper with this structure in data/metadata/papers.jsonl 
    '''
    paper_id: str 
    title : str = ''
    doi: str = ''
    year: int = 0 
    citation_count: int = 0 
    openalex_url : str = ''
    first_pdf_url: str 
    source: str = ''
    locations: list |None = None 


class ParsedText(BaseModel):
    '''used in parser.py '''
    metadata: dict[str, Any ]= Field(default_factory= dict) 
    # for paper db, dict object cant be directly handled use json.dumps and loads to get dict back from str 
    pages : int 
    pdf_header : str 
    text: str # changes from parsed text to quality-checked text as code progresses


class Document(ParsedText, OpenAlexPaper ): # reversed order because pydantic inheritance rules 
    # earlier classes override later classes, so earlier classes are read last  
    '''
    contains all info about paper after parsing 
    final info from document_loading 
    '''
    # from download 
    directory_raw_pdf: str |None 
    # from parser 
    directory_processed_pdf: str|None 





'''
chunking
'''
class Chunk(BaseModel): 
    '''
    should have flexibility to be section aware or not
    '''
    chunk_id: str # paper id and chunk index (and type of chunking)
    chunk_index: int 
    chunk_method: Literal['baseline', 'section_aware']
    text_chunk: str 
    
    # section metadata (none for section unaware chunking)
    section: str | None = None 
    # page_start: int |None = None 
    # page_end: int |None = None 

    # paper metadata 
    paper_id: str 
    title : str 
    doi: str 
    year: int 
    citation_count: int 
    # authors: str[list]
    source: str 


    
    

'''
retrievers
'''
class BM25Bundle(BaseModel): 
    model: BM25Okapi
    tokenized_corpus: list[list[str]]
    chunks_metadata: list[Chunk]
    associated_queries: list[str] 

    model_config = ConfigDict(arbitrary_types_allowed=True) # used for pydantic issue of not being able to verify retriever model type 

class DenseRetrieverBundle(BaseModel): 
    '''
    this is not a base model class, it will just be a regular class which 
    is easily used to track the components of the model 
    '''
    model_name: Literal["sentence-transformers/all-MiniLM-L6-v2"] 
    embeddings: np.ndarray
    chunks_metadata: list[Chunk] 

    model_config = ConfigDict(arbitrary_types_allowed=True)


'''
api
'''

class UpdateSettings(BaseModel): 
    '''
    new info, which is used to mutate config_settings
    '''
    model_config = {
        "extra": "forbid"  # can use ingnore too, this ensures extra junk keys are silently discarded
        # forbid raises error 
    }

    response_count: int = 2
    limit_processing: int = 10 
    limit_chunking: int = 10 
    limit_retriver_updates : int= 10 

    chunk_size: int = 200
    chunk_overlap: int= 20 

    retrival_k : int = 25 # retrieval count 

    rrf_constant: int = 60 

    cutoff_k: int = 500 
    crossencoder_cutoff_k: int= 20



###----

# class SeenPapersInfo(BaseModel): 
#     '''
#     table format is: 
#     CREATE TABLE IF NOT EXISTS papers (
#         db_id INTEGER PRIMARY KEY AUTOINCREMENT, 
#         status TEXT, 
#         paper_id TEXT UNIQUE, 
#         title TEXT, 
#         doi TEXT, 
#         year INTEGER, 
#         citation_count INTEGER, 
#         openalex_url TEXT, 
#         first_pdf_url TEXT, 
#         source TEXT
#         )
#     '''
#     status : Literal['successful', 'failed'] 
#     paper_id: str 
#     title : str 
#     doi: str 
#     year: int 
#     citation_count: int 
#     openalex_url : str 
#     first_pdf_url: str 
#     source: str 