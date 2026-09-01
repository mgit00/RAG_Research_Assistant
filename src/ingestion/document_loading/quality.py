
from pathlib import Path


class Quality: 
    '''
    this does the quality check for the processed/parses papers 
    will state to remove or keep the documents based on the quality
    '''

    def __init__(self):
        pass


    def good_quality(self, path: Path ) -> bool: 
        '''
        returns true if the quality of the doc is good and worth keeping 
        returns false otherwise
        '''

        text = 

        return self.clean_text(text) and self.is_valid_doc(text)