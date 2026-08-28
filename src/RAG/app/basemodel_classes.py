'''
holds all the pydantic base model classes for src 
'''
from typing import Any 
from pydantic import BaseModel , Field 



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
    locations: list |None = None 

class ParsedTextInfo(BaseModel): 
    '''used in parser.py'''
    full_pdf_path : str 

    # attributes from PdfReader 
        # note: default factory, otherwise the empty mutable dict can be shared across each instance created 
    metadata: dict[str, Any ] = Field(default_factory= dict) 
    pages : int 
    pdf_header : str 


class Document(BaseModel): 
    '''
    can be used on process.py 
    each document with this strcutre in data/processed/'paperid'.pdf
    '''
    paper_id: str 
    title: str 
    year: int 
    authors: str|list  # from metadata 
    doi: str 
    num_pages: int 
    text: str 



