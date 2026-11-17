import pytest 
from fastapi.testclient import TestClient

from src.rag_scripts.api_connections.api import app 

# print('get health')
# get_response = client.get("/")
# print("GET Status:", get_response.status_code)
# print("GET JSON:", get_response.json())

# print('post ingestion')
# update_retrievers = client.post('/ingestion/chunk_corpus_retriever_update')
# print("GET Status:", update_retrievers.status_code)
# print("GET JSON:", update_retrievers.json())


def testing(): 
  with TestClient(app) as client: 
    print('get health')
    get_response = client.get("/")
    print("GET Status:", get_response.status_code)
    print("GET JSON:", get_response.json())

    # print('post ingestion')
    # update_retrievers = client.post('/ingestion/chunk_corpus_retriever_update')
    # print("GET Status:", update_retrievers.status_code)
    # print("GET JSON:", update_retrievers.json())

    update_retrievers = client.post('/evaluation/form_retriever_responses')
    print("GET Status:", update_retrievers.status_code)
    print("GET JSON:", update_retrievers.json())


    update_retrievers = client.post('/evaluation/score_eval_responses')
    print("GET Status:", update_retrievers.status_code)
    print("GET JSON:", update_retrievers.json())




testing ()


# for pytest : 
# @pytest.fixture(scope="module") # run once per file 
# def client():
#     with TestClient(app) as c:
#         yield c # simialr to return, but kept im memory 
# def test_health(client):
#     response = client.get("/")
#     assert response.status_code == 200
