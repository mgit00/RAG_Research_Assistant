import logging 
from pathlib import Path

# [x]: call in main driver 
def make_logger() -> logging.Logger: 
    '''
    creates logger 
        will write to console and also to .log file 
    levels: DEBUG, INFO, WARNING, ERROR, and CRITICAL
    '''
    # Path('logger.log').mkdir(parents=True, exist_ok=True ) # make the directory for filepath if it doesnt exist 


    logger =logging.getLogger('main_logger')

    if logger.hasHandlers(): 
        logger.critical('logger has handlers already') 
        # instead of return, can also do: logger.handlers.clear()
        # logger.handlers.clear()
        return logger # prevents creating multiple logs if the funciton is called multiple times 


    # logger.propagate = False # can force propagate to False so it doesn't duplicate up to root frameworks

    level_attr = getattr(logging, 'debug'.upper()) # similar to logging.DEBUG
    log_format = logging.Formatter("[] %(levelname)-8s [%(filename)s] %(message)s") # can also put %(asctime)s

    # main logger 
    logger.setLevel(level_attr)

    # stream handler needed for printing 
    console = logging.StreamHandler()
    console.setLevel(level_attr) # logging.DEBUG
    console.setFormatter(log_format)
    logger.addHandler(console)


    # file handler needed for writign to file -- can also be done with: 
        # logging.basicConfig(filename ='src/logger.log', filemode='w',  level = level_attr)
    logger_file = logging.FileHandler("logger.log", mode="w")
    logger_file.setLevel(logging.INFO)
    logger_file.setFormatter(log_format)
    logger.addHandler(logger_file)



    logger.info('created logger')

    return logger 


# make_logger()

    
