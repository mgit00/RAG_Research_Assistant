
'''
basemodel used in retriver 
'''

from pydantic import BaseModel, ConfigDict
from rank_bm25 import BM25Okapi

from src.schemas.ingestion_basemodel import Chunk

class BM25Bundle(BaseModel): 
    model: BM25Okapi
    tokenized_corpus: list[list[str]]
    chunks_metadata: list[Chunk]
    associated_queries: list[str] 

    model_config = ConfigDict(arbitrary_types_allowed=True) # used for pydantic issue of not being able to verify retriever model type 


# class RetrieverScoring(BaseModel): 
#     retriever: str 
