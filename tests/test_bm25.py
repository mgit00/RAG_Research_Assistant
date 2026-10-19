'''
testing for bm25
''' 

from utils.logger import make_logger
from src.utils.create_filepaths import make_filepaths
from evaluation.queries import EvaluationQueries
from rag_scripts.data_ingestion.vector_storage.bm25 import RetrieverBM25
from config.user_settings import ChunkingMethods
from config.config_settings import config_settings


from pathlib import Path 


def test_bm25(): 
    # load logger and filepaths 
    make_logger()
    make_filepaths()

    if ChunkingMethods.BASELINE in config_settings.user_settings.chunking_method: 
        # baseline 
        files = config_settings.developer_settings.filepaths.CHUNKS
    elif ChunkingMethods.SECTION_AWARE in config_settings.user_settings.chunking_method : # section aware chunking 
        files = config_settings.developer_settings.filepaths.SECTION_AWARE_CHUNKS
    else: 
        raise Exception('another chunking method')

    files = Path(files.value )

    q= EvaluationQueries.eq1

    r= RetrieverBM25(files, 
                     config_settings.user_settings.chunking_method, 
                     config_settings.user_settings.tokenization_method)
    retrieved = r.retrieve(q )

    for score, retrieve in retrieved: 
        print(retrieve.paper_id)


test_bm25()