

from fastapi import FastAPI, Request, Depends
from typing import Literal
from scripts.main import Main 
from scripts.config.rag_settings import rag_settings
from scripts.utils.schemas import UpdateSettings

from contextlib import asynccontextmanager

from openai import OpenAI
from scripts.config.config_settings import config_settings

client = OpenAI(api_key= config_settings.openai_api_key)



# DONE: add lifecycle for api app 
@asynccontextmanager
async def rag_lifespan(app: FastAPI): 
    print('lifespan starting ')

    main  = Main() # init here to bind everything to lifespan 
    # from calling open_data_manager with this, the data_manager is bound to this thread 

    main.open_app()

    # assign AppStart object to app.state so that functions can call it 
    app.state.main= main 

    # spin up api 
    yield 

    main.close_app() # close db

    print('lifespan closing ')



# NOTE calling from terminal is filepath: FastAPI app name --> uvicorn app.api:app 
app = FastAPI(
    title = 'RAG for Research', 
    description=' Retrieval Augmented Generation', 
    version= '0.2.0', # labels application, doesn't change routing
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




@app.post('/manage_settings')
def manage_rag_settings(action: Literal['view_settings', 'update_settings'], payload: UpdateSettings= Depends() ): 
    '''
    This manages rag settings by allowing you to view the current settings or to update the current settings. 
    '''

    if action == 'view_settings':
        ''' Displays current setttings for rag'''
        settings= rag_settings.model_dump()
        return settings

    else: # update settings 
        ''' 
        This updates the rag settings basemodel. 
        '''
        # NOTE: keep the reference to rag_settings as defined by the rag_settings.py file 
        # to do this, update the fields one by one 
            # this can be done since frozen is false 
        # otherwise, the settings will have to be re-initalized with the updated dict data 
        
        filtered_payload = payload.model_dump(exclude_unset=True )
        # NOTE: exclude unset different than exlude none 
            # if null is specified by user, then the payload model dump still includes it when exclude unset is kept true 
            # if exlude none is used, then the key doesn't show up in model dump 

        # write over current settings
        for key, updated_value in filtered_payload.items(): 
            setattr(rag_settings, key, updated_value) # same as rag_settings.key= updated value 
    
        return rag_settings.model_dump()



@app.post('/grow_corpus/')
def growing_corpus(request: Request, queries: list['str'] = [ "retrieval augmented generation" ] ): 
    '''
    This queries openalex to get references to relevant papers. 
    This step is the precursor to the ingestion step. 
    '''
    request.app.state.main.growing_corpus(queries)




@app.post('/ingestion_steps/')
def corpus_ingestion_steps(request: Request, ingestion_step: Literal['processing', 'chunking', 'retriver_update'] ): 
    '''
    This goes through a batch of the specified ingestion step. 
    Batch processing allows for each step to be completed without worries about app crashes messing up retrivers. 
    This allows for scalable and failure-resistant document ingestion.  
    '''

    if ingestion_step == 'processing': 
        res= request.app.state.main.batch_processing()
    elif ingestion_step == 'chunking': 
        res= request.app.state.main.batch_chunking()
    else: # if ingestion_step == 'retriver updates': 
        res= request.app.state.main.batch_retriver_updates()

    return res 

@app.post('/retrival/')
def retrieval_query( request: Request,
                    model:Literal['bm25', 
                                    'dense_retriever', 
                                    'hybrid_retriever', 
                                    'hybrid_reranker'], 
                    chunking_method : Literal['baseline', 'section_aware'], 
                    query: str = "how do humans differ from LMs when creating content?"): 
    '''
    This takes a user's question and retrieves the answer. 
    ''' 

    all_retrievers_output = request.app.state.main.retrieval_phase(query)

    # # NOTE: can also do top k results posted 
    # res= {} # retriever name with top chunk result 

    # for retriever_name, result in all_retrievers_output.items():
    #     res[retriever_name] = f'top response is: {result[0][1].text_chunk} from paper {result[0][1].paper_id} '
    #     # for r in result: print(r[0], r[1].text_chunk[:50]) # for top k printing 
   
    # return res 

    retrived_chunk = all_retrievers_output[f'{chunking_method}_{model}'][0][1] # first chunk 
    


    prompt = (
        "You are a helpful assistant. Answer the user's question using ONLY "
        "the provided context below. Do not make up facts."
    )

    # 3. Combine context and query in the user message
    my_message = f"Context:\n{retrived_chunk.text_chunk}\n\nQuestion: {query}"

    # 4. Call the OpenAI API
    res = client.chat.completions.create(
        model="gpt-6-luna",
        temperature=config_settings.temperature,  # Low temperature keeps answers factual and grounded
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": my_message},
        ],
    )

    return f'{retrived_chunk.title} ({retrived_chunk.year}, cited {retrived_chunk.citation_count} times): {res.choices[0].message.content}' 




@app.post('/evaluation/establish_retriever_responses')
def evaluation_form_retriever_responses(request: Request): 
    '''
    Calling this saves the retriever responses in disk for the evaluation queries . 
    This should be called to form the reranker embeddings for the eval queries. 
    As a result, this should be called after an update to the retrievers. 
    '''
    main_class = request.app.state.main

    main_class.eval_query_retrieval() # saves info to disk 
    return 'eval_query_responses saved, can call score_eval_responses for scores'


@app.post('/evaluation/score_eval_responses')
def evaluation_score_eval_responses(request: Request): 
    '''
    Calling this computed and returns retriever scores. 
    Seperating the function like this allows for easy changes to k when computing scores. 
    No need to reembed query-retriever responses in reranker each time k is changes. 
    '''
    main_class = request.app.state.main

    res = main_class.score_eval_queries()
    return res 


# python -m uvicorn scripts.api:app --port 8000 --reload




# @app.get('/manage_settings')
# def manage_rag_settings(action: Literal['view_settings', 'update_settings'], payload: UpdateSettings): 
#     '''
#     This manages rag settings by allowing you to view the current settings or to update the current settings. 
#     '''

#     if action == 'view_settings':
#         ''' Displays current setttings for rag'''
#         settings= rag_settings.model_dump()
#         return settings

#     else: # update settings 
#         ''' 
#         This updates the rag settings basemodel. 
#         '''
#         # NOTE: keep the reference to rag_settings as defined by the rag_settings.py file 
#         # to do this, update the fields one by one 
#             # this can be done since frozen is false 
#         # otherwise, the settings will have to be re-initalized with the updated dict data 
        
#         filtered_payload = payload.model_dump(exclude_unset=True )
#         # NOTE: exclude unset different than exlude none 
#             # if null is specified by user, then the payload model dump still includes it when exclude unset is kept true 
#             # if exlude none is used, then the key doesn't show up in model dump 

#         # write over current settings
#         for key, updated_value in filtered_payload.items(): 
#             setattr(rag_settings, key, updated_value) # same as rag_settings.key= updated value 
    
#         return rag_settings.model_dump()



# # @app.get('/get_settings')
# # def get_rag_settings(): 
# #     ''' Displays current setttings for rag'''
# #     settings= rag_settings.model_dump()
# #     return settings

# # @app.patch('/update_settings')
# # def update_rag_settings(payload: UpdateSettings): 
#     # ''' 
#     # This updates the rag settings basemodel. 
#     # '''
#     # # NOTE: keep the reference to rag_settings as defined by the rag_settings.py file 
#     # # to do this, update the fields one by one 
#     #     # this can be done since frozen is false 
#     # # otherwise, the settings will have to be re-initalized with the updated dict data 
    
#     # filtered_payload = payload.model_dump(exclude_unset=True )
#     # # NOTE: exclude unset different than exlude none 
#     #     # if null is specified by user, then the payload model dump still includes it when exclude unset is kept true 
#     #     # if exlude none is used, then the key doesn't show up in model dump 

#     # for key, updated_value in filtered_payload.items(): 
#     #     setattr(rag_settings, key, updated_value) # same as rag_settings.key= updated value 

#     # return get_rag_settings() 


# @app.get('peek/see_paper_corpus')
# def ingestion_get_paper_corpus(): 
#     data_manager.paperdb_class.open_db()
#     # data_manager.paperdb_class.get_table() 

#     res = data_manager.paperdb_class.read_db()

#     data_manager.paperdb_class.close_db()
#     return res 
        


# # FIXME, figure out how to deal with muli users, error from threads: sqlite3.ProgrammingError: SQLite objects created in a thread can only be used in that same thread. 
# @app.post('/ingestion/grow_corpus')
# def ingestion_grow_paper_corpus( queries: list[str] = [
#                 "retrieval augmented generation",
#                 "large language models",
#                 "transformers",
#                 "text embeddings",
#                 "vector databases",
#                 "LLM agents",
#                 "RAG evaluation"
#             ]):
#     '''
#     Give a list of queries. 
#     Then, the associated research papers will be taken from OpenAlex, downloaded, parsed, and quality checked to create the RAG documents. 
#     The newly made documents will be displayed/returned here. 
#     '''
#     # open and get db table 
#     data_manager.paperdb_class.open_db()
#     data_manager.paperdb_class.get_table() 
    
#     res = {}
#     documents = GetFulltext(queries).run_driver()
#     # close db to free up memory 
#     data_manager.paperdb_class.close_db()

#     if not documents: 
#         return 'all associated papers already exist in application, no need to download and process'
   
#     for document in documents: 
#         res[document.title] = document.paper_id

#     return 'ingestion phase complete, the following papers were added to corpus', res 


# @app.post('/ingestion/update_retrievers')
# def ingestion_chunk_corpus_retriever_update(request:Request): 
#     '''
#     This function updates the retrievers with the corpus of documents. 
#     In the process, the entire corpus is chunked and save to disk. 
#     '''
#     UpdateChunkRetriever().run_driver()

#     # save the updated retrievers 
#     request.app.state.app_start_instance.close_data_manager()

#     return 'chunks created and used to update retrievers'



# @app.post('/retrieval/querying')
# def retrieval_query( request: Request, query: str = "how do humans differ from LMs when creating content?"): 
#     '''
#     given a query, return the top associated chunk from each retriever
#     ''' 
#     app_start = request.app.state.app_start_instance 

#     all_retrievers_output = app_start.retrieval_phase(query)

#     # NOTE: can also do top k results posted 
#     res= {} # retriever name with top chunk result 

#     for retriever_name, result in all_retrievers_output.items():
#         res[retriever_name] = f'top response is: {result[0][1].text_chunk} from paper {result[0][1].paper_id} '
#         # for r in result: print(r[0], r[1].text_chunk[:50]) # for top k printing 
   
#     return res 



# @app.post('/evaluation/establish_retriever responses')
# def evaluation_form_retriever_responses(request: Request): 
#     '''
#     Calling this saves the retriever responses in disk for the evaluation queries . 
#     This should be called to form the reranker embeddings for the eval queries. 
#     As a result, this should be called after an update to the retriever. 
#     '''
#     app_start = request.app.state.app_start_instance

#     app_start.eval_query_retrieval() # saves info to disk 
#     return 'eval_query_responses saved, can call score_eval_responses for scores'


# @app.post('/evaluation/score_eval_responses')
# def evaluation_score_eval_responses(request: Request): 
#     '''
#     Calling this computed and returns retriever scores. 
#     Seperating the function like this allows for easy changes to k when computing scores. 
#     No need to reembed query-retriever responses in reranker each time k is changes. 
#     '''
#     app_start = request.app.state.app_start_instance

#     res = app_start.score_eval_queries()
#     return res 



#---- 


# uvicorn src.utils.api:app 
# python -m uvicorn src.rag_scripts.api_connections.api:app --port 8000 --reload

# python -m src.api_connections.api
