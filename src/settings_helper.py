from enum import Enum 



# methods 
from src.ingestion.chunking_methods.baseline_chunker import BaselineChunker
from src.ingestion.chunking_methods.section_aware_chunker import SectionAwareChunker

from src.retrieval.tokenizer import Tokenizer

from src.retrieval.bm25 import RetrieverBM25

class FilePaths(str,Enum): # inherit str to make environment string parsing error-free 
    '''
    tracks all the filepaths in an easily accessible way 
    '''
    # HOLD= 'hold' # default value for config settings
    #     # need this since i cannot assign the class itself as a default value 
    #     # rest of vars will still be accessible 
        
    METADATA= 'data/metadata'
    RAW_PDFS= 'data/raw'

    DEAD_LETTER_QUEUE= 'data/dead_letter_queue'

    PROCESSED_PDFS = 'data/processed'
    PROCESSED_PDFS_READABLE= 'data/processed/readable'

    CHUNKS = 'data/chunks'
    SECTION_AWARE_CHUNKS = 'data/section_chunks'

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


# python -m src.settings_helper.py

print(TokenizationMethods)