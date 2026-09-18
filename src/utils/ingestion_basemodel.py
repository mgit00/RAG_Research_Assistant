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


class ParsedText(BaseModel):
    '''used in parser.py '''
    metadata: dict[str, Any ]= Field(default_factory= dict) 
    pages : int 
    pdf_header : str 
    text: str # changes from parsed text to quality-checked text as code progresses


class Document(OpenAlexPaper, ParsedText): 
    '''
    contains all info about paper after parsing 
    final info from document_loading 
    '''
    # from download 
    directory_raw_pdf: str 
    # from parser 
    directory_processed_pdf: str





'''
chunking
'''
# class Chunk(BaseModel): 
#     chunk_id: str 
#     paper_id: str 
#     title: str 
#     # authors: str[list]
#     year: int | None = None 
#     chunk_index: int 
#     text: str 
#     # section: int 
#     # page_start: int 
#     # page_end: int 
#     # chunk_index: int # same as chunk id indexing 
#     # source: str 

# class SectionAwareChunk(BaseModel): 
#     chunk_id: str 
#     paper_id: str 
#     title: str 
#     # authors: str[list]
#     year: int | None = None 
#     chunk_index: int 
#     text: str 

#     section: str 
#     page_start: int 
#     page_end: int 
#     chunk_index: int # same as chunk id indexing 
#     source: str 