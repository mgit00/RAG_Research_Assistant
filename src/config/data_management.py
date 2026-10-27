'''
this contains the references to the datamodels
'''

from dataclasses import dataclass

from src.rag_scripts.data_ingestion.paper_db import PaperDB
from src.rag_scripts.inference.retrievers.bm25 import RetrieverBM25
from src.rag_scripts.inference.retrievers.dense import DenseRetriever
from src.rag_scripts.inference.retrievers.hybrid import HybridRetriver
from src.rag_scripts.inference.retrievers.reranker import Reranker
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
    retriever_dense_class_baseline_chunking: DenseRetriever
    retriever_dense_class_section_aware_chunking: DenseRetriever
    retriever_hybrid_class_baseline_chunking: HybridRetriver
    retriever_hybrid_class_section_aware_chunking: HybridRetriver
    reranker: Reranker
    

'''
paper_db class 
seen_papers.db is used for papers seen in querying openalex, downloading, and parsing full text 
    if successful, it means that the full text is available in disk to access under processed/ 
    if failed, it means that the paper couldn't be processed, parsed, or quality checked, and that it cannot be accessed in disk 

'''
# keep a reference to update from app_start.py 
data_manager = DataManager(paperdb_class=PaperDB(), 
                           retrieverbm25_class_baseline_chunking=RetrieverBM25('BM25_Baseline'), 
                           retrieverbm25_class_section_aware_chunking=RetrieverBM25('BM25_SectionAware') , 
                            retriever_dense_class_baseline_chunking = DenseRetriever('Dense_Baseline'), 
                            retriever_dense_class_section_aware_chunking= DenseRetriever('Dense_SectionAware'), 
                            retriever_hybrid_class_baseline_chunking= HybridRetriver(mode= 'baseline'), 
                            retriever_hybrid_class_section_aware_chunking= HybridRetriver(mode='section_aware'),
                            reranker= Reranker()) # this empty reference will eventually be written over in app_start.py 


