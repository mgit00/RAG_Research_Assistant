''' helper functions'''



from src.utils.filepaths_enum import FilePaths
from src.utils.ingestion_basemodel import Document

from pathlib import Path 
import logging 
import json 

logger = logging.getLogger('main_logger')

def save_processed_text(paper_id:str, text:str) -> Path : 
    '''can be called in get_documents for ease of reading parsed text '''
    path = FilePaths.PROCESSED_PDFS.value +'/'+ paper_id.split(sep= '/')[-1] + '.txt'
    path = Path (path)

    with open(path, 'w', encoding = 'utf-8') as file: 
        file.write(text)

    logger.debug(f'processed {paper_id} saved to {str(path)}')
    

    return path 

# def save_processed_document( document: Document) -> None : 
#     ''' writes the retrieved data from the api into processed/[paper id].jsonl'''
#     path = FilePaths.PROCESSED_PDFS.value +'/'+ document.paper_id.split(sep= '/')[-1] + '.jsonl'
#     path = Path(path)

#     document.directory_processed_pdf=str(path)

#     with open(path, 'w', encoding = 'utf-8') as file: # write wipes exisitng info, otherwise use append 'a'
#         file.write(json.dumps(document.__dict__, indent = 4) )

#     return 

def write_json_dict(info: dict, path: Path )-> None : 
    with open(path, 'w', encoding = 'utf-8') as file: # write wipes exisitng info, otherwise use append 'a'
        file.write(json.dumps(info, indent = 4) )
    return 

def load_document(path: str) -> Document: 
    with open(path, 'r' ) as file: 
        # laod file as dictionary 
        data_dict = json.load(file) 
        # convert to document object for ease 
        document = Document(**data_dict)

    return document 


    