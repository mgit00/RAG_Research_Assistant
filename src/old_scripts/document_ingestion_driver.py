# '''
# driver for document ingestion
# '''

# from src.schemas.ingestion_basemodel import OpenAlexPaper, Document
# from pydantic import validate_call
# import logging

# from src.rag_scripts.data_ingestion.document_ingestion.downloader import Downloader
# from src.rag_scripts.data_ingestion.document_ingestion.parser import Parser 
# from src.rag_scripts.data_ingestion.document_ingestion.quality import Quality

# from src.constants.filepaths import FilePaths
# from pathlib import Path
# import json 

# # [x]: called in data ingestion driver 
# # CALL: driver with OpenAlexPaper, returns Document instance 

# # FIXME code moved, should be deleted later 
# class DocumentIngestionDriver: 
#     '''
#     given OpenAlexPaper instance, it follows pipleine until processed full text is extracted 
#         downloading 
#         parsing 
#         quality improvement and check 
    
#     downloads paper if possible 
#     parses paper if possible 
#     does quality check if possible 
#     '''
#     def __init__(self):
#         self.logger = logging.getLogger('main_logger')
#         self.downloader = Downloader()
#         self.parser = Parser()
#         self.quality = Quality()
#         pass 

#     @validate_call
#     def driver(self, paper: OpenAlexPaper) -> Document|None: 
#         '''
#         downloading, parsing, quailty check all have breakpoints 
#             - may need to break because unable to download from network 
#             - may need to break because paper text is dangerous/invalid 
#             - may need to break because paper text is bad quality 
#         '''

#         # download and save to disk 
#         raw_pdf_path = self.downloader.driver(paper.paper_id, paper.first_pdf_url)
#         if not raw_pdf_path: 
#             self.logger.debug(f'download failed for {paper.paper_id}')
#             return 

#         # parse 
#         parsedtext = self.parser.driver(raw_pdf_path)
#         if not parsedtext: 
#             self.logger.debug(f'text extraction failed for {paper.paper_id}')
#             return

#         # now, raw pdf path and ParsedText exist
#         # see if the text is worth keeping 

#         # quality check 
#         cleaned_text = self.quality.clean_text(parsedtext.text)
#         if not self.quality.good_quality(cleaned_text): 
#             # bad quality text, discard 
#             self.logger.debug(f'bad quality parsed text for {paper.paper_id}')
#             return 

#         # text is worth keeping 
     
#         # make Document 

#         document = Document(**paper.model_dump(),
#                             **parsedtext.model_dump(), 
#                             directory_raw_pdf=str(raw_pdf_path), 
#                             directory_processed_pdf= FilePaths.PROCESSED_PDFS.value +'/'+ paper.paper_id.split(sep= '/')[-1] + '.jsonl')

#         self.save_processed_document(document)

#         return document  

#     def save_processed_document(self, document: Document) -> None : 
#         ''' writes the retrieved data from the api into processed/[paper id].jsonl'''
#         path = Path(document.directory_processed_pdf)

#         # can also use write json dict from helper.py 
#         with open(path, 'w', encoding = 'utf-8') as file: # write wipes exisitng info, otherwise use append 'a'
#             # file.write(json.dumps(document.__dict__, indent = 4) )
#             file.write(json.dumps(document.model_dump(), indent = 4) ) # ensures preserved order 


#         # # make the easily readable text files as well 
#         # save_processed_text(text= document.text, 
#         #                     path_str= FilePaths.PROCESSED_PDFS_READABLE.value +'/'+ document.paper_id.split(sep= '/')[-1] + '.txt' )
#         # self.logger.debug(f'processed {document.paper_id} saved to {str(path)}')
#         return 