from RAG.ingestion.query_openalex.collect import Collect

'''
python -m tests.test_collect
'''

collect = Collect()

a= collect.collect_papers()

# print(a)