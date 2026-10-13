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

import logging
from rank_bm25 import BM25Okapi
import pickle 
from pathlib import Path 


# FIXME: connect to data_ingestion_driver, change how it is initialized 
# CALL: should be called only once ??? 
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
        self.filename = f'{FilePaths.RETRIEVERS}/BM25.pkl'

        self.current_retriever = self.get_init_retriever() # grabs retriver in disk when initialized 

        # TODO: initialize the retriever, ensure it is saved 
        # [ ]: as batchs of tokenized chunks come in, add them to the retriever<- requires reading and writing back into same file 
        # TODO: track associated queries along with bundle 
            # bundle the model, corpus, and queries 

    def get_init_retriever(self)-> BM25Bundle : 
        ''' creates retriever if needed'''
        if Path(self.filename).is_file(): 
            return self.load_retriver() 
        else: 
            # create empty retriver 
            bundle = BM25Bundle(model= BM25Okapi([]), 
                                tokenized_corpus=[], 
                                associated_queries=[])
            # save the empty retriever 
            self.save_retriever(bundle)
            return bundle 

    ### helper functions 
    def save_retriever(self, bundle: BM25Bundle) -> None :
        with open(self.filename, 'wb') as retriever_file: 
            pickle.dump(bundle, retriever_file) 
        return 

    def load_retriver(self) -> BM25Bundle: 
        with open(self.filename, 'rb') as retriver_file: 
            bundle = pickle.load(retriver_file)

        return bundle  

    

    ### processing functions 
    def ingestion_reindex(self, new_tokenized_chunks: list[list[str]], new_queries: list[str]) -> None: 
        '''
        grabs the existing bm25 retriver and adds data to it 
        since this is a part of the ingestion phase, the amended/reindexed ranker is resaved each time more data is added in 
            however, since the saving is being done at each reindexing
            and there is no other scipt which will be interacting with the ranker
            there is no chance of the file being out of sync with current state of 
        '''
        bundle = self.load_retriver()

        new_ranker = BM25Okapi(bundle.tokenized_corpus + new_tokenized_chunks)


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


