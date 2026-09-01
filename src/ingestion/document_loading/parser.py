'''
this parses and extracts text from the downloaded pdf 
''' 
from src.config import config_settings
from src.utils.ingestion_basemodel import ParsedTextInfo
from src.utils.filepaths_enum import FilePaths



from pydantic import validate_call 
from pathlib import Path 
from pypdf import PdfReader
import secrets 
import logging 

class Parser: 
    def __init__(self):
        self.logger = logging.getLogger('main_logger')

        self.path = FilePaths.PROCESSED_PDFS.value


        # max sizes 
        self.max_page_length = 100 # prevent infinite page dos  


    @validate_call
    def parsing(self, pdf_path: Path ) -> tuple[str,ParsedTextInfo] |None : 
        '''
        main call to get text when given Path of pdf 
        '''
        self.logger.debug(f'parsing {pdf_path}')
         # extract text from the bytes 
        cleaned_text, pdfreader= self.extract_text_safely(pdf_path)
        if not cleaned_text: 
            self.logger.info('no extracted text, remove it ')
            self.remove_pdf(pdf_path)
            return  
        
        self.logger.debug('cleaned text from pdf taken now')

        # make ParsedText object from app/basemodel_classes 
        parsed_text_instance= ParsedTextInfo(full_pdf_path = str(pdf_path), 
                                         metadata= pdfreader.metadata, 
                                         pages= len(pdfreader.pages), 
                                         pdf_header= pdfreader.pdf_header)
        return cleaned_text, parsed_text_instance


   
            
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
                print("Extract Text stopped, too long of a file")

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

    def remove_pdf(self, filepath)-> None : 
        '''
        either unlink or write over file with 0s and 1s 
        '''
        if config_settings.secure_ingestion: 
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



    def save_document(self, paper_id: str, fulltext: str)-> str :
        ''' this can be called seperately''' 
        paper_id = paper_id.split('/')[-1] # just the id number 
        pdf_path = self.path +'/' + f'{paper_id}.txt'
        pdf_path = Path(pdf_path)

        with open(pdf_path, "w", encoding="utf-8") as f:
            f.write(fulltext)

        self.logger.debug(f'document {paper_id} is saved to {str(pdf_path)}')

        # pdf_path = self.path +'/' + f'{paper_id}.json' # id number extracted 
        # pdf_path = Path(pdf_path)


        # with open(pdf_path, "w", encoding="utf-8") as f:
        #     json.dump(fulltext, f, ensure_ascii=False, indent=2)
        
        return str(pdf_path)