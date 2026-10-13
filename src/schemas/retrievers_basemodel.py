
'''
basemodel used in retriver 
'''

from pydantic import BaseModel
from rank_bm25 import BM25Okapi

class BM25Bundle(BaseModel): 
    model: BM25Okapi
    tokenized_corpus: list[list[str]]
    associated_queries: list[str]




# '''
# basemodel used for retrieval code
# '''
# from src.constants.methods import ChunkingMethods, TokenizationMethods, RetrievalMethods
# from src.schemas.ingestion_basemodel import Chunk

# from pydantic import BaseModel

# # TODO add basemodels if needed 
# # CALL: called by data_ingestion_driver 

# class RetrieverSpecs(BaseModel): 
#     '''
#     wrapper for creating retriever in data_ingestion_driver.py
    
#     tracks chunking, tokenizatioin, and retrival method
#     '''
#     chunking: ChunkingMethods
#     tokenization: TokenizationMethods
#     retrival: RetrievalMethods

#     tokenized_chunk: list[str]

#     chunk: Chunk 

# [ ]: delete 