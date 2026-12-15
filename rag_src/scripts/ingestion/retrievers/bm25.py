'''
this retriever is the classical lexical retrieval algo
it matches on terms, not concepts 
    as a result, it is usefule for technical literature eg. LoRA
'''

from scripts.config.rag_settings import rag_settings

from scripts.utils.constants import FilePaths
from scripts.utils.schemas import BM25Bundle, Chunk
from scripts.ingestion.chunkers.tokenizer import Tokenizer


import logging
from rank_bm25 import BM25Okapi
import pickle 
from pathlib import Path 


# CALL: started up in app_start with data_manager.py 
class RetrieverBM25:
    '''
    creates retriever 
    initialization creates the ranker 

    note there is no dynamic adding to bm25 retriever, so this has to be more carefully managed 
    ''' 
  
    def __init__(self, retriever_name) -> None:
        '''
        ranker to be made at initialization 
        '''
        self.logger = logging.getLogger('main_logger')
        self.retriever_file = f'{FilePaths.RETRIEVERS.value}/{retriever_name}.pkl'

        self.current_bundle= None # init later in get_init_retriever() in app_start.py

        # DONE: initialize the retriever, ensure it is saved 
        # DONE: as batchs of tokenized chunks come in
        # DONE: save the retriver when closing down 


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
        if len(new_chunks) ==0: 
            self.logger.debug(f'no new chunks to append to bm 25, continuing on, prevents division by 0 error, total of {len(self.current_bundle.chunks_metadata)} ')
            return 

        # first tokenize the chunks 
        tokenized = [Tokenizer.simple(chunk.text_chunk) for chunk in new_chunks ]

        # then, update the retriever 
        updated_tokenizations = self.current_bundle.tokenized_corpus + tokenized 

        self.current_bundle.model = BM25Okapi(updated_tokenizations)
        self.current_bundle.tokenized_corpus = updated_tokenizations
        self.current_bundle.chunks_metadata.extend(new_chunks)
        self.current_bundle.associated_queries.extend(new_queries)

        self.logger.debug(f'bm25 retrievr updated for queries: {new_queries}, for total of {len(updated_tokenizations)}')
        return 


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

        # cut off all entries beyond cutoff value in rag settings 
            # this will lighten the load for computing scores 
        sorted_chunks = sorted_chunks [: rag_settings.cutoff_k]
        return sorted_chunks # return all, let scoring filter out to list[:rag_settings.retrival_k]



