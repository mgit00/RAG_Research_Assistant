'''
constant types for the model 
''' 

from enum import Enum 

# CALL: pulled in make_filepaths from create_filepaths.py
# TODO may add more as needed

class FilePaths(str,Enum): # inherit str to make environment string parsing error-free 
    '''
    tracks all the filepaths in an easily accessible way 
    '''
    # HOLD= 'hold' # default value for config settings
    #     # need this since i cannot assign the class itself as a default value 
    #     # rest of vars will still be accessible 
        
    METADATA= 'data/metadata'
    RAW_PDFS= 'data/raw'

    # DEAD_LETTER_QUEUE= 'data/dead_letter_queue'
    SEEN_PAPERS= 'data/metadata' # /seen_papers.db, just make the file here 

    PROCESSED_PDFS = 'data/processed'
    PROCESSED_PDFS_READABLE= 'data/processed/readable'

    CHUNKS = 'data/chunks'
    CHUNKS_READABLE = 'data/chunks/readable'
    SECTION_AWARE_CHUNKS = 'data/section_chunks'
    SECTION_AWARE_CHUNKS_READABLE = 'data/section_chunks/readable'

    RETRIEVER_RESPONSES = 'retrievers/responses' # /eval_query_responses.jsonl
    RETRIEVERS= 'retrievers' 