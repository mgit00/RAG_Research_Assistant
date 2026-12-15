'''
this class acts as the main controller for the application 
'''

import logging 
import pickle
from collections import defaultdict
from tqdm import tqdm 

from scripts.utils.logger import make_logger
from scripts.ingestion.collect import Collect
from scripts.data_management.paper_db import paper_table_instance
from scripts.ingestion.processing import Processing
from scripts.data_management.chunk_db import chunk_table_instance
from scripts.ingestion.chunking import Chunking 
from scripts.ingestion.retriver_updates import RetriverUpdates
from scripts.ingestion.retrievers.retriever_manager import retriever_manager
from scripts.utils.schemas import Chunk
from scripts.utils.constants import FilePaths
from scripts.evaluation.queries import EvaluationQueries, EvaluationQuery
from scripts.evaluation.metrics import RetreivalMetrics


class Main: 
    def __init__(self) -> None:
        self.logger = logging.getLogger('main_logger')

    '''
    controls for the application lifecycle 
    '''
    def open_app(self): 
        make_logger()

        # open dbs 
        print('PAPER TABLE ')
        paper_table_instance.open_db()
        paper_table_instance.get_table() # create table if needed 

        print('CHUNK TABLE ')
        chunk_table_instance.open_db()
        chunk_table_instance.get_table() #

        # open retrivers 
        retriever_manager.open_data_manager()


    def close_app(self): 

        # close retrivers 
        retriever_manager.close_data_manager()

        # close dbs 
        paper_table_instance.close_db()
        chunk_table_instance.close_db()


    '''
    growing corpus
    '''
    def growing_corpus(self, queries: list[str] ) -> str : 
        '''
        this function queries openalex to get the references to the right reasearch papers 
        the info is added to papertable as 'queried'
        '''
        collect = Collect()
        collected= collect.driver(queries) 
        # collect.other_driver() # can be used to best augment data with good papers 

        paper_table_queried= paper_table_instance.status_search(status='queried')
        if not paper_table_queried: 
            res = 'OpenAlex papers were already processed into corpus, no meaningful update with this query'
            print(res) 
            return res

        for val in paper_table_queried: 
            print('paper table items with status queried', val)


        queried= paper_table_instance.status_search(status='queried')
        if not queried: queried = [] 
        success= paper_table_instance.status_search(status='successful_document')
        if not success: success = [] 
        failure= paper_table_instance.status_search(status='failed_document')
        if not failure: failure = [] 


        res  = f'growing corpus stats are queried {len(queried)}, success {len(success)}, failure {len(failure)}'
        print(res)
        return res

    def batch_processing(self) -> str: 
        '''
        this function does batched processing on queried rows in papertable 
        these are where the openalex api returned info about paper, but that paper hasnt yet been 
            downloaded
            parsed
            or quality checked 
        '''
        processing = Processing()
        processing.driver() 
        # this has taken paper_table.status = 'queried' and placed into full text processing 
            # then, the  paper_table.status is updated to 'successful_document' or 'failed_document' 
        
        # the stats are shown below 
        queried= paper_table_instance.status_search(status='queried')
        if not queried: queried = [] 
        success= paper_table_instance.status_search(status='successful_document')
        if not success: success = [] 
        failure= paper_table_instance.status_search(status='failed_document')
        if not failure: failure = [] 

        res = f'processing stats are queried {len(queried)}, success {len(success)}, failure {len(failure)}'
        print(res)
        return res 


    def batch_chunking(self)-> str : 
        '''
        this function does batched chunking on successfully processed papers which havent yet been chunked 
            paper_table.status ='successful_document'
            and paper_table.paper_id which is not present in chunk_table.paper_id 
        '''

        chunking= Chunking()
        chunking.driver()

        # stats are as follows
        chunked= chunk_table_instance.status_search(status = 'chunked')
        added_to_retriever= chunk_table_instance.status_search(status = 'added_to_retriever')
        
        res = f'chunking stats are chunked {len(chunked)}, added_to_retriever {len(added_to_retriever)}'
        print(res)
        return res 
    
    def batch_retriver_updates(self)-> str: 
        '''
        this function does batched updates to chunked text 
            chunk_table.status = 'chunked' 
            then, the chunk is passed to the bm25 and dense retriver to update them 
            then the status changes to added to retreiver 
        '''
        retriver_updates = RetriverUpdates()
        retriver_updates.driver()
         # stats are as follows
        chunked= chunk_table_instance.status_search(status = 'chunked')
        added_to_retriever= chunk_table_instance.status_search(status = 'added_to_retriever')
        
        res =f'retriver update stats are chunked {len(chunked)}, added_to_retriever {len(added_to_retriever)}'
        print(res)
        return res 


    '''
    retrival: querying question 
    '''
    # DONE: retrieval phase 
    def retrieval_phase(self, query: str) -> dict[str, list[tuple[float, Chunk]] ]: 
        ''' takes in query, and applies all defined retrievers to it'''

        retrieved = {} # key, list of sorted scored chunks 
        # baseline bm25 
        retrieved['baseline_bm25']= retriever_manager.retrieverbm25_class_baseline_chunking.retrieve(query)
        # print('baseline bm25 done' )
        # section bm25 
        retrieved['section_aware_bm25']= retriever_manager.retrieverbm25_class_section_aware_chunking.retrieve(query)
        # print('section aware bm25 done' )
        # dense retrievers
        retrieved['baseline_dense_retriever']= retriever_manager.retriever_dense_class_baseline_chunking.retrieve(query)
        # print('baseline dense done' )
        retrieved['section_aware_dense_retriever']= retriever_manager.retriever_dense_class_section_aware_chunking.retrieve(query)
        # print('section aware dense done' )
        # hybrid retrievers 
        retrieved['baseline_hybrid_retriever']= retriever_manager.retriever_hybrid_class_baseline_chunking.retrieve_computed(retrieved['baseline_bm25'],retrieved['baseline_dense_retriever'] )
        # print('baseline hybric done' )
        retrieved['section_aware_hybrid_retriever']= retriever_manager.retriever_hybrid_class_section_aware_chunking.retrieve_computed(retrieved['section_aware_bm25'], retrieved['section_aware_dense_retriever'])
        # print('s a hybric done' )
        # hybrid reranker 
        retrieved['baseline_hybrid_reranker']= retriever_manager.reranker.retrieve_computed(query, retrieved['baseline_hybrid_retriever'] )
        # print('baseline hybric reranker done' )
        retrieved['section_aware_hybrid_reranker']= retriever_manager.reranker.retrieve_computed(query, retrieved['section_aware_hybrid_retriever'])
        # print(' s a hybric reranker done' )
        return retrieved




    '''
    evaluation of RAG agent 
    '''
    # evaluation step is split into 2 
        # getting the retrival responses for each query 
        # scoring the responses 
    # this allows for easy changes to k without having to do entire retrival step 
    
    # DONE make eval query pipeline that pre computes the resposes/embeddings to save time 
    def eval_query_retrieval(self) -> None: # list of query objects with the retriever responses, save this to disk to be read easily 
        '''
        generates the emebddings for the query evals and wraps them with the retriver response
        doesn't compute scores yet 
        '''
        # NOTE example res given below, will be changed as more evals and retrievers are added 
        # res = { query1:  {'baseline_bm25': list of sorted scored chunks , 
        #                'section_aware_bm25': list of sorted scored chunks , 
        #                'baseline_dense_retriever':list of sorted scored chunks  , 
        #                'section_aware_dense_retriever': list of sorted scored chunks
        #                }, 
        #         query2:  {'baseline_bm25': list of sorted scored chunks , 
        #                 'section_aware_bm25': list of sorted scored chunks , 
        #                 'baseline_dense_retriever':list of sorted scored chunks  , 
        #                 'section_aware_dense_retriever': list of sorted scored chunks
        #                 } }
    
        res = {} #  dict of keys= query object, values = dict of retriever responses 
            # note that each retriever response is cutoff_k length 

        # grab evaluation queries 
        queries= EvaluationQueries().load_queries()

        # for each query, get the retriever responses 
        for query in tqdm(queries, desc= 'Evaluating queries'):
            responses = self.retrieval_phase(query.query)
            res[frozenset(query.model_dump().items())] = responses 

        # save set of query to retriever responses 
        with open(f'{FilePaths.RETRIEVER_RESPONSES.value}/eval_query_responses.pkl', 'wb') as file: 
            pickle.dump(res, file) 
        self.logger.debug('evaluation queries responses saved to disk at eval_query_responses.pkl') 
        return  
    

    # DONE make function which can score the pre computed retreiver responses 
    def score_eval_queries(self) -> dict[str, dict[str,float]]: # list of scores
        '''
        takes in the retriever responses from disk and computes the scores 
        '''
        # NOTE example res given below, will be changed as more evals and retrievers are added 
        # res = {'baseline_bm25': {'r@k': 0.0, 'mrr':0.0}, 
        #        'section_aware_bm25': {'r@k': 0.0, 'mrr':0.0}, 
        #        'baseline_dense_retriever':{'r@k': 0.0, 'mrr':0.0} , 
        #        'section_aware_dense_retriever':{'r@k': 0.0, 'mrr':0.0} , 
        #        'baseline_hybrid_retriever':{'r@k': 0.0, 'mrr':0.0}  , 
        #        'section_aware_hybrid_retriever': {'r@k': 0.0, 'mrr':0.0}, 
        #        'baseline_hybrid_reranker':{'r@k': 0.0, 'mrr':0.0}  , 
        #         'section_aware_hybrid_reranker': {'r@k': 0.0, 'mrr':0.0}, 
        #        } 

        # load in the file 
        with open(f'{FilePaths.RETRIEVER_RESPONSES.value}/eval_query_responses.pkl', 'rb') as file: 
                # laod file as dictionary 
                query_responses = pickle.load(file)
        
        res = defaultdict(lambda: defaultdict(lambda: 0.0))
        # pass through scoring metrics 
        for query, responses in query_responses.items(): 
            query= EvaluationQuery(**dict(query))
            # the response has each retriever info, ex: baseline bm25, section aware bm25 
            for retriever_type, response in responses.items(): 
                # do scoring, returns from: {reacall at k : ..., mmr: .... }
                res[retriever_type]['s@k'] = res[retriever_type]['s@k'] + RetreivalMetrics.success_at_k(query, response)
                res[retriever_type]['r@k'] = res[retriever_type]['r@k'] + RetreivalMetrics.recall_at_k(query, response)
                res[retriever_type]['mrr'] = res[retriever_type]['mrr'] + RetreivalMetrics.mrr(query, response)

        # take the averages 
        for k1, v1 in res.items(): 
            for k2, v2 in v1.items(): 
                res[k1][k2] = v2 / len(query_responses)

        return res 

    
# m= Main()
# m.open_app()
# m.growing_corpus()
# m.close_app()

# python -m scripts.main