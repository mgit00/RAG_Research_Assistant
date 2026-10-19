'''
this class deals with updating the retriever with the tokenized chunks
the batch of updates will be given 
'''

from src.pipeline.abc_driver import ABCDriver
from src.schemas.ingestion_basemodel import Chunk

from src.config.data_management import data_manager

from src.evaluation.queries import EvaluationQueries
from src.evaluation.metrics import RetreivalMetrics

# FIXME coded out, can remove 
class RetrieverUpdates(ABCDriver): 
    ''' 
    given batch of tokenized chunks, do updates for all the retrievers
    this class will be used to keep data in memory for ease 
    '''

    def __init__(self, chunks_methods: dict[str, list[Chunk]], queries: list[str]): # name of chunking method, and associated data 
        '''
        the retrievers should track chunked text with metadata (in Chunk object) along with the 
        queries which are fed into it

        example chunks_methods: {'baseline': baseline_chunks, 'section_aware': section_aware_chunks}
        '''
        super().__init__()

        self.logger.debug('in retriever update phase')
        self.chunks_methods = chunks_methods 
        self.queries = queries 


    def run_driver(self ) -> None:
        '''
        this class will be used to update all the retrievers
        '''

        # bm25 update, the requires that the text input are pre-tokenized, this will be done in bm25.py 
        # TODO: just do bm25 retriever for baseline and section aware for now 
        # FIXME pass in the query updates 
        data_manager.retrieverbm25_class_baseline_chunking.ingestion_reindex(self.chunks_methods['baseline'], self.queries)  # FIXME input 
        data_manager.retrieverbm25_class_section_aware_chunking.ingestion_reindex(self.chunks_methods['section_aware'], self.queries)

        # TODO : add more retrievers 

    
    def scoring(self) -> dict: 
        '''
        this does the scoring for each of the retrievers based on the chunking and tokeniztion methods 
        the scoring will be done for info kept in queries.py
        '''
        # get queries 
        queries= EvaluationQueries().load_queries().values()
        

        # scores lists 
            # access pd df from retriever class so that the indexing can be used 
            # baseline df 
        baseline_df = data_manager.retrieverbm25_class_baseline_chunking.current_bundle.metadata
        section_aware_df = data_manager.retrieverbm25_class_section_aware_chunking.current_bundle.metadata
        ### get RANKING ehere #FIXME ------ 
        scores_bm25_baseline= []
        scores_bm25_section_aware = []
        


        for query_obj in queries: 
            # check score for bm25 baseline tokenization 
                # this returns (score, tokenized chunk, metadata w/ untokenzied text)
            scores_list_base = data_manager.retrieverbm25_class_baseline_chunking.retrieve(query_obj.query)
            scores_list_sa = data_manager.retrieverbm25_class_section_aware_chunking.retrieve(query_obj.query)
            
            # FIXME: print top 3 for visuals 
            for vals in scores_list_base[:3]: 
                print(vals)
            print('\n\n\n')
            for vals in scores_list_sa[:3]: 
                print(vals)


            # recall at k 
            # metadata
            # scores_bm25_baseline.append(correct_papers =query_obj.relevant_paper, # get the final one are
            #                             scores_list= scores_list_base )# FIXME 
            




            # TODO: check scores for other retrievers 

        for q= EvaluationQueries

    ### helper functions 
    def extract_paper_sources(self): 
        