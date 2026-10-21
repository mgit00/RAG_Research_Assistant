
'''
basemodel used in retriver 
'''

from pydantic import BaseModel, ConfigDict
from rank_bm25 import BM25Okapi

from src.schemas.ingestion_basemodel import Chunk

import numpy as np 
from typing import Literal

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
