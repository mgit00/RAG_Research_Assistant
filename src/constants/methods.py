
# '''
# used in method orchestrator 
# dont use in other methods, as it may cause circular import issues 
# '''

# from enum import Enum 


# # TODO: build out retrieval methods   
# # FIXME do this seperately for ease ... 

# class ChunkingMethods( Enum): 
#     '''
#     need str and enum so that serializing state/variable to json file 
#     means that the string is saved rather then object description
#     '''
#     # BASELINE= BaselineChunker
#     # SECTION_AWARE= SectionAwareChunker
#     BASELINE= 'baseline'
#     SECTION_AWARE= 'section_aware'

# # FIXME do this seperately for ease 
# class TokenizationMethods(Enum): 
#     '''
#     note: when assigning functions directly, python can sometimes mistake them for enum methods where self is inserted 
#     eg gives 'takes 2 positional arguments but 3 were given' error 
#     so, use staticmethod(), but this can cause issues with pylance in basemodel 
#     so it is best to create different tokenizer classes for each type of tokenizer 
#     '''
#     # SIMPLE= SimpleTokenizer
#     SIMPLE= 'simple'
#     COMPLEX= 'complex' # [ ] complex tokenizer 

# # FIXME do this seperately for ease 
# class RetrievalMethods( Enum): 
#     BM25= 'bm25'
#     DENSE= 'dense'
#     HYBRID= 'hybrid'
#     HYBRID_RERANKER = 'hybrid+reranker' 