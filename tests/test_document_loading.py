from src.pipeline.get_documents import GetDocuments
from src.ingestion.document_loading.collect import Collect

import pytest 
from pydantic import ValidationError

from src.utils.filepaths_enum import FilePaths
from pathlib import Path
from src.utils.create_filepaths import make_filepaths

from src.ingestion.document_loading.downloader import Downloader

from src.pipeline.get_documents import GetDocuments

from src.pipeline.logger import make_logger

# # use parametrize for queries 
# @pytest.mark.parametrize(
#         'query', 
#         [
#             "retrieval augmented generation",
#             # "large language models",
#             # "transformers",
#             # "text embeddings",
#             # "vector databases",
#             # "LLM agents",
#             # "RAG evaluation",
#         ]
# )
# # for pytest.fixture to carry over into multiple functions, use scope = 'module' 
# class TestQuerying: 
#     '''
#     want to use the same parametrize for different pytest without redefining it, so use this class
#     a test function which doesn't use the param will cause an error 
#     '''

#     def test_single_query(self, query): 
#         '''
#         there is a function def constraint to pass in a list of queries
#         this will raise pydantic validatiaon error from validate_call 
#         '''
#         with pytest.raises(ValidationError): 
#             collect = Collect()
#             papers_list= collect.get_responses(query) 
#             collect.write_collected_papers(papers_list)


#     def test_collection(self, query): 
#         collect = Collect()
#         papers_list= collect.get_responses([query]) 
#         collect.write_collected_papers(papers_list)

#         assert Path('data/metadata/papers.jsonl').exists() 

    

# @pytest.mark.parametrize(
#     'path', 
#     FilePaths
# )
# def test_making_paths(path): 
#     make_filepaths()

#     assert Path(path.value).exists()



'''downloader.py testing '''
# @pytest.fixture(scope= 'module') # runs once per .py call, not just for each time the function is called 
# def get_collection(): 
#     query_list = ["retrieval augmented generation"]
#     collect= Collect()
#     papers_list= collect.get_responses(query_list) 
#     return papers_list 


# def test_downloader(get_collection): 
#     ''' for each paper in list, download the paper '''
#     download= Downloader()

#     for paper in get_collection: 
#         # openalex paper 
#         downloaded_pdf_path = download.downloading(paper_id=paper.paper_id, url= paper.first_pdf_url )
#         print(downloaded_pdf_path)

#     assert True 


def test_get_documents(): 
    query_list = ["retrieval augmented generation"]

    # set up logger first 
    make_logger()
    GetDocuments().driver(query_list)

    assert True 
    



test_get_documents()









# python -m pytest tests/test_document_loading.py -s
# python -m tests.test_document_loading 