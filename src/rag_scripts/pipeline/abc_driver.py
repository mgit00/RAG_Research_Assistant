'''
this file contains the abstract base class for the drivers

the code for all the moving parts of the ingestion step became too unruly without a standardized code structure 
implement the abc class to try to help with that 
'''

# CALL: can't instantiate the abc with abstractmethods by itself, call the drivers which use this code 

from abc import ABC, abstractmethod # abstractclassmethod deprecated 
import logging

from src.utils.logger import make_logger 

class ABCDriver(ABC): 
    # all drivers share the logger, can init here 
    def __init__(self) : # TODO: can add *kwargs???
        make_logger()
        self.logger = logging.getLogger('main_logger')

    @abstractmethod
    def run_driver(self) -> None: 
        ''' the inherited class has to make this function''' 
        pass 
