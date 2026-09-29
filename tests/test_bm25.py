'''
testing for bm25
''' 

from src.pipeline.logger import make_logger
from src.utils.create_filepaths import make_filepaths
from src.retrieval.evaluation.queries import EvaluationQueries
from src.retrieval.bm25 import RetrieverBM25
from src.settings import ChunkingMethods
from src.config import config_settings
from src.utils.filepaths_enum import FilePaths

from pathlib import Path 


def test_bm25(): 
    # load logger and filepaths 
    make_logger()
    make_filepaths()

    if ChunkingMethods.BASELINE in config_settings.user_settings.chunking_method: 
        # baseline 
        files = FilePaths.CHUNKS
    elif ChunkingMethods.SECTION_AWARE in config_settings.user_settings.chunking_method : # section aware chunking 
        files = FilePaths.SECTION_AWARE_CHUNKS
    else: 
        raise Exception('another chunking method')

    files = Path(files.value )

    q= EvaluationQueries.eq1

    r= RetrieverBM25()
    retrieved = r.retrieve(q, 4 )

    for score, retrieve in retrieved: 
        print(retrieve.paper_id)


test_bm25()