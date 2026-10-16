# '''
# this contains the driver code for the rag app
# '''
# # FIXME delete file, not used anymore 
# # # TODO: figure out ingestion and inference step seperation 
# # '''
# # data ingestion is completely seperate from retrival
# # so, i can split the functoins up by time or a function to determine when to add more data to retriver 
# # ingestion = write 
# # retrival = read 
# #     make script so that when the eval scores are too low or when there are a certain number of queries
# #     then there is more ingestion of documents 
# # '''

# # from src.utils.logger import make_logger
# # from src.utils.create_filepaths import make_filepaths

# # import logging 

# # class AppDriver: 
# #     '''
# #     driver code for the rag application 
# #     deals with retrival phase mainly 
# #     TODO: finally, the ingestion phase is done in the backend at live application- but temporarily done by command of user 
# #     the ingestion phase can be manually caused by the user if wanted, through the api connection 

# #     '''
# #     def __init__(self) -> None:
# #         pass

# #     def driver(self): 
# #         # TODO load logger 
# #         make_logger()
# #         logger = logging.getLogger('main_logger')
# #         logger.debug('driver code started, logger created')

# #         # TODO create filepaths 
# #         make_filepaths()
# #         logger.debug('filepaths created')

# #         # [ ] load in retrivers 

# #         # [ ] spin up api connection 

# #         ### --- 
# #         '''
# #         ingestion can be done by api- the driver code for this is in data_ingestion_driver.py
# #         '''

# #         '''
# #         retrival can be commanded by api - the driver code for this will be in retrival_driver.py
# #         # TODO: retrival_driver.py 
# #         # '''
# #         ### --- 

# #         # [ ] close up retrivers 


