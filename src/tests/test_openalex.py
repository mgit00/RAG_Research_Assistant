# from RAG.app.delete import testing_func as temp_func
# import pytest 

from RAG.ingestion.query_openalex.openalex import search_papers


# note:  test_ / testing_ ... recognized as pytest 


search_results= search_papers('machine learning')

for paper in search_results['results']: 
    print(paper['id'])
    print(paper["display_name"])
    print(paper["publication_year"])
    print()

