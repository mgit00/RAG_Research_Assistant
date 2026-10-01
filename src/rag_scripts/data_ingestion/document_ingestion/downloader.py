'''
this downloads the pdfs from the path given 
    pdf paths are taken from collect.py which calls on openalex.py 
'''
# from RAG.app.config import config_settings
from src.constants.filepaths import FilePaths

from pathlib import Path
import requests
from pydantic import validate_call 
import logging

# DONE: used in document_ingestion_driver 

class Downloader:
    '''
    downloads the pdf when the path is given 
    this will be done with safety measures 

    the process is (in combination with parser.py): 
        initate 
            makes pathway for the pdf files 
        download pdf 
        extract text from pdf 


    sequence is: 
    network gaurds (before writing to disk) 
        checks if it is a pdf 
        checks size 

    quarantine -- write_bytes  
    
    content gaurds (after writing to disk)
        checks page count 
        unlink is done if needed  
    '''

    def __init__(self):
        self.logger = logging.getLogger('main_logger' )
        self.path = FilePaths.RAW_PDFS.value
      
        # max sizes 
        self.max_file_size = 15 * 1024 * 1024 # 15 mb limit 
        


    def driver(self,  paper_id: str, url: str) -> None|Path  : 
        '''
        main call to write bytes to directory
        '''
        self.logger.debug(f'downloading {paper_id} from {url}')

        paper_id = paper_id.split('/')[-1] # just the id number 
        pdf_path = self.path +'/' + f'{paper_id}.pdf' # id number extracted 
        pdf_path = Path(pdf_path)

        # check if it exists in directory already 
        if pdf_path.exists(): 
            self.logger.info(f'no need to download {paper_id}, already done')
            return pdf_path
    

        # download pdf first 
        pdf_bytes= self.download_pdf(url) # bytes or none 
        if not pdf_bytes: 
            self.logger.info(f'unable to download {paper_id} raw pdf')
            return   # none 

        # write pdf_bytes to file 
        pdf_path.write_bytes(pdf_bytes)

        self.logger.info(f'successfully downloaded to {str(pdf_path) }')
        return pdf_path

    

    
    
    @validate_call
    def download_pdf(self, url: str) -> bytes | None : 
        '''
        called from downloading
        gets bytes from the network connection 
        '''
        try: 

            # can also do : "User-Agent": "ResearchRAG/0.1"
                # usually, when Python visits a website, its default identity is "python-requests/2.x"
                # any websites (like arXiv or academic journals) instantly block or rate-limit the default Python identifier to stop aggressive scraping bots
                # this gives introduction 
            with requests.get(url, stream=True, timeout=(3.0, 10.0), headers={"User-Agent": "ResearchRAG/0.1"}) as response:
                if response.status_code != 200: # fail to fetch pdf 
                    self.logger.debug(f"failed to fetch, status: {response.status_code}")
                    return 
                # instead of the above block, can also do: response.raise_for_status()

                # this is the Content-Type guard
                content_type = response.headers.get("Content-Type", "").lower() # check if pdf in content type 
                if "pdf" not in content_type:
                    self.logger.debug(f"malicious or invalid content type: {content_type}")
                    return 

                
                # this is Content-Length guard- can only be used if if the header is present
                content_length = response.headers.get("Content-Length")
                if content_length: 
                    if int(content_length) > self.max_file_size:
                        self.logger.debug("file exceeds maximum allowed size")
                        return 
                    

                # read content safely in chunks to monitor actual size, done in sections 
                body = bytearray()
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:  
                        body.extend(chunk)
                        if len(body) > self.max_file_size:
                            self.logger.debug("file body exceeded size limits during stream")
                            return 



                # print('content_type', content_type)
                # print('content_length', content_length)
                
                
                return bytes(body)
            
        except: 
            self.logger.info('cannot download pdf, network error ')

    
    
