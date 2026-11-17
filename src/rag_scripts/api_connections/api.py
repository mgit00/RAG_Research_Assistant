from fastapi import FastAPI, Request
from fastapi.testclient import TestClient


from src.config.rag_settings import rag_settings
from src.schemas.payload import UpdateSettings
from src.config.data_management import data_manager


from src.pipeline.app_start import AppStart
from src.pipeline.ingestion_subdrivers.get_fulltext import GetFulltext
from src.pipeline.ingestion_subdrivers.update_chunk_retriever import UpdateChunkRetriever

from contextlib import asynccontextmanager

# DONE: add lifecycle for api app 
@asynccontextmanager
async def rag_lifespan(app: FastAPI): 
    print('lifespan starting ')

    app_start  = AppStart() # init here to bind everything to lifespan 
    # from calling open_data_manager with this, the data_manager is bound to this thread 

    app_start.run_driver()
    # CALL ap.open_data_manager() done through run_driver 

    # assign AppStart object to app.state so that functions can call it 
    app.state.app_start_instance= app_start 

    # spin up api 
    yield 

    # app_start.close_driver() # close db

    print('lifespan closing ')

# TODO: add command to update corpus 



# NOTE calling from terminal is filepath: FastAPI app name --> uvicorn app.api:app 
app = FastAPI(
    title = 'RAG for Research', 
    description=' Retrieval Augmented Generation', 
    version= '0.1.0', # labels application, doesn't change routing
    # to change routing, use API router
    lifespan=rag_lifespan
)

@app.get('/')
def base_check(): 
    return 'connected to app'

@app.get('/health')
def check_health(): 
    info={
        'status': 'good', 
        'project': app.title, 
        'version': app.version, 
        # 'pydantic_settings': settings, 
    }
    return  info 

@app.get('/get_settings')
def get_rag_settings(): 
    settings= rag_settings.model_dump()
    return settings



@app.patch('/update_settings')
def update_rag_settings(payload: UpdateSettings): 
    ''' 
    this updates the rag settings basemodel 
    '''
    # NOTE: keep the reference to rag_settings as defined by the rag_settings.py file 
    # to do this, update the fields one by one 
        # this can be done since frozen is false 
    # otherwise, the settings will have to be re-initalized with the updated dict data 
    
    filtered_payload = payload.model_dump(exclude_unset=True )
    # NOTE: exclude unset different than exlude none 
        # if null is specified by user, then the payload model dump still includes it when exclude unset is kept true 
        # if exlude none is used, then the key doesn't show up in model dump 

    for key, updated_value in filtered_payload.items(): 
        setattr(rag_settings, key, updated_value) # same as rag_settings.key= updated value 

    return get_rag_settings() 


@app.get('/ingestion/get_paper_corpus')
def ingestion_get_paper_corpus(): 
    data_manager.paperdb_class.open_db()
    # data_manager.paperdb_class.get_table() 

    res = data_manager.paperdb_class.read_db()

    data_manager.paperdb_class.close_db()
    return res 
        


# FIXME, figure out how to deal with muli users, error from threads: sqlite3.ProgrammingError: SQLite objects created in a thread can only be used in that same thread. 
@app.post('/ingestion/grow_paper_corpus')
def ingestion_grow_paper_corpus( queries: list[str] = [
                "retrieval augmented generation",
                "large language models",
                "transformers",
                "text embeddings",
                "vector databases",
                "LLM agents",
                "RAG evaluation"
            ]):
    '''
    given a list of queries, get the associated documents 
    the papers will be downloaded, parsed, and quality checked to make the full text documents 
    return the list of newly made document ids to user 
    '''
    # open and get db table 
    data_manager.paperdb_class.open_db()
    data_manager.paperdb_class.get_table() 
    
    res = {}
    documents = GetFulltext(queries).run_driver()
    # close db to free up memory 
    data_manager.paperdb_class.close_db()

    if not documents: 
        return 'all associated papers already exist in application, no need to download and process'
   
    for document in documents: 
        res[document.title] = document.paper_id

    return 'ingestion phase complete, the following papers were added to corpus', res 


@app.post('/ingestion/chunk_corpus_retriever_update')
def ingestion_chunk_corpus_retriever_update(request:Request): 
    '''
    chunk the entire corpus and save to disk
    clear out file first .... 
    '''
    UpdateChunkRetriever().run_driver()

    # save the updated retrievers 
    request.app.state.app_start_instance.close_data_manager()

    return 'chunks created and used to update retrievers'



@app.post('/retrieval/querying')
def retrieval_query( request: Request, query: str = "how do humans differ from LMs when creating content?"): 
    '''
    given a query, return the top associated chunk from each retriever
    ''' 
    app_start = request.app.state.app_start_instance 

    all_retrievers_output = app_start.retrieval_phase(query)

    # NOTE: can also do top k results posted 
    res= {} # retriever name with top chunk result 

    for retriever_name, result in all_retrievers_output.items():
        res[retriever_name] = f'top response is: {result[0][1].text_chunk} from paper {result[0][1].paper_id} '
        # for r in result: print(r[0], r[1].text_chunk[:50]) # for top k printing 
   
    return res 


# # DONE: split this function into 2 
# @app.post('/retrieval/evaluation_querying')
# def evaluate_queries(request: Request): 
#     '''
#     return the scoring for the retrievers from the evaluation queries 
#     '''
#     app_start = request.app.state.app_start_instance 
#     res = app_start.evaluation_retrieval()
#     return res 

@app.post('/evaluation/form_retriever_responses')
def evaluation_form_retriever_responses(request: Request): 
    '''
    calling this saves the retriever responses in disk for the evaluation queries 
    this should be called to form the reranker embeddings for the eval queries 
    as a result, call after each update to the retrievers 
    '''
    app_start = request.app.state.app_start_instance

    app_start.eval_query_retrieval() # saves info to disk 
    return 'eval_query_responses saved, can call score_eval_responses for scores'

@app.post('/evaluation/score_eval_responses')
def evaluation_score_eval_responses(request: Request): 
    '''
    calling this returns retriever scores
    seperating the function like this allows for easy changes to k when computing scores
    no need to reembed query-retriever responses in reranker each time k is changes 
    '''
    app_start = request.app.state.app_start_instance

    res = app_start.score_eval_queries()
    return res 



# --- 



### TODO testing below 
client = TestClient(app)
print('get health')
get_response = client.get("/")
print("GET Status:", get_response.status_code)
print("GET JSON:", get_response.json())

print('post ingestion')
# update_retrievers = client.post('/ingestion/chunk_corpus_retriever_update')
# print("GET Status:", update_retrievers.status_code)
# print("GET JSON:", update_retrievers.json())



# uvicorn src.utils.api:app 
# python -m uvicorn src.rag_scripts.api_connections.api:app --port 8000 --reload

# python -m src.api_connections.api
