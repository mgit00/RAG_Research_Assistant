'''
this handles the scoring of each retrieval method 
contains different benchmarks 
'''

import logging  

# TODO: implement 
class RetreivalMetrics: 
    def __init__(self): 
        self.logger =logging.getLogger('main_logger')


    def recall_at_k(self, k) : 
        ''' 
        scores 1 if relevant chunk is among top k results, 0 otherwise 
        '''

        # list of results 

