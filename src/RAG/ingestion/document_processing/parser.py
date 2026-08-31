'''
this parses and extracts text from the downloaded pdf 
''' 
from RAG.app.config import config_settings
from RAG.utils.ingestion_basemodel import ParsedTextInfo
from RAG.utils.filepaths_enum import FilePaths

from pydantic import validate_call 
from pathlib import Path 
from pypdf import PdfReader
import secrets 
import json 

class Parser: 
    def __init__(self):
        self.path = FilePaths.PROCESSED_PDFS.value


        # max sizes 
        self.max_page_length = 100 # prevent infinite page dos  


    @validate_call
    def parsing(self, pdf_path: Path ) -> tuple[str,ParsedTextInfo] |None : 
        '''
        main call to get text when given Path of pdf 
        '''
         # extract text from the bytes 
        cleaned_text, pdfreader= self.try_extract_text_safely(pdf_path)
        if not cleaned_text: 
            print('no extracted text ')
            self.remove_pdf(pdf_path)
            return  
        print('cleaned text from pdf taken now')

        # make ParsedText object from app/basemodel_classes 
        parsed_text_instance= ParsedTextInfo(full_pdf_path = str(pdf_path), 
                                         metadata= pdfreader.metadata, 
                                         pages= len(pdfreader.pages), 
                                         pdf_header= pdfreader.pdf_header)
        return cleaned_text, parsed_text_instance


    def try_extract_text_safely(self, filepath)-> str| None : 
        '''
        try except block to call extract_text_safely
        '''
        try: 
            return self.extract_text_safely(filepath )
        except: 
            print('parsing issue, or security issue, cannot extract text')

            
    @validate_call     
    def extract_text_safely(self, filepath: Path) -> tuple[str, PdfReader] | None : 
        '''
        safely extracts text once saved to disk 
        will unlink/ write over with binary if needed 
        '''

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
            print('pdf has no real text, may be empty pdf/ an image')
            return  

        return full_text, read_file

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
                print('cannot write over file with 0s and 1s ')
        
        filepath.unlink(missing_ok = True) # if the file is missing, thats ok too 
        return 



    def save_document(self, paper_id: str, fulltext: str)-> str : 
        paper_id = paper_id.split('/')[-1] # just the id number 
        pdf_path = self.path +'/' + f'{paper_id}.txt'
        pdf_path = Path(pdf_path)

        with open(pdf_path, "w", encoding="utf-8") as f:
            f.write(fulltext)

        # pdf_path = self.path +'/' + f'{paper_id}.json' # id number extracted 
        # pdf_path = Path(pdf_path)


        # with open(pdf_path, "w", encoding="utf-8") as f:
        #     json.dump(fulltext, f, ensure_ascii=False, indent=2)
        
        return str(pdf_path)