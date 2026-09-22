
from pathlib import Path
from src.utils.ingestion_basemodel import Document

import re 
import logging 

class Quality: 
    '''
    this does the quality check for the processed/parses papers 
    will state to remove or keep the documents based on the quality
    '''

    def __init__(self):
        self.logger = logging.getLogger('main_logger')

    def clean_text(self, text:str) -> str: 
        '''
        normalize the spaces in the text
        '''
        # normalize whitespace 
        text = re.sub(pattern = r"[ \t]+", repl=' ', string= text )
        # normalize newlines 
        text = re.sub(pattern = r"\n{3,}", repl= "\n\n",string= text) # for excessive \n

        # remove leading and training whitespaces 
        text= text.strip()
        return text 
    
    def good_quality(self, text  ) -> bool: # minimial intake- take in text, not entire Document 
        '''
        returns true if the quality of the doc is good and worth keeping 
        returns false otherwise
        '''
        no_text = not text 
        short_text= len(text) < 2000 
        too_few_chars = sum(chr.isalpha() for chr in text) < 1000

        if no_text or short_text or too_few_chars :
            # if there is no text, too short text, or too few alphanumeric chars in text, it is not good quality
            self.logger.info(f'parsed text is bad quality for the following reasons: no text {no_text}, short text {short_text}, too few chars {too_few_chars}' )
            return False 
        
        else: 
            self.logger.debug('good quality parsed text, worth keeping in corpus')
            return True

