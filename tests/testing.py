

'''
used for testing various functionalities 
'''


from src.rag_scripts.data_ingestion.paper_db import PaperDB
from src.schemas.db_basemodel import SeenPapersInfo


# class TestingPaperDB: 
#     p1 =  SeenPapersInfo(
#         paper_id="example_paper_id_1",
#         status="successful",
#         url="url 1",
#         doi="12345",
#         year=2000,
#         citation_count=12
#     )
#     p2 =  SeenPapersInfo(
#         paper_id="example_paper_id_2",
#         status="failed",
#         url="url 1",
#         doi="12345",
#         year=2000,
#         citation_count=12
#     )
#     p3 =  SeenPapersInfo(
#         paper_id="example_paper_id_3",
#         status="successful",
#         url="url 1",
#         doi="12345",
#         year=2000,
#         citation_count=12
#     )
#     p4 =  SeenPapersInfo(
#             paper_id="example_paper_id_4",
#             status="successful",
#             url="url 1",
#             doi="12345",
#             year=2000,
#             citation_count=12
#         )

#     papers = [p1,p2,p3, p4] # list of basemodels seenpapersinfo 

#     paper_id= 'example_paper_id_1'

#     def trial(self): 
#         print('here')

#         pdb = PaperDB()
#         pdb.open_db()
#         print(pdb.connection)

#         pdb.get_table() # need to only do once 

#         pdb.batch_insert_papers(self.papers)
#         pdb.read_db()

#         pdb.search(self.paper_id)

#         pdb.close_db()
#         pass 

# # TestingPaperDB().trial()


from src.rag_scripts.inference.retrievers.bm25 import RetrieverBM25
from src.evaluation.queries import EvaluationQueries

class TestingBM25: 
    '''
    test the retriever 
    '''
    # generated example is below: 
    example_tokenized_corpus = [
        ["python", "is", "an", "interpreted", "high-level", "programming", "language", "used", "heavily", "in", "ai", "and", "machine", "learning"],
        ["the", "capital", "city", "of", "france", "is", "paris", "known", "for", "its", "art", "fashion", "and", "gastronomy"],
        ["machine", "learning", "models", "require", "clean", "tokenized", "data", "to", "perform", "accurate", "text", "retrieval"],
        ["leonardo", "da", "vinci", "painted", "the", "mona", "lisa", "in", "florence", "italy", "during", "the", "renaissance"]
    ]

    example_associated_queries = [
        "What programming language do people use for AI?",
        "Where is the Mona Lisa located?",
        "How do I clean data for text retrieval?"
    ]

    def test_creation(self): 
        '''
        initially, do the retriever creation with the tokenized chunks
        ''' 
        # ap= AppStart()
        # ap.run_driver()

        ret =RetrieverBM25()
        ret.get_init_retriever() 
        ret.ingestion_reindex(self.example_tokenized_corpus, self.example_associated_queries)
        ret.save_retriever()
        print(ret.current_bundle)

        # ap.close_driver()

    def test_retrival(self): 
        print('here')
        ret =RetrieverBM25()
        ret.get_init_retriever() 

        result = ret.retrieve(self.example_associated_queries[0])

        # print(ret.current_bundle)
        # print(result)
        for r in result: 
            print(r[0], r[1].text_chunk[:50])

    # def test_scoring(self): 
    #     # get queries 
        
        


# TestingBM25().test_creation()
# TestingBM25().test_retrival()



#---- 
from src.pipeline.app_start import AppStart

class TestingIngestion: 
    QUERIES= [
            "retrieval augmented generation",
            "large language models",
            # 'W4319662928', 
            # 'ChatGPT for good? On opportunities and challenges ',
            # "W4389519118",
            # "W4389984066",
            # "W4393147129",
            # "W4402670290",
            # "W4411630045",

            # "transformers",
            # "text embeddings",
            # "vector databases",
            # "LLM agents",
            # "RAG evaluation",
        ]

    def trial(self): 
        ap= AppStart()
        ap.run_driver()
        ap.api_spinup()
        ap.ingestion_phase(self.QUERIES)

        ap.close_driver()

    def trial_retrieval(self): 
        ap= AppStart()
        ap.run_driver()
        # ap.api_spinup()
        # ap.ingestion_phase(self.QUERIES)
        res = ap.retrieval_phase("What programming language do people use for AI?")
        
        for k, v in res.items(): 
            print(k)
            vals= v[:5]
            for score, val in vals: 
                print(score, val.text_chunk[:50])

        ap.close_driver()

    def trial_evaluation(self): 
        ap= AppStart()
        ap.run_driver()
        # ap.api_spinup()
        # ap.ingestion_phase(self.QUERIES)

        res = ap.evaluation_retrieval()        
        print(res)
        ap.close_driver()
     
# TestingIngestion().trial()
# TestingIngestion().trial_retrieval()
# TestingIngestion().trial_evaluation()


import uvicorn 
from src.config.config_settings import config_settings

class TestingAPI: 
    def test_grow_coprus(self): 
        queries = [
                    "retrieval augmented generation",
                    "large language models",
                ]

        ap= AppStart()
        ap.run_driver()
    def api_lifespan(self): 
        uvicorn.run(
                    'src.rag_scripts.api_connections.api:app', # NOTE: this format requires that this file be called from src. ... as py module 
                    host = config_settings.host, 
                    port = config_settings.port, 
                    reload = False 
                )

        
# TestingAPI().test_grow_coprus()
TestingAPI().api_lifespan()



# from src.constants.filepaths import FilePaths

# from pathlib import Path 

# p = Path(FilePaths.PROCESSED_PDFS.value) 
# fs= list(p.glob('*.jsonl'))
# print(fs)


# python -m tests.testing




# '''
# testing for bm25
# ''' 

# from utils.logger import make_logger
# from src.utils.create_filepaths import make_filepaths
# from evaluation.queries import EvaluationQueries
# from rag_scripts.data_ingestion.vector_storage.bm25 import RetrieverBM25
# from config.user_settings import ChunkingMethods
# from config.config_settings import config_settings


# from pathlib import Path 


# def test_bm25(): 
#     # load logger and filepaths 
#     make_logger()
#     make_filepaths()

#     if ChunkingMethods.BASELINE in config_settings.user_settings.chunking_method: 
#         # baseline 
#         files = config_settings.developer_settings.filepaths.CHUNKS
#     elif ChunkingMethods.SECTION_AWARE in config_settings.user_settings.chunking_method : # section aware chunking 
#         files = config_settings.developer_settings.filepaths.SECTION_AWARE_CHUNKS
#     else: 
#         raise Exception('another chunking method')

#     files = Path(files.value )

#     q= EvaluationQueries.eq1

#     r= RetrieverBM25(files, 
#                      config_settings.user_settings.chunking_method, 
#                      config_settings.user_settings.tokenization_method)
#     retrieved = r.retrieve(q )

#     for score, retrieve in retrieved: 
#         print(retrieve.paper_id)


# test_bm25()
