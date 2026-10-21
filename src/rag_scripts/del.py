
# FIXME: can delete 

# from src.schemas.db_basemodel import SeenPapersInfo

# class SeenPapersInfo(BaseModel): 
#     '''
#     table format is: 
#     CREATE TABLE IF NOT EXISTS papers (
#         db_id INTEGER PRIMARY KEY AUTOINCREMENT, 
#         paper_id TEXT UNIQUE, 
#         status TEXT, 
#         url TEXT, 
#         doi TEXT, 
#         year INTEGER, 
#         citation_count INTEGER
#         )
#     '''

#     # db_id done automatically 

#     paper_id: str 
#     status : Literal['successful', 'failed'] 
#     url: str 
#     doi: str 
#     year: int 
#     citation_count: int 


# paper = SeenPapersInfo(paper_id='id', 
#                        status='successful', 
#                        url= 'ur', 
#                        doi= 'd', 
#                        year= 1,
#                        citation_count=2)
# print(paper)


# k = paper.model_dump().values()
# print(k)


# print(list(k))
# print(str(list(k)))


# a= ','.join(k)
# print(s)



from src.rag_scripts.data_ingestion.paper_db import PaperDB
print('here')
pdb = PaperDB()
pdb.open_db()
r= pdb.read_db()
pdb.close_db()
# python -m src.rag_scripts.del




# from enum import Enum 

# from src.rag_scripts.data_ingestion.chunking.baseline_chunker import BaselineChunker
# from src.rag_scripts.data_ingestion.chunking.section_aware_chunker import SectionAwareChunker

# # FIXME: figure out how to optimize retriever for ingestoin 
# '''
# bm25 ranker how to ensure that disk object stays in sync with code 
#     can read and write at every reindexing step but this is very computationally expensive 
#     better to read from disk at start up 
#     and save to disk at the end of the code 

#     this requires pipeline adjustment 
# resaving to disk 
# '''



# # [ ] delete 
# class ChunkingMethods( Enum): 
#     '''
#     need str and enum so that serializing state/variable to json file 
#     means that the string is saved rather then object description
#     '''
#     BASELINE= BaselineChunker
#     SECTION_AWARE= SectionAwareChunker

# # for method in ChunkingMethods: 
# #     print(method.value().driver) 
# #     print(method.name)

# #     print(ChunkingMethods[method.name])


# class Tokenizer: 
#     def __init__(self) -> None:
#         pass

# class TokenizationMethods(Enum): 
#     '''
#     note: when assigning functions directly, python can sometimes mistake them for enum methods where self is inserted 
#     eg gives 'takes 2 positional arguments but 3 were given' error 
#     so, use staticmethod(), but this can cause issues with pylance in basemodel 
#     so it is best to create different tokenizer classes for each type of tokenizer 
#     '''
#     SIMPLE= Tokenizer 

# class RetrieverBM25: 
#     def __init__(self) -> None:
#         pass


# class RetrievalMethods( Enum): 
#     BM25= RetrieverBM25
#     DENSE= 'dense'
#     HYBRID= 'hybrid'
#     HYBRID_RERANKER = 'hybrid+reranker' 




# for chunking in ChunkingMethods: 
#     for retrival in RetrievalMethods: 
#         print(chunking, retrival)
#         print(chunking.name)
# # python -m src.rag_scripts.del