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
    first_pdf_url: str 
    source: str 
    # locations: list |None = None 

class ParsedTextInfo(BaseModel): 
    '''used in parser.py'''
    full_pdf_path : str # raw pdf 

    # attributes from PdfReader 
        # note: default factory, otherwise the empty mutable dict can be shared across each instance created 
    metadata: dict[str, Any ] = Field(default_factory= dict) 
    pages : int 
    pdf_header : str 


class Document(OpenAlexPaper, ParsedTextInfo): 
    '''
    can be used on process.py 
    each document with this strcutre in data/processed/'paperid'.pdf
    '''
    full_text: str 
    full_processed_pdf_path: str 



