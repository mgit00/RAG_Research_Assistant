'''
this handles the scoring of each retrieval method 
contains different benchmarks 
'''

from src.evaluation.queries import EvaluationQuery
from src.schemas.ingestion_basemodel import Chunk

from src.config.rag_settings import rag_settings

class RetreivalMetrics: 
    
    @staticmethod
    def average_score( scores: list[int]): 
        '''
        each metric score is calcualted across the eval query set 
        so, to get final score, take the average
        '''
        return sum(scores)/ len(scores)


    @staticmethod 
    def recall_at_k(eval_query: EvaluationQuery, results_metadata: list[tuple[float, Chunk] ]) -> float: 
        ''' 
        measures coverage
        percentage of queries for which the ground-truth relevant document is found anywhere within the top K results
        scores 1 if relevant chunk is among top k results, 0 otherwise 
        '''
        # get top k 
        results = results_metadata[:rag_settings.retrival_k]

        paper_results = [ result[1].paper_id for result in results ]

        for paper in eval_query.relevant_paper: 
            if paper in paper_results: 
                return 1 
        return 0 
       


    @staticmethod
    def mrr(eval_query: EvaluationQuery, results_metadata: list[tuple[float, Chunk] ]) -> float: 
        '''
        mean reciprocal rank, measures quality of first occurance
        measures how deep down the list the first relevant document appear
        '''
        results = [result[1].paper_id for result in results_metadata]
        
        for paper in eval_query.relevant_paper: 
            if paper not in results: 
                continue 
            score_raw = results.index(paper) # find first instance of paper 
            
            return 1/ (score_raw+ 1) # for indexing, also prevents div by 0 error  
        
        return 0 
        raise ValueError(f'evaluation query paper {eval_query.model_dump()} not in corpus')

        # if eval_query.relevant_paper[0] not in results: 
        #     # raise ValueError(f'evaluation query paper {eval_query.model_dump()} not in corpus')
        #     return 0
        # score_raw = results.index(eval_query.relevant_paper[0]) # find first instance of paper 

        # return 1/ (score_raw+ 1) # for indexing, also prevents div by 0 error  
         



    # TODO: precision at k : out of the K documents retrieved, how many are actually relevant
        # if you retrieve 5 docs and 2 are useful = Precision@5 is 40%