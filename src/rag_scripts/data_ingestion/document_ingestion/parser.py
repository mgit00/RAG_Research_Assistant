'''
this parses and extracts text from the downloaded pdf 
''' 
from src.config.app_settings import app_settings
from src.schemas.ingestion_basemodel import ParsedText
from src.constants.filepaths import FilePaths



from pydantic import validate_call 
from pathlib import Path 
from pypdf import PdfReader
import secrets 
import logging 

# DONE: used in document_ingestion_driver 

class Parser: 
    '''
    takes in pdf path 
    returns ParsedText instance 
    ''' 
    def __init__(self):
        self.logger = logging.getLogger('main_logger')

        self.path = FilePaths.PROCESSED_PDFS.value


        # max sizes 
        self.max_page_length = 100 # prevent infinite page dos  


    @validate_call
    def driver(self, pdf_path: Path ) -> ParsedText | None: 
    # def parsing(self, pdf_path: Path ) -> tuple[str,ParsedPaper] |None : 
        '''
        main call to get text when given Path of pdf 
        saves parsed text to proper file if text can be parsed 

        returns document info in dictionary form 
        '''
        self.logger.debug(f'parsing {pdf_path}')
         # extract text from the bytes 
        extract = self.extract_text_safely(pdf_path)
        if not extract: 
            self.logger.info('no extracted text, remove it ')
            self.remove_pdf(pdf_path)
            return  
        
        parsed_text, pdfreader= extract 
        self.logger.debug('cleaned text from pdf taken now')

        res = {
            'metadata': pdfreader.metadata, 
            'pages' : len(pdfreader.pages), 
            'pdf_header' : pdfreader.pdf_header, 
            'text': parsed_text
        }


        return ParsedText(**res) 



   
            
    @validate_call     
    def extract_text_safely(self, filepath: Path) -> tuple[str, PdfReader] | None : 
        '''
        safely extracts text once saved to disk 
        will unlink/ write over with binary if needed 
        '''
        try: 
            read_file = PdfReader(filepath) # gets metadata and lays out pdf 

            # print('metadata', read_file.metadata)
            if len(read_file.pages) > self.max_page_length: 
                self.logger.debug("extract text stopped, too long of a file")
                return 

            extracted =[]
            for page in read_file.pages: 
                text= page.extract_text()
                if text: extracted.append(text) 

            full_text = '\n'.join(extracted).strip()  # pages split with newline 

            if not full_text: 
                self.logger.debug('pdf has no real text, may be empty pdf/ an image')
                return  

            return full_text, read_file
        
        except: 
            self.logger.info(f'parsing issue, or security issue, cannot extract text from {str(filepath)}')
            return 

    @validate_call 
    def remove_pdf(self, filepath)-> None : 
        '''
        either unlink or write over raw pdf file with 0s and 1s 
        '''
        if app_settings.config_settings.secure_ingestion: 
            try: 
                size = filepath.stat().st_size 

                with open(filepath, 'wb', buffering= 0 ) as f: 
                    # buffering =0 means that it will be written immediately 
                    # this is the same as f.flush() and os.fsync(f.fileno())
                    f.write(secrets.token_bytes(size))

            except: 
                self.logger.debug('cannot write over file with 0s and 1s ')
        
        filepath.unlink(missing_ok = True) # if the file is missing, thats ok too 
        self.logger.info(f'filepath is removed {filepath}')
        return 



  