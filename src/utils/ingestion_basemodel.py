'''
holds all the pydantic base model classes for the ingestion pipeline  
'''
from typing import Any 
from pydantic import BaseModel , Field 

'''
document_loading 
'''

class OpenAlexPaper(BaseModel): 
    '''
    can be used in collect.py
    each paper with this structure in data/metadata/papers.jsonl 
    '''
    paper_id: str 
    title : str 
    doi: str 
    year: int 
    citation_count: int 
    openalex_url : str 
    first_pdf_url: str 
    source: str 
    locations: list |None = None 


class Document(OpenAlexPaper): 
    '''
    contains all info about paper after parsing 
    final info from document_loading 
    '''
    # from download 
    directory_raw_pdf: str 

    # from parser
    metadata: dict[str, Any ] |None  = Field(default_factory= dict) 
    pages : int 
    pdf_header : str 
    directory_processed_pdf: str |None =None 

    # from quality check 
    full_text: str 


class ParsedText(BaseModel):
    '''used in parser.py '''
    metadata: dict[str, Any ]= Field(default_factory= dict) 
    pages : int 
    pdf_header : str 
    parsed_text: str 




'''
chunking
'''
class Chunk(BaseModel): 
    chunk_id: str 
    paper_id: str 
    title: str 
    # authors: str[list]
    year: int | None = None 
    chunk_index: int 
    text: str 
    # section: int 
    # page_start: int 
    # page_end: int 
    # chunk_index: int # same as chunk id indexing 
    # source: str 

