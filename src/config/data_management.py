'''
this contains the references to the datamodels
'''

from dataclasses import dataclass

from src.rag_scripts.data_ingestion.paper_db import PaperDB
from src.rag_scripts.inference.retrievers.bm25 import RetrieverBM25


@dataclass
class DataManager: 
    '''
    contains the references to the datamodels which are automatically opened and closed 
    data will be opened and closed at app_start.py
    internal data manipulation can be done throughout the code 

    # NOTE that the classes are initalized but the data is not init/spun up here or below 
    '''
    paperdb_class: PaperDB 
    retrieverbm25_class_baseline_chunking: RetrieverBM25 
    retrieverbm25_class_section_aware_chunking: RetrieverBM25 
    


# keep a reference to update from app_start.py 
data_manager = DataManager(paperdb_class=PaperDB(), 
                           retrieverbm25_class_baseline_chunking=RetrieverBM25(), 
                           retrieverbm25_class_section_aware_chunking=RetrieverBM25()  ) # this empty reference will eventually be written over in app_start.py 


# @dataclass
# class DataManager: 
#     '''
#     contains the references to the datamodels which are automatically opened and closed 
#     data will be opened and closed at app_start.py
#     internal data manipulation can be done throughout the code 

#     # NOTE that the classes are not initialized or spun up here in this class OR even below 
#     use field(default_factory='Class') if automatic instantiation is wanted 
#     '''
#     paperdb_class: PaperDB|None 
#     retrieverbm25_class_baseline_chunking: RetrieverBM25|None 
#     retrieverbm25_class_section_aware_chunking: RetrieverBM25|None 
    


# # keep a reference to update from app_start.py 
# data_manager = DataManager(paperdb_class=None, 
#                            retrieverbm25_class_baseline_chunking=None, 
#                            retrieverbm25_class_section_aware_chunking=None  ) # this empty reference will eventually be written over in app_start.py 