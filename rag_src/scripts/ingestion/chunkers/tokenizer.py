'''
contains tokenizer methods 
'''

import re 

class Tokenizer: 
    '''
    splits text based on tokens
    note, keep the input call as simple as possible 
        this is because the tokenizer is used in the ingestion phase with the chunked text 
        and also with the queries which have to be tokenized before putting into the retriever 
    '''
            
    @staticmethod
    def simple(text: str) -> list[str]:
        ''' split on word boundaries'''
        text = text.lower()
        list_words = re.findall(r"\b\w+\b", text) # /b word boundary, /w+ 1+ alphanumeric char 
        return list_words

    # can add complex tokenizer if wanted 
    # def complex()
