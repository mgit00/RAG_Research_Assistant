from pathlib import Path

from src.constants.filepaths import FilePaths
from src.utils.logger import make_logger

import logging 

# DONE 

def make_filepaths(): 
    '''
    makes all filepaths given in filepaths_enum.py
    '''
    logger = logging.getLogger('main_logger')

    for filepath in FilePaths: 
        name, path = filepath.name, filepath.value
        Path(path).mkdir(parents=True, exist_ok=True ) # make the filepath if it doesnt exist 

        logger.debug(f'file path made for {name} and {path}')


# make_filepaths()

# python -m src.utils.create_filepaths



