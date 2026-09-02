''' helper functions'''



from src.utils.filepaths_enum import FilePaths

from pathlib import Path 
import logging 

logger = logging.getLogger('main_logger')

def save_processed_text(paper_id:str, text:str) -> Path : 
    path = FilePaths.PROCESSED_PDFS.value +'/'+ paper_id.split(sep= '/')[-1] + '.txt'
    path = Path (path)

    with open(path, 'w', encoding = 'utf-8') as file: 
        file.write(text)

    logger.debug(f'processed {paper_id} saved to {str(path)}')
    

    return path 




    