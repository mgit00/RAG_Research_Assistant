'''
contains tokenizer methods 
'''

import re 
from schemas.ingestion_basemodel import Chunk

# DONE: used in data_ingestion_driver.py
class SimpleTokenizer: 
    '''
    splits text based on tokens 
    '''
            
    @staticmethod
    def tokenize(text: str) -> list[str]:
        ''' split on word boundaries'''
        text = text.lower()
        list_words = re.findall(r"\b\w+\b", text) # /b word boundary, /w+ 1+ alphanumeric char 
        return list_words

