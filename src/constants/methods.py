
'''
used in method orchestrator 
dont use in other methods, as it may cause circular import issues 
'''

from enum import Enum 


# methods 
from rag_scripts.data_ingestion.chunking.baseline_chunker import BaselineChunker
from rag_scripts.data_ingestion.chunking.section_aware_chunker import SectionAwareChunker

from rag_scripts.data_ingestion.embedding_generation.tokenizer import Tokenizer

from rag_scripts.data_ingestion.vector_storage.bm25 import RetrieverBM25

class ChunkingMethods( Enum): 
    '''
    need str and enum so that serializing state/variable to json file 
    means that the string is saved rather then object description
    '''
    BASELINE= BaselineChunker
    SECTION_AWARE= SectionAwareChunker

class TokenizationMethods(Enum): 
    '''
    note: when assigning functions directly, python can sometimes mistake them for enum methods where self is inserted 
    eg gives 'takes 2 positional arguments but 3 were given' error 
    so, use staticmethod(), but this can cause issues with pylance in basemodel 
    so it is best to create different tokenizer classes for each type of tokenizer 
    '''
    SIMPLE= Tokenizer 

class RetrievalMethods( Enum): 
    BM25= RetrieverBM25
    DENSE= 'dense'
    HYBRID= 'hybrid'
    HYBRID_RERANKER = 'hybrid+reranker' 