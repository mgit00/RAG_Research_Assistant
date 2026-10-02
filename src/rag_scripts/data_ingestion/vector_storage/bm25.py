'''
this retriever is the classical lexical retrieval algo
it matches on terms, not concepts 
    as a result, it is usefule for technical literature eg. LoRA
'''

# from src.rag_scripts.data_ingestion.embedding_generation.tokenizer import Tokenizer
# from src.evaluation.queries import EvaluationQuery
# from src.schemas.ingestion_basemodel import Chunk
# from config.user_settings import ChunkingMethods, TokenizationMethods

import logging
from rank_bm25 import BM25Okapi
import json 
from pathlib import Path 

# FIXME: connect to data_ingestion_driver, change how it is initialized 
# CALL: should be called only once ??? 
class RetrieverBM25:
    '''
    creates retriever 
    initialization creates the ranker 
    ''' 
  
    def __init__(self) -> None:
        '''
        ranker to be made at initialization 
        '''
        self.logger = logging.getLogger('main_logger')

        # # lateint from create_bm25 
        # self.bm25, self.all_chunks, self.tokenized_texts= self.create_bm25(corpus_path, chunking_method, tokenization_method)

    def create_bm25(self, tokenized_chunks: list[list[str]]) -> BM25Okapi: 
        # FIXME: how to add sets of toeknized chunks to existing ranker st. db grows 
        bm25 = BM25Okapi(tokenized_chunks) # make ranker 
        return bm25 
        

    # def __init__(self, corpus_path: Path, 
    #                 chunking_method: ChunkingMethods, 
    #                 tokenization_method: TokenizationMethods):  


    # def create_bm25(self, corpus_path: Path, 
    #                 chunking_method: ChunkingMethods, 
    #                 tokenization_method: TokenizationMethods) -> tuple[BM25Okapi, list[Chunk], list[list[str]]]: 
    #     '''
    #     index chunks and create ranker from it 
    #     does so on the state of user settings.chunking_method 
    #     if the chunking method is changed, call this function again to recreate bm25 
    #     '''
    #     # load chunks from specified directory 
    #     all_chunks = [] 
    #     tokenized_chunks = []

    #     for path in corpus_path.glob('*.jsonl'): 
    #         # load file as dictionary 
    #         with open(path, 'r' ) as file: 
    #             # laod file as dictionary 
    #             data_dict = json.load(file) 
    #             chunk = Chunk(**data_dict) # convert to chunk for ease 
    #         all_chunks.append(chunk) 

    #         tokenized= Tokenizer.apply_tokenization(method= tokenization_method, text = chunk.text_chunk)
    #         tokenized_chunks.append(tokenized)

    #     # chunks and associated tokenized text is created now 
    #     # make the ranker now 
    #     bm25 = BM25Okapi(tokenized_chunks)
    #     return bm25, all_chunks, tokenized_chunks

 

    # def retrieve(self, eval_query: EvaluationQuery) -> list[tuple[float, Chunk]]:
    #     '''retrieve ranked chunks'''
    #     # tokenize query 
    #     tokenized_query= Tokenizer.simple(eval_query.query)
    #         # tokenize here, rather than in EvaluationQueries so that different tokenization techniques can be used 

    #     scores = self.bm25.get_scores(tokenized_query)

    #     # get associated chunks from scores 
    #     # bind scores to chunk instance (scores, chunk instance)
    #     sorted_chunks = sorted(zip(scores, self.all_chunks ), key= lambda x: x[0], reverse= True )

    #     return sorted_chunks



# python -m src.retrieval.bm25 


