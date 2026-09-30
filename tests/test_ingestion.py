
import pytest 

from rag_scripts.pipeline.ingestion import Ingestion
from rag_scripts.pipeline.logger import make_logger
from src.utils.create_filepaths import make_filepaths

'''
test the ingestion function 
note- make logger 
'''

query_lists=[
            ["retrieval augmented generation"], 
            # ["retrieval augmented generation",
            #     "large language models",], 
            # ["retrieval augmented generation",
            #     "large language models",
            #     "transformers",
            #     "text embeddings",
            #     "vector databases",
            #     "LLM agents",
            #     "RAG evaluation"] 
        ] 


@pytest.mark.parametrize(
        'queries', 
        query_lists
)
def test_ingestion(queries): 
    make_logger()
    make_filepaths()

    ingestion= Ingestion()
    ingestion.driver(queries)

    pass

# python -m pytest tests/test_ingestion.py -s
# python -m tests.test_ingestion

test_ingestion(query_lists[0])

