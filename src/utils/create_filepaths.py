from config.config_settings import config_settings
from pathlib import Path


from utils.logger import make_logger

import logging 

# DONE: call in main driver 
def make_filepaths(): 
    '''
    makes all filepaths given in filepaths_enum.py
    '''
    logger = logging.getLogger('main_logger')
    
    filepaths= list(config_settings.developer_settings.filepaths)

    for filepath in filepaths: 
        name, path = filepath.name, filepath.value
        Path(path).mkdir(parents=True, exist_ok=True ) # make the filepath if it doesnt exist 

        logger.debug(f'file path made for {name} and {path}')


# make_filepaths()

# python -m src.utils.create_filepaths
