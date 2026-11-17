from src.rag_scripts.api_connections.api import client 

print('get health')
get_response = client.get("/")
print("GET Status:", get_response.status_code)
print("GET JSON:", get_response.json())

print('post ingestion')
# update_retrievers = client.post('/ingestion/chunk_corpus_retriever_update')
# print("GET Status:", update_retrievers.status_code)
# print("GET JSON:", update_retrievers.json())
