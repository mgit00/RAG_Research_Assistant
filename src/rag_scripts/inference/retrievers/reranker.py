'''
this class deals with the cross encoder reranker
'''

from src.config.config_settings import config_settings
from src.config.rag_settings import rag_settings

from src.schemas.ingestion_basemodel import Chunk 

from sentence_transformers import CrossEncoder



class Reranker: 
    '''
    reranker will be applied to hybrid retrivals 
    the cross encoder will be used 
    '''

    def __init__(self) -> None:
        '''
        initalization can be done simply here by data_manager
        no need to add to app_start initlialzation
        '''

        self.model = CrossEncoder(config_settings.crossencoder_model_name)


    def retrieve_computed(self, query: str,  hybridized: list[tuple[float, Chunk]]) -> list[tuple[float, Chunk]]: 
        '''
        takes in the hybrid scored chunks and reranks them 
        '''
        hybridized= hybridized[:rag_settings.crossencoder_cutoff_k]

        chunks_only = [scored_chunk[1] for scored_chunk in hybridized]

        query_chunk_pairs = [ (query, chunk.text_chunk) for chunk in chunks_only]
        scores = self.model.predict(query_chunk_pairs)

        # place the scores back the chunks 
        sorted_chunks= sorted(
            zip(scores, chunks_only), 
            key= lambda x: x[0], 
            reverse = True )
        
        return sorted_chunks # no need for cutoff_k, crossencoder_cutoff_k<cutoff_k