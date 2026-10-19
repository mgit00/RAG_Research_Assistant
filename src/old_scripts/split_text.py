# '''
# contains sub drivers for splitting text through chunking and tokenization 
# '''

# # FIXME remove this and integrate with ingestion pipleine 


# from src.pipeline.abc_driver import ABCDriver

# from src.schemas.ingestion_basemodel import Document, Chunk

# # chunking 
# from src.rag_scripts.data_ingestion.chunking.baseline_chunker import BaselineChunker
# from src.rag_scripts.data_ingestion.chunking.section_aware_chunker import SectionAwareChunker
# # tokenization 
# from src.rag_scripts.data_ingestion.tokenizer import Tokenizer

# from tqdm import tqdm

# class SplitText(ABCDriver): 
#     '''
#     this class is used to manage all the data created with the various chunking and tokenization methods
#     given list of documents, hold in memory the chunked and tokenized texts 
#     '''

#     def __init__(self, documents: list[Document]):
#         super().__init__()
#         self.logger.debug('now splitting full text with chunking and tokenization')

#         self.documents= documents 

#         # list of lists of strings = list of tokenized chunks 
#         # chunked 
#         self.chunked_only_baseline= [] # list of Chunk objects 
#         self.chunked_only_section_aware = []
#         # chunked and tokenized 
#         self.baseline_simple= [] # FIXME may have to readjust depending on what other retrivers require
#         self.baseline_complex= []
#         self.section_aware_simple= []
#         self.section_aware_complex= []
#         # TODO can add more variations if wanted 


#         # TODO: may be better to merge class with chunk full text for ease of code
    
#     def run_driver(self) -> None:
#         '''
#         for the given documents, chunk and tokenize 
#             do this 1 document at a time rather than batching the chunking and tokenization steps 
#             this will ensure that if something breaks in the function, then the progress wont be lost 
#             this also uses less memory 
#             # FIXME, the document is being put into seen_papers before exiting tokenization loop.... can improce realiability with doing this practice 
#             # FIXME to do this, can merge entire process into process_apepr_Responses in Ingestion class 
#         save the results to the class instantiation 
    
#         # CALL: the documents given in init
#         '''

#         # baseline chunker 
#         baseline_chunker = BaselineChunker()
#         # section aware chunker 
#         section_aware_chunker = SectionAwareChunker()
#         # tokenizer 
#         tokenizer = Tokenizer() # no need for (), class uses only static methods 

#         for document in tqdm(self.documents, desc= 'Ingestion Progress: split full text'): 
#             # DONE for each document, chunk with various methods implemented 
#             baseline = baseline_chunker.driver(document) 
#             section_aware = section_aware_chunker.driver(document)
#             # NOTE chunks saved to disk from the chunker.driver() call 

#             # DONE tokenize with various methods 
#             baseline_simple_ = [tokenizer.simple(chunk.text_chunk) for chunk in baseline]
#             section_aware_complex_ =[tokenizer.simple(chunk.text_chunk) for chunk in section_aware]
#             # baseline_simple_
#             # section_aware_complex_

#             # DONE update the class list objects
#             # chunks 
#             self.chunked_only_baseline.extend(baseline)
#             self.chunked_only_section_aware.extend(section_aware)
#             # tokenized chunks
#             self.baseline_simple.extend(baseline_simple_)
#             self.section_aware_simple.extend(section_aware_complex_)
#             # baseline_simple extend 
#             # section_aware_complex extend 

#             self.logger.debug(f'paper {document.paper_id} chunked and tokenized')
#             # FIXME if saving to db after split text processing, then save to db here __ OR BETTER to do after retriever insertion 

       
    

#     # FIXME not used below, made better code which updated at each step which allows easier tracking 
#     # def run_driver__old(self) -> None :
#     #     '''
#     #     for the given documents, chunk and tokenize 
#     #     save the results to the class instantiation 
  
#     #     # CALL: the documents given in init
#     #     '''

#     #     # DONE: create list of chunks first 
#     #     baseline_chunks, section_aware_chunks = [], [] # list of CHunk objects 
#     #     # baseline chunker 
#     #     baseline_chunker = BaselineChunker()
#     #     # section aware chunker 
#     #     section_aware_chunker = SectionAwareChunker()

#     #     for document in self.documents: 
#     #         baseline_chunks.extend(baseline_chunker.driver(document))
#     #         section_aware_chunks.extend(section_aware_chunker.driver(document))

#     #         # NOTE chunks saved to disk from the chunker.driver() call 

#     #     # now the various chunking methods are done and kept in instance reference
#     #     # Done: tokenize the chunks 
#     #     # simple tokenizer 
#     #     self.baseline_simple.extend( [Tokenizer.simple(chunk.text_chunk) for chunk in baseline_chunks]) # list of [list of strings = chunks ]
#     #     self.baseline_complex.extend( [Tokenizer.simple(chunk.text_chunk) for chunk in section_aware_chunks]) 
#     #     # complex tokenizr ... # TODO 

#     #     # now, the tokenized chunks are kept in the class and can be referenced by the class instance 
#     #     self.logger.debug(f' documents chunked and tokenized are')

#     #     # FIXME want to be able to do 1 documnt at a time st. it is easy to break if something goes wrong in loop 
#     #     return 







# # FIXME class below collapsed into splittext for ease of keeping track of code 
# # class ChunkFulltext(ABCDriver): 
# #     '''
# #     class to chunk the full text 
# #     gets the baseline and sectinon aware chunking methods 
# #     # TODO add other chunking methods 

# #     given set of documents, get set of chunks 
# #         chunks set will be created for each type of chunker method 

# #     save chunks to disk and also to class instance so that it is easier to reference 
# #     '''

# #     def __init__(self, documents: list[Document] ):
# #         '''
# #         # CALL have to be careful with init, need list of documents in order to create list of chunks 

# #         to add new chunking method: 
# #             add to init, and two times to run_driver 
# #         '''
# #         super().__init__()
# #         self.logger.debug('now chunking the full text ')

# #         self.documents = documents # keep in memory 
# #         # create the chunks from this 
# #         self.baseline_chunks = [] # Chunk object 
# #         self.section_aware_chunks = []


# #     def run_driver(self) -> None :
# #         '''
# #         # CALL: the documents given in init, get the chunks from the class instance reference 
# #         the list of full text documents is given to this class instance 
# #         get the associated chunks 
# #             do this for each of the chunking methods specified 
# #         '''

# #         # baseline chunker 
# #         baseline_chunker = BaselineChunker()

# #         # section aware chunker 
# #         section_aware_chunker = SectionAwareChunker()

# #         for document in self.documents: 
# #             self.baseline_chunks.extend(baseline_chunker.driver(document))
# #             self.section_aware_chunks.extend(section_aware_chunker.driver(document))

# #             # NOTE chunks saved to disk from the chunker.driver() call 

# #         # now the various chunking methods are done and kept in instance reference
# #         return 


# # FIXME no need to do seperate class, relatively simple for now- add back if needed later for more complex tokenizatoin methods 
# # class TokenizeChunks(ABCDriver): 
# #     '''
# #     given a list of chunks, convert the chunks to tokenized chunks
# #     '''

# #     def __init__(self, chunks: list[Chunk]):
# #         '''
# #         given list of chunks, tokenize the chunks 
# #         the chunks will be baseline chunked, section aware, or others as well 
# #         '''
# #         super().__init__()
# #         self.logger.debug(' now tokenize the chunks ')

# #         self.chunks =chunks 

# #         self.simple_tokenized =[]
# #         self.complex_tokenized= []

# #     def run_driver(self):
# #         '''
# #         do simple and complex tokenization # TODO; complex methods 
# #         '''
# #         simple_tokenizer = 
# #         self.simple_tokenized.extend( [ for chunk in chunks])


# #         return 

    