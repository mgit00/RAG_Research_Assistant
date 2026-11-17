

'''
this inherits from the abstract base class to create a base driver for the application 
'''

from src.pipeline.abc_driver import ABCDriver


from src.utils.create_filepaths import make_filepaths
from src.constants.filepaths import FilePaths
from src.config.data_management import data_manager

from src.config.config_settings import config_settings
from src.config.rag_settings import rag_settings

# from src.pipeline.ingestion import Ingestion

# retrieval 
from src.schemas.ingestion_basemodel import Chunk
from src.evaluation.queries import EvaluationQueries, EvaluationQuery

# import uvicorn
from src.evaluation.metrics import RetreivalMetrics

from tqdm import tqdm 
from collections import defaultdict
import pickle


# FIXME redo and maybe split this class so that ingestion and retrieval can be grabbed by api.py 

class AppStart(ABCDriver): 
    ''' 
    contains inheriting logger, makes files, api spin up code 

    # CALL: process of calling should be as follows 
        run_driver 
        api_spinup/ ingestion_phase/ ... / other workings .... 
        close_driver
    '''
    # init is inherted, logger comes along with it, no need to override init here
        # if choosing to override, use super() to get ahold of self.logger 
    def run_driver(self) -> None:
        '''
        spins up the start of the application 
        logger is already made 
        '''
        # .env and .env.settings are already read in 
        self.logger.info(f'.env files read into config and rag settings: \n username is {config_settings.user_name}, chunk size is {rag_settings.chunk_size}')

        # make filepaths 
        make_filepaths()

        # initalize the memory manager 
        self.open_data_manager()
        self.logger.info('all datamodels are opened up to main code')


        # spin up api connection 
        # self.api_spinup() # add the api.py endpoint
        # NOTE only done here for code development, lifespan is now used for api  

    
    def close_driver(self) -> None: 
        '''
        this closes up the code lifecycle 
        '''
        self.close_data_manager()

        self.logger.info(' app is properly closed down')


    ### data managers ---- 
    # DONE: create open_data_manager for lifecycle where seen_papers db and retrievers are placed into working memory at start 
    def open_data_manager(self) -> None: 
        '''
        # TODO: can peridocically call close_data_manager, open_data_manager to sync working data model to disk data 
        this opens all the datamodels which will be used during code 
        use the data_manager instance to do all adjustments 
        '''
        # data_management.py, data_manager alreaded established connections to data holders  
        # # open and get db table # NOTE done seperatedly for ingestion downloading phase only 
        # data_manager.paperdb_class.open_db()
        # data_manager.paperdb_class.get_table() # NOTE: this has to be done only once here, no need to do again when inputing new rows

        # get or make bm25 retrievers 
            # baseline 
        data_manager.retrieverbm25_class_baseline_chunking.get_init_retriever()
            # section_aware 
        data_manager.retrieverbm25_class_section_aware_chunking.get_init_retriever()

        # get or make dense retrievers 
            # baseline 
        data_manager.retriever_dense_class_baseline_chunking.get_init_retriever()
            # section_aware 
        data_manager.retriever_dense_class_section_aware_chunking.get_init_retriever()

        # just initialize hybrid retriever, no need to get or make them 
        data_manager.retriever_hybrid_class_baseline_chunking.get_init_retriever(data_manager.retrieverbm25_class_baseline_chunking, data_manager.retriever_dense_class_baseline_chunking)
        data_manager.retriever_hybrid_class_section_aware_chunking.get_init_retriever(data_manager.retrieverbm25_class_section_aware_chunking, data_manager.retriever_dense_class_section_aware_chunking)
        #TODO: add more as needed 
        
        pass 

    # DONE: create close_data_manager which closes up the connections of the working memory stored data 
    def close_data_manager(self) -> None: 
        '''
        this closes all the datamodels which were be used during code 
        use the data_manager instance to do all adjustments 
        ensure that the updated data in working memory is used to update disk data 
        '''
        # # close db to free up memory 
        # data_manager.paperdb_class.close_db()

        # save all retrievers to preserve updates 
        data_manager.retrieverbm25_class_baseline_chunking.save_retriever()
        data_manager.retrieverbm25_class_section_aware_chunking.save_retriever()
        data_manager.retriever_dense_class_baseline_chunking.save_retriever()
        data_manager.retriever_dense_class_section_aware_chunking.save_retriever()
        # nothgin to close for hybrid retrievers or reranker
        # TODO: add more as needed 
        pass 

    # TODO: figure out how to easily periodically save the updated data files so that work is not lost if rag crashes during code 
    # def periodical_updates(self): 
        # pass 


    # ### main internal code controllers ---- 
    # ### FIXME not used anymore 
    # def api_spinup(self) -> None: 
    #     '''
    #     create the endpoint that the user can use to interact with the application
    #     careful with calling this function 
    #     uvicorn.run() is a blocking call, code pauses here forever until the server stops
    #         running other background things while the server runs is not possible unless threading is used 
    #         FIXME learn more about threading.Thread or multiprocessing.Process 

    #     # TODO: when it comes to dockerization, use CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"] 
    #     '''
    #     self.logger.info(f'using fastapi host {config_settings.host} at port {config_settings.port} ')

    #     uvicorn.run(
    #         'src.rag_scripts.api_connections.api:app', # NOTE: this format requires that this file be called from src. ... as py module 
    #         host = config_settings.host, 
    #         port = config_settings.port, 
    #         reload = False 
    #     )


        
    # TODO: move retrievea phase and evaluation retrieval to its own class for ease 
    # DONE: retrieval phase 
    def retrieval_phase(self, query: str) -> dict[str, list[tuple[float, Chunk]] ]: 
        ''' takes in query, and applies all defined retrievers to it'''

        retrieved = {} # key, list of sorted scored chunks 
        # baseline bm25 
        retrieved['baseline_bm25']= data_manager.retrieverbm25_class_baseline_chunking.retrieve(query)
        # section bm25 
        retrieved['section_aware_bm25']= data_manager.retrieverbm25_class_section_aware_chunking.retrieve(query)
        # dense retrievers
        retrieved['baseline_dense_retriever']= data_manager.retriever_dense_class_baseline_chunking.retrieve(query)
        retrieved['section_aware_dense_retriever']= data_manager.retriever_dense_class_section_aware_chunking.retrieve(query)
        # hybrid retrievers 
        # retrieved['baseline_hybrid_retriever']= data_manager.retriever_hybrid_class_baseline_chunking.retrieve(query)
        # retrieved['section_aware_hybrid_retriever']= data_manager.retriever_hybrid_class_section_aware_chunking.retrieve(query)
        retrieved['baseline_hybrid_retriever']= data_manager.retriever_hybrid_class_baseline_chunking.retrieve_computed(retrieved['baseline_bm25'],retrieved['baseline_dense_retriever'] )
        retrieved['section_aware_hybrid_retriever']= data_manager.retriever_hybrid_class_section_aware_chunking.retrieve_computed(retrieved['section_aware_bm25'], retrieved['section_aware_dense_retriever'])

        # hybrid reranker 
        retrieved['baseline_hybrid_reranker']= data_manager.reranker.retrieve_computed(query, retrieved['baseline_hybrid_retriever'] )
        retrieved['section_aware_hybrid_reranker']= data_manager.reranker.retrieve_computed(query, retrieved['section_aware_hybrid_retriever'])

        
        # TODO: add more retrievers as implemented 
        # TODO check that retrievers exist  

        return retrieved

    # DONE make this function deprecated, replace with more efficint pipeline 
    # def evaluation_retrieval(self) -> dict[str, dict[str,float]]: 
    #     '''
    #     applies the evaulation queries to retriever 
    #     returns scores 
    #     # DONE: connection to api
    #     '''
    #     # NOTE example res given below, will be changed as more evals and retrievers are added 
    #     # res = {'baseline_bm25': {'r@k': 0.0, 'mrr':0.0}, 
    #     #        'section_aware_bm25': {'r@k': 0.0, 'mrr':0.0}, 
    #     #        'baseline_dense_retriever':{'r@k': 0.0, 'mrr':0.0} , 
    #     #        'section_aware_dense_retriever':{'r@k': 0.0, 'mrr':0.0} , 
    #     #        'baseline_hybrid_retriever':{'r@k': 0.0, 'mrr':0.0}  , 
    #     #        'section_aware_hybrid_retriever': {'r@k': 0.0, 'mrr':0.0}, 
    #     #        'baseline_hybrid_reranker':{'r@k': 0.0, 'mrr':0.0}  , 
    #     #         'section_aware_hybrid_reranker': {'r@k': 0.0, 'mrr':0.0}, 
    #     #        } 
    #     res = defaultdict(lambda: defaultdict(lambda: 0.0))
        
    #     '''
    #     for query in queries: 
    #         get the response from each retriever 
    #         for retriever response in retreiver set: 
    #             score the query <- 0 multiple scores 

    #             # score attribites: score, retiever, score type 
    #     '''
    #     # grab evaluation queries 
    #     queries= EvaluationQueries().load_queries()

    #     # FIXME pre make the embeddings so that score is faster to calculate 

    #     for query in tqdm(queries, desc= 'Evaluating queries'): 
    #         responses = self.retrieval_phase(query.query)
    #         # the response has each retriever info, ex: baseline bm25, section aware bm25 
    #         for retriever_type, response in responses.items(): 
    #             # do scoring, returns from: {reacall at k : ..., mmr: .... }
    #             res[retriever_type]['s@k'] = res[retriever_type]['s@k'] + RetreivalMetrics.success_at_k(query, response)
    #             res[retriever_type]['r@k'] = res[retriever_type]['r@k'] + RetreivalMetrics.recall_at_k(query, response)
    #             res[retriever_type]['mrr'] = res[retriever_type]['mrr'] + RetreivalMetrics.mrr(query, response)

    #     # take the averages 
    #     for k1, v1 in res.items(): 
    #         for k2, v2 in v1.items(): 
    #             res[k1][k2] = v2 / len(queries)

                
    #     return res 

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


         

# QUERIES= [
#             "retrieval augmented generation",
#             "large language models",
#             # "transformers",
#             # "text embeddings",
#             # "vector databases",
#             # "LLM agents",
#             # "RAG evaluation",
#         ]


# ap= AppStart()
# ap.run_driver()
# ap.api_spinup()
# ap.ingestion_phase(QUERIES)

# d= AppStart().run_driver()
# python -m src.pipeline.app_start