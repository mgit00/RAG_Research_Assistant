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

    # FIXME deal with duplicates .... 
    @staticmethod 
    def recall_at_k(eval_query: EvaluationQuery, results_metadata: list[tuple[float, Chunk] ]) -> float: 
        ''' 
        measures coverage
        percentage of queries for which the ground-truth relevant document is found anywhere within the top K results
        scores 1 if relevant chunk is among top k results, 0 otherwise 
        '''
        # get top k 
        paper_results = list(set([result[1].paper_id for result in results_metadata]))

        paper_results = paper_results[:rag_settings.retrival_k]

        count = 0 
        for paper in eval_query.relevant_paper: 
            if paper in paper_results: 
                count += 1 
        return count / len(eval_query.relevant_paper)

    @staticmethod 
    def success_at_k(eval_query: EvaluationQuery, results_metadata: list[tuple[float, Chunk] ]) -> float:
        ''' 
        measures coverage
        scores 1 if relevant chunk is among top k results, 0 otherwise 
        '''
        # get top k 
        paper_results = list(set([result[1].paper_id for result in results_metadata]))

        paper_results = paper_results[:rag_settings.retrival_k]

        for paper in eval_query.relevant_paper: 
            if paper in paper_results: 
                return 1 
        return 0 

    
    # TODO: success at 5 is above, change to recall at 5: all relevant papers in top 5 / relevant papers 

    @staticmethod
    def mrr(eval_query: EvaluationQuery, results_metadata: list[tuple[float, Chunk] ]) -> float: 
        '''
        mean reciprocal rank, measures quality of first occurance
        measures how deep down the list the first relevant document appear
        '''
        results = list(set([result[1].paper_id for result in results_metadata]))

        scores = [0.0] # if paper is past cutoff k point 
        for paper in eval_query.relevant_paper: 
            if paper not in results: 
                continue 
            score_raw = results.index(paper) # find first instance of paper 
            scores.append(1/ (score_raw+ 1))
            # return 1/ (score_raw+ 1) # for indexing, also prevents div by 0 error  
        
        return max (scores)
        # return 0 # the paper is past the cutoff_k point, score 0 
        # raise ValueError(f'evaluation query paper {eval_query.model_dump()} not in corpus')

         



    # TODO: precision at k : out of the K documents retrieved, how many are actually relevant
        # if you retrieve 5 docs and 2 are useful = Precision@5 is 40%