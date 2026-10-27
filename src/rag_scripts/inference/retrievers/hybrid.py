'''
class to handle hybrid retriever 
'''

# from src.config.data_management import data_manager
from src.config.rag_settings import rag_settings

from src.schemas.ingestion_basemodel import Chunk

from typing import Literal 
from collections import defaultdict 

class HybridRetriver: 
    '''
    
    note: the other retrivers are already opened by the api
    these are available to use through data_manaager 
    '''

    def __init__(self, mode: Literal['baseline', 'section_aware']) -> None:
        self.mode = mode  

    def get_init_retriever(self, bm25_retriver, dense_retriver ) -> None: # moving out of init function prevents circular import issue 
        # NOTE retrievers are 
        # if self.mode == 'baseline': 
        #     bm25_retriver = data_manager.retrieverbm25_class_baseline_chunking
        #     dense_retriver = data_manager.retriever_dense_class_baseline_chunking
        # else: 
        #     # section aware retrievers 
        #     bm25_retriver = data_manager.retrieverbm25_class_section_aware_chunking
        #     dense_retriver = data_manager.retriever_dense_class_section_aware_chunking


        self.bm25 = bm25_retriver
        self.dense = dense_retriver

    # NOTE no need for update_retriever, save_retriever, or load_retriever since this retriever is just processing the other retrievers 

    # TODO: make this faster by saving the results from the other 2 retrievers and passsing it in 
        # reduces tokenization and embedding cost 

    # TODO: retrieve
    # def retrieve(self, query: str) -> list[tuple[float, Chunk]]: 
    #     pass 

    def retrieve_computed(self,
                          baseline: list[tuple[float, Chunk]], 
                        section_aware: list[tuple[float, Chunk]] 
                        ) -> list[tuple[float, Chunk]] : 
        '''
        this function saves on computation cost by taking in the already scored chunks 
        this prevents re-tokenization and re-embedding of the same query
        '''

        # get the chunks_metadata from either retriever's bundle 
            # they will be the same since they are updated in the same UpdateChunkRetriever.run_driver 
        chunks_metadata = self.bm25.current_bundle.chunks_metadata # list of Chunk objects 

        chunks = defaultdict(lambda: 0.0) # starting score is 0, chunks = {chunk:0.0  for chunk.paper_id in chunks_metadata} 
        # chunks are not hashable as basemodel classes, so use paper id as the key, then bind back to chunks list 
        for rank, (score, baseline_chunk) in enumerate(baseline): 
            chunks[baseline_chunk.paper_id] += (1/ (rag_settings.rrf_constant + rank))
        for rank, (score, section_aware_chunk) in enumerate(section_aware): 
            chunks[section_aware_chunk.paper_id] += (1/ (rag_settings.rrf_constant + rank))

        # get the chunk object tied back in with the paper_id key
        score_chunks = [] # list of tuples (score, Chunk )
        for chunk in chunks_metadata: 
            # for each, chunk get the corresponding score 
            score_chunks.append( (chunks[chunk.paper_id], chunk ))
        # sort the scores 
        sorted_chunks= sorted(
            score_chunks, 
            key= lambda x: x[0], 
            reverse = True )

        # cut off all entries beyond cutoff value in rag settings 
            # this will lighten the load for computing scores 
        sorted_chunks = sorted_chunks [: rag_settings.cutoff_k]
        return sorted_chunks
        