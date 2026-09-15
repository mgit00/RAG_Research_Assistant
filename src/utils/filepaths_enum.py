from enum import Enum

'''
holds all the enum classes for src 
    used for clean code
'''

class FilePaths(str,Enum): # inherit str to make environment string parsing error-free 
    '''
    tracks all the filepaths in an easily accessible way 
    '''
    # HOLD= 'hold' # default value for config settings
    #     # need this since i cannot assign the class itself as a default value 
    #     # rest of vars will still be accessible 
        
    METADATA= 'data/metadata'
    RAW_PDFS= 'data/raw'
    PROCESSED_PDFS = 'data/processed'
    CHUNKS = 'data/chunks'
  