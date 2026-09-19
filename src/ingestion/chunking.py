# '''
# this is used to chunk the parsed and cleaned text 


# data/processed/W4323655724.jsonl 
# this has document headers
# '''

# from src.utils.ingestion_basemodel import Document, Chunk
# from src.utils.filepaths_enum import FilePaths

# from pathlib import Path 
# import json 
# import logging 


# class Chunking: 
#     def __init__(self):
#         self.logger = logging.getLogger('main_logger')


#     def driver(self) -> None: 
#         '''
#         this takes all jsonl files (processed pdf text) in .../processed/ and chunks it 
#         chunks saved to .../chunks/
#         '''

#         # note: directory already made in create_filepaths from driver 
#         for processed_text_file in list(Path(FilePaths.PROCESSED_PDFS.value).glob('*.jsonl')): 
#             self.logger.debug(f'chunking for {str(processed_text_file)}')

#             with open(processed_text_file, 'r' ) as file: 
#                 # laod file as dictionary 
#                 data_dict = json.load(file) 
#                 # convert to document object for ease 
#                 document = Document(**data_dict)
#                 # create chunks from the document now 
#                 chunks = self.create_chunks(document) # chunks contains Chunk instances 

#                 for chunk in chunks: 
#                     # save the chunks 
#                     filepath = f'{FilePaths.CHUNKS.value}/{chunk.chunk_id}.jsonl'
#                     with open(Path(filepath), 'w', encoding = 'utf-8') as file: 
#                          file.write(json.dumps(chunk.model_dump(), indent = 4))

#                     self.logger.debug(f'chunk {chunk.chunk_id} saved')
                    



    


#     def create_chunks(self,document: Document ) -> list[Chunk]: 
#         '''
#         for each of the documents, the chunks are created 
#         then, the information is wrapped in the Chunk basemodel instance
#         '''

#         text = document.full_text
#         chunk_list = self.chunk_text(text)

#         chunks =[]
#         for i, chunk in enumerate(chunk_list): 

#             chunk_instance = Chunk(chunk_id = f'{document.paper_id.split("/")[-1]}_{i}', 
#                                    paper_id=document.paper_id, 
#                                    title = document.title,
#                                    year = document.year, 
#                                    chunk_index= i, 
#                                    text =chunk )

            
#             chunks.append(chunk_instance)


#         return chunks

#     def chunk_text(self, text: str, chunk_size: int = 1500, overlap: int = 200) -> list[str]: 
#             '''
#             chunk_size measured in words, not tokens 
#                 same for overlap 
#             current chunk size and overlap are baseline 
#             '''
#             words = text.split() # split text 
    
#             chunks= []
#             start = 0 
#             while start < len(words): # use this rather than range, which ignores overlap 
#                 end = start + chunk_size 
#                 chunk = ' ' .join(words[start: end]) # recreate text 
#                 chunks.append(chunk)
#                 start = start + chunk_size - overlap 
    
#             return chunks 


    