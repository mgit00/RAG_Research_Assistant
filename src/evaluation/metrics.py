'''
this handles the scoring of each retrieval method 
contains different benchmarks 
'''

import logging

from src.config.rag_settings import rag_settings


# TODO: implement 
class RetreivalMetrics: 
    
    @staticmethod
    def average_score( scores: list[int]): 
        '''
        each metric score is calcualted across the eval query set 
        so, to get final score, take the average
        '''
        return sum(scores)/ len(scores)

    @staticmethod
    def recall_at_k(correct_papers: str, results_metadata: list[] ) : 
        ''' 
        percentage of queries for which the ground-truth relevant document is found anywhere within the top K results
        scores 1 if relevant chunk is among top k results, 0 otherwise 
        '''
        # list of results should be # TODO 
        if correct_papers[0] in results: 
            return 1 
        else: 
            return 0 


        



    @staticmethod
    def mmr(results: list[int]): 
        '''
        mean reciprocal rank 
        measures how deep down the list the first relevant document appear
        '''
        pass 

    # TODO: precision at k : out of the K documents retrieved, how many are actually relevant
        # if you retrieve 5 docs and 2 are useful = Precision@5 is 40%