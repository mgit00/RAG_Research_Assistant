'''
this contains the references to the datamodels
'''

from dataclasses import dataclass

from scripts.ingestion.retrievers.bm25 import RetrieverBM25
from scripts.ingestion.retrievers.dense import DenseRetriever
from scripts.ingestion.retrievers.hybrid import HybridRetriver
from scripts.ingestion.retrievers.reranker import Reranker


@dataclass
class RetrieverManager: 
    '''
    contains the references to the datamodels which are automatically opened and closed 
    data will be opened and closed at app_start.py
    internal data manipulation can be done throughout the code 

    # NOTE that the classes are initalized but the data is not init/spun up here or below 
    '''
    # # paperdb_class: PaperDB 
    # retrieverbm25_class_baseline_chunking: RetrieverBM25 
    # retrieverbm25_class_section_aware_chunking: RetrieverBM25 
    # retriever_dense_class_baseline_chunking: DenseRetriever
    # retriever_dense_class_section_aware_chunking: DenseRetriever
    # retriever_hybrid_class_baseline_chunking: HybridRetriver
    # retriever_hybrid_class_section_aware_chunking: HybridRetriver
    # reranker: Reranker

    def __init__(self): 
        self.retrieverbm25_class_baseline_chunking=RetrieverBM25('BM25_Baseline')
        self.retrieverbm25_class_section_aware_chunking=RetrieverBM25('BM25_SectionAware') 
        self.retriever_dense_class_baseline_chunking = DenseRetriever('Dense_Baseline') 
        self.retriever_dense_class_section_aware_chunking= DenseRetriever('Dense_SectionAware') 
        self.retriever_hybrid_class_baseline_chunking= HybridRetriver(mode= 'baseline') 
        self.retriever_hybrid_class_section_aware_chunking= HybridRetriver(mode='section_aware')
        self.reranker= Reranker()



    ### data managers ---- 
    # DONE: create open_data_manager for lifecycle where seen_papers db and retrievers are placed into working memory at start 
    def open_data_manager(self) -> None: 
        '''
        this opens all the datamodels which will be used during code 
        use the data_manager instance to do all adjustments 
        # can peridocically call close_data_manager, open_data_manager to sync working data model to disk data 
        '''
        # data_management.py, data_manager alreaded established connections to data holders  
        # # open and get db table # NOTE done seperatedly for ingestion downloading phase only 
        # data_manager.paperdb_class.open_db()
        # data_manager.paperdb_class.get_table() # NOTE: this has to be done only once here, no need to do again when inputing new rows

        # get or make bm25 retrievers 
            # baseline 
        self.retrieverbm25_class_baseline_chunking.get_init_retriever()
            # section_aware 
        self.retrieverbm25_class_section_aware_chunking.get_init_retriever()

        # get or make dense retrievers 
            # baseline 
        self.retriever_dense_class_baseline_chunking.get_init_retriever()
            # section_aware 
        self.retriever_dense_class_section_aware_chunking.get_init_retriever()

        # just initialize hybrid retriever, no need to get or make them 
        self.retriever_hybrid_class_baseline_chunking.get_init_retriever(self.retrieverbm25_class_baseline_chunking, self.retriever_dense_class_baseline_chunking)
        self.retriever_hybrid_class_section_aware_chunking.get_init_retriever(self.retrieverbm25_class_section_aware_chunking, self.retriever_dense_class_section_aware_chunking)
        
        pass 

    # DONE: create close_data_manager which closes up the connections of the working memory stored data 
    def close_data_manager(self) -> None: 
        '''
        this closes all the datamodels which were be used during code 
        use the data_manager instance to do all adjustments 
        ensure that the updated data in working memory is used to update disk data 
        '''
        # # close db to free up memory 
        # data_manager.paperdb_class.close_db()

        # save all retrievers to preserve updates 
        self.retrieverbm25_class_baseline_chunking.save_retriever()
        self.retrieverbm25_class_section_aware_chunking.save_retriever()
        self.retriever_dense_class_baseline_chunking.save_retriever()
        self.retriever_dense_class_section_aware_chunking.save_retriever()
        # nothgin to close for hybrid retrievers or reranker
        pass 
    

'''
paper_db class 
seen_papers.db is used for papers seen in querying openalex, downloading, and parsing full text 
    if successful, it means that the full text is available in disk to access under processed/ 
    if failed, it means that the paper couldn't be processed, parsed, or quality checked, and that it cannot be accessed in disk 

'''
# # keep a reference to update from app_start.py 
# data_manager = DataManager(
#                            retrieverbm25_class_baseline_chunking=RetrieverBM25('BM25_Baseline'), 
#                            retrieverbm25_class_section_aware_chunking=RetrieverBM25('BM25_SectionAware') , 
#                             retriever_dense_class_baseline_chunking = DenseRetriever('Dense_Baseline'), 
#                             retriever_dense_class_section_aware_chunking= DenseRetriever('Dense_SectionAware'), 
#                             retriever_hybrid_class_baseline_chunking= HybridRetriver(mode= 'baseline'), 
#                             retriever_hybrid_class_section_aware_chunking= HybridRetriver(mode='section_aware'),
#                             reranker= Reranker()) # this empty reference will eventually be written over in app_start.py 

retriever_manager = RetrieverManager()
