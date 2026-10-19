'''
this retriever is the classical lexical retrieval algo
it matches on terms, not concepts 
    as a result, it is usefule for technical literature eg. LoRA
'''

# from src.rag_scripts.data_ingestion.embedding_generation.tokenizer import Tokenizer
# from src.evaluation.queries import EvaluationQuery
# from src.schemas.ingestion_basemodel import Chunk
# from config.user_settings import ChunkingMethods, TokenizationMethods

from src.constants.filepaths import FilePaths 
from src.schemas.retrievers_basemodel import BM25Bundle
from src.schemas.ingestion_basemodel import Chunk

from src.rag_scripts.data_ingestion.tokenizer import Tokenizer


import logging
from rank_bm25 import BM25Okapi
import pickle 
from pathlib import Path 

import pandas as pd 

# move to inference file 
# FIXME: connect to data_ingestion_driver, change how it is initialized 
# CALL: should be called only once ??? add to spin up?
class RetrieverBM25:
    '''
    creates retriever 
    initialization creates the ranker 

    note there is no dynamic adding to bm25 retriever, so this has to be more carefully managed 
    ''' 
  
    def __init__(self) -> None:
        '''
        ranker to be made at initialization 
        '''
        self.logger = logging.getLogger('main_logger')
        self.retriever_file = f'{FilePaths.RETRIEVERS}/BM25.pkl'

        self.current_bundle= None # init later in get_init_retriever()


        # TODO: initialize the retriever, ensure it is saved 
        # DONE: as batchs of tokenized chunks come in, add them to the retriever<- requires reading and writing back into same file 
        # TODO: track associated queries along with bundle 
            # bundle the model, corpus, and queries 

    def get_init_retriever(self)-> None : 
        ''' 
        if no retriever exists, it is created 
        otherwise, the existing retriever is given 
        '''
        if Path(self.retriever_file).is_file(): 
            self.current_bundle = self.load_retriver() 
            return 
        else: 
            # create empty retriver 
            # NOTE: model = BM25Okapi, 
            
            bundle = BM25Bundle(model= BM25Okapi([['placeholder']]), # DONE [] corpus can cause dif by 0 issus if calling statistics on empty retriever, can create placeholder [['placeholder']]
                                tokenized_corpus=[], # no placeholder here, want placeholder to be wiped when inserting first corpus bunndle
                                chunks_metadata= [], # list of CHunks 
                                associated_queries=[])
            
            self.current_bundle = bundle 
            # save the empty retriever 
            self.save_retriever()
            return  

    ### helper functions 
    def save_retriever(self) -> None :
        with open(self.retriever_file, 'wb') as retriever_file: 
            pickle.dump(self.current_bundle, retriever_file) 
        return 

    def load_retriver(self) -> BM25Bundle: 
        with open(self.retriever_file, 'rb') as retriver_file: 
            bundle = pickle.load(retriver_file)

        return bundle  


    ### processing functions 
    def update_retriever(self, new_chunks : list[Chunk], new_queries: list[str]) -> None: 
        '''
        grabs the existing bm25 retriver and adds data to it 
        the code supports reindexing multiple times throughout the code process without mistracking the disk data 
        the amended/reindexed ranker is resaved at the end of the cycle 
        '''

        # first tokenize the chunks 
        tokenized = [Tokenizer.simple(chunk.text_chunk) for chunk in new_chunks ]

        # then, update the retriever 
        updated_tokenizations = self.current_bundle.tokenized_corpus + tokenized 

        self.current_bundle.model = BM25Okapi(updated_tokenizations)
        self.current_bundle.tokenized_corpus = updated_tokenizations
        self.current_bundle.chunks_metadata.extend(new_chunks)
        self.current_bundle.associated_queries.extend(new_queries)

        self.logger.debug(f'bm25 retrievr updated for queries: {new_queries}')
        return 



    # FIXME can del 
    # def ingestion_reindex(self, new_chunks: list[Chunk], new_queries: list[str]) -> None: 
    #     '''
    #     grabs the existing bm25 retriver and adds data to it 
    #     the code supports reindexing multiple times throughout the code process without mistracking the disk data 
    #     the amended/reindexed ranker is resaved at the end of the cycle 
    #     '''
    #     # the chunks should be moved into dict format so that it is easy to pass in and out of retriever 

    #     tokenizations = [] # list of str, tokenized chunks 
    #     metadata = [] # list of dict, metadata 

    #     for chunk in new_chunks: 
    #         tokenizations.append(Tokenizer.simple(chunk.text_chunk))
    #         metadata.append(chunk.model_dump())

    #     new_corpus = self.current_bundle.tokenized_corpus + tokenizations
    #     # turn metadata into its own df 
    #     new_metadata = pd.concat([self.current_bundle.metadata, pd.DataFrame(metadata)], 
    #                              ignore_index = True) # resets index starting from 0  

    #     # now, update the model bundle 
    #     # update the bm25 model contained in the bundle 
    #     self.current_bundle.model = BM25Okapi(new_corpus) 
    #     # extend lists for corpus and queries 
    #     self.current_bundle.tokenized_corpus= new_corpus 
    #     self.current_bundle.metadata= new_metadata
    #     self.current_bundle.associated_queries.extend(new_queries)

    #     return 

    # DONE: retrive function to see match responses to query 
    def retrieve(self, eval_query: str)-> list[tuple[float, Chunk]] : # scores and associated tokenized chunks
        '''
        retrieve ranked chunks
        returns the scores and associated Chunk object 
        '''

        # tokenize query 
        tokenized_query= Tokenizer.simple(eval_query)
            # tokenize here, rather than in EvaluationQueries so that different tokenization techniques can be used 

        scores = self.current_bundle.model.get_scores(tokenized_query)

        # get associated chunks from scores 
        # bind scores to chunk instance (scores, chunk instance)
        sorted_chunks = sorted(
            zip(scores, self.current_bundle.chunks_metadata), # score, associated row from table
            key= lambda x: x[0], reverse= True )

        return sorted_chunks # return all, let scoring filter out to list[:rag_settings.retrival_k]





# FIXME can del below 
    # def create_bm25(self, tokenized_chunks: list[list[str]]) -> BM25Okapi: 
    #     # FIXME: how to add sets of toeknized chunks to existing ranker st. db grows 
    #     bm25 = BM25Okapi(tokenized_chunks) # make ranker 
    #     return bm25 


    '''
    way to call is: 
        - get retriever # saves retriever to working memoty 
        - ingestion retinded '''


        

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


