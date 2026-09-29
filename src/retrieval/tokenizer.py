'''
contains tokenizer methods 
'''

import re 
from src.utils.ingestion_basemodel import Chunk
from src.settings import TokenizationMethods

class Tokenizer: 
    '''
    splits text based on tokens 
    '''
    # @staticmethod
    # def tokenize_chunks( chunks_list: list[str]) -> list[list[str]]: 
    #         ''' returns list of tokenized text with associated Chunk instance'''
    
    #         tokenized_list= [] # (tokenized text, chunk instnace)
    #         for chunk in chunks_list: 
    #             tokenized = Tokenizer.simple(chunk)
    #             tokenized_list.append(tokenized)
    
    #         return tokenized_list 

    @staticmethod
    def apply_tokenization(method: TokenizationMethods, text: str) -> list[str]| None : 
        '''
        returns list of tokenized text 
        this is done according to method specified 
        '''
        if method == TokenizationMethods.SIMPLE: 
            return Tokenizer.simple(text)

        else: 
            raise Exception('applied tokenziation method which hasnt been implemneted yet')
        return 
            
    
    @staticmethod
    def simple(text: str) -> list[str]:
        ''' split on word boundaries'''
        text = text.lower()
        list_words = re.findall(r"\b\w+\b", text) # /b word boundary, /w+ 1+ alphanumeric char 
        return list_words

