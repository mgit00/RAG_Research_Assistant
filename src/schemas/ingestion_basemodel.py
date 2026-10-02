'''
holds all the pydantic base model classes for the ingestion pipeline 
holds templates which specify exactly how data must be organized, formatted, and validated 
'''
from typing import Any 
from pydantic import BaseModel , Field 

'''
document_loading 
'''

# DONE : document ingestion complete 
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


class Document(ParsedText, OpenAlexPaper ): # reversed order because pydantic inheritance rules 
    # earlier classes override later classes, so earlier classes are read last  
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
class Chunk(BaseModel): 
    '''
    should have flexibility to be section aware or not
    '''
    chunk_id: str # paper id and chunk index 
    chunk_index: int 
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


# TODO: can use another basemodel inheriting from Chunk to track tokenized text 
    
    

