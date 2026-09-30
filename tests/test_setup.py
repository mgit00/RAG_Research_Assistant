import pytest 
from rag_scripts.pipeline.logger import make_logger
from config.config_settings import config_settings
from pathlib import Path 
import logging


'''logger test'''
@pytest.fixture(autouse=True) 
# fixture is done to say to pytest: automatically run this reset code before every individual test function
    # otherwise, it can inherits a broken or hijacked logger state from a previous run
    # and old logger gets returned in if logger.hasHandlers() line
    # can also do logger.handlers.clear() 
    # this process happens because: pytest keeps the Python process alive st. second test that runs will see that the logger object already exists in memory from the first test, then skips initialization logic completely, and returns unconfigured WARNING logger 
    # autouse means specific call has to be made to activate/create fixture 
def logger(): 
    return make_logger()


# passes in fixture, explainantion given in logger.py 
def test_logger(logger): 
    '''
    test the logger set up 
    '''
    # with pytest.raises(ValueError)
    # logger = make_logger()
    print('logger is: ' , make_logger)
    assert Path('src/logger.log').is_file() 
    assert type(logger) == logging.Logger

'''config test'''
def test_config(): 
    settings = config_settings
    print('settigns' , settings)

    assert True 


# python -m pytest tests/test_setup.py -sv