'''
helper code for retrieval 
'''

from src.utils.filepaths_enum import FilePaths

from src.config import config_settings
from src.settings import ChunkingMethods
from src.utils.ingestion_basemodel import Chunk

from pathlib import Path 
import json 

import logging 

def load_chunks() -> list[Chunk]: 
    ''' 
    this loads all the chunks from the directory specified in user settings 
    '''
    logger = logging.getLogger('main_logger')

    # get all files in a folder 
    all_chunks = []

    ######## checking what happens when both ... 
    if ChunkingMethods.BASELINE in config_settings.user_settings.chunking_method: 
        # baseline 
        files = FilePaths.CHUNKS
    elif ChunkingMethods.SECTION_AWARE in config_settings.user_settings.chunking_method : # section aware chunking 
        files = FilePaths.SECTION_AWARE_CHUNKS
    else: 
        raise Exception('another chunking method')

    logger.debug(f'loading chunks from {files}')
    files = Path(files.value )


    # for path in files.glob('*.jsonl'): 
    #     # load file as dictionary 
    #     with open(path, 'r' ) as file: 
    #         # laod file as dictionary 
    #         data_dict = json.load(file) 
    #         chunk = Chunk(**data_dict) # convert to chunk for ease 
    #     all_chunks.append(chunk) # can be kept in Chunks format as well, but dict better for this code

    # return all_chunks 



# python -m src.retrieval.helper 
# 
# load_chunks() 



