
'''
baseline chunker to apply to text
'''
from src.config.app_settings import app_settings

from src.schemas.ingestion_basemodel import Document, Chunk
from src.utils.helper import write_json_dict, save_processed_text
from src.constants.filepaths import FilePaths 

from pydantic import validate_call
from pathlib import Path 
import logging 

from src.config.app_settings import app_settings 

# DONE: used in data_ingestion_driver.py 

class BaselineChunker: 
    '''
    given document, chunk based on text length and overlap 
    ignore sections

    saves chunks in process 
    '''
    def __init__(self) -> None:
        self.logger = logging.getLogger('main_logger') 

    @validate_call
    def driver(self, document: Document) -> list[Chunk]: 
        ''' 
        main driver for creating baseline chunks 
        this ignores sections 
        '''
        chunks= self.create_chunks(document.text) 

        chunk_list = []
        # create Chunk instance with metadata from Document 
        for i, chunk in enumerate(chunks): 
            chunk_instance = Chunk(
                chunk_id = f'{document.paper_id.split("/")[-1]}_{i}' , 
                chunk_index = i, 
                text_chunk= chunk, 

                # no section metadata 

                # paper metadata 
                paper_id=document.paper_id, 
                title = document.title, 
                doi = document.doi , 
                year = document.year, 
                citation_count= document.citation_count, 
                source = document.source
            )

            chunk_list.append(chunk_instance)

        self.save_chunks(chunk_list)
        self.logger.info(f'{len(chunks)} chunks made and saved for {document.paper_id}')

        return chunk_list 


    def save_chunks(self, chunks: list[Chunk], path: str= FilePaths.CHUNKS, 
                    readable_path: str = FilePaths.CHUNKS_READABLE) -> None: 
        ''' saves list of chunks to directory'''
        for chunk in chunks: 
            write_json_dict(info = chunk.model_dump(), 
                            path = Path(f'{path}/{chunk.chunk_id}.jsonl') )

            # # save the readable files as well 
            # save_processed_text(text = chunk.text_chunk, 
            #                     path_str= f'{readable_path}/{chunk.chunk_id}.txt')

        return 




    def create_chunks(self, text:str) -> list[str]: 
        
        '''
        creates chunk from text 

        chunk_size measured in words, not tokens 
            same for overlap 
        ''' 
        chunk_size = app_settings.user_settings.chunk_size 
        overlap = app_settings.user_settings.chunk_overlap


        words = text.split() # split text on whitespace, removes empty strings 
            
        chunks= []
        start = 0 
        while start < len(words): # use this rather than range, which ignores overlap 
            end = start + chunk_size 
            chunk = ' ' .join(words[start: end]) # recreate text 
            chunks.append(chunk)
            start = start + chunk_size - overlap 

        return chunks 



