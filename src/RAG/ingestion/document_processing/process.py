'''
this calls the full process of downloading and parsing a pdf 
    this requires pdf id and pdf url 
'''
from RAG.ingestion.document_processing.downloader import Downloader
from RAG.ingestion.document_processing.parser import Parser
# from RAG.ingestion.quality import ... 
from RAG.utils.ingestion_basemodel import Document, OpenAlexPaper
from pydantic import validate_call 

class Process: 
    '''
    ties together the downloader and parser 
    this takes in the OpenAlexPaper instance in order to create the 
    '''
    def __init__(self):
        # creates the folderpaths when instance is called 
        self.downloader_instance= Downloader()
        self.parser_instance =Parser()

    @validate_call
    def processing(self, paper_info: OpenAlexPaper ) -> None | Document:
        path = self.downloader_instance.downloading(paper_id= paper_info.paper_id, url= paper_info.first_pdf_url)
        # saves the raw pdf 
        if not path: 
            print('no downloaded path')
            return # no bytes retrived from network, and no file downloaded/ written to disk as a result 

        
        # if there is a path, pass the path to parsing so that the downloaded pdf can be parsed 
        fulltext, parsed_text_info=  self.parser_instance.parsing(pdf_path=path)
        if not fulltext: 
            print('no full text')
            return # unsafe pdf, removed from disk as stated in config_settings 
        # save the parsed text now 
        processed_pdf_path = self.parser_instance.save_document(paper_id = paper_info.paper_id, fulltext=fulltext) 


        # now, the info for the paper availbale is: 
            # OpenAlexPaper api info, parsed full text, and parsed text metadata from ParsedTextInfo 
        # wrap this info in another class for easy accessibility 

        document_wrapped = Document(**paper_info.__dict__ , # dictionary unpacked with ** 
                 **parsed_text_info.__dict__, 
                full_text = fulltext, 
                full_processed_pdf_path=processed_pdf_path)

        return document_wrapped


    



