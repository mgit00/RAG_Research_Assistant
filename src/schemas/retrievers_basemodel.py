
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







    # tokenized_corpus: list[list[str]]

    # paper_id_plain: list[str] 
    # chunk_id : list[str] 
    # section: list[str]  | None # can be none if not using section aware chunker 

    # associated_queries: list[str] 


    # model_config = ConfigDict(arbitrary_types_allowed=True) # used for pydantic issue of not being able to verify retriever model type 


    # '''
    # the needed info is as follows: 
    #     tokenizations <- for adding and remaking model 

    #     metadata: 
    #         paper_id_plain <- for scoring the eval queries 
    #         chunk_id- contains the paper id and chunk index 
    #         section - might be none 

    #     associated queries <- track topics already asked 
    # '''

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