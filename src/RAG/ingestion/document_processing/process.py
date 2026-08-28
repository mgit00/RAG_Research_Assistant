'''
this calls the full process of downloading and parsing a pdf 
    this requires pdf id and pdf url 
'''
from RAG.ingestion.document_processing.downloader import Downloader
from RAG.ingestion.document_processing.parser import Parser
# from RAG.ingestion.quality import ... 
from RAG.app.basemodel_classes import Document

class Process: 
    '''
    ties together the downloader and parser 
    '''
    def __init__(self):
        # creates the folderpaths when instance is called 
        self.downloader_instance= Downloader()
        self.parser_instance =Parser()

    def processing(self, paper_id: str, pdf_url: str) : 
        pdf_directory_path= self.downloader_instance.downloading(paper_id, pdf_url )
            # pdf_directory_path = Path object 
        fulltext ,parsed_text_instance=  self.parser_instance.parsing(pdf_path=pdf_directory_path)
            # string, ParsedText BaseModel instance 

        # check validity of fulltext with quality.py 

        ### Document()
        document =Document(
            paper_id = paper_id, 
            title = 
        )