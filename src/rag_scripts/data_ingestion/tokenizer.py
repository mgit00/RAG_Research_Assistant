'''
contains tokenizer methods 
'''

import re 

class Tokenizer: 
    '''
    splits text based on tokens
    '''
            
    @staticmethod
    def simple(text: str) -> list[str]:
        ''' split on word boundaries'''
        text = text.lower()
        list_words = re.findall(r"\b\w+\b", text) # /b word boundary, /w+ 1+ alphanumeric char 
        return list_words

    # TODO: do complex tokenizer 
    # def complex()
