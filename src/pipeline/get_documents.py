
'''
this calls the pipeline for document creation
'''

from src.ingestion.document_loading.collect import Collect
from src.ingestion.document_loading.downloader import Downloader
from src.ingestion.document_loading.parser import Parser
from src.ingestion.document_loading.quality import Quality 
from src.utils.helper import save_processed_text , save_processed_document


from src.utils.ingestion_basemodel import Document

import logging 
from tqdm import tqdm 




class GetDocuments: 
    '''
    gets the api responses from openalex and creates the parsed documents

    collect.py -json of api responses
    downloader.py - download pdfs from url 
    parser.py - parses the downloaded pdf
    quality.py - does quality checks on parsed pdf 
    '''

    def __init__(self):
        self.logger = logging.getLogger('main_logger') 
        self.collect = Collect()
        self.download= Downloader()
        self.parser = Parser()
        self.quality = Quality()

    def driver(self, queries: list [str]): 
        '''
        given queries, do the following: 
            collect from openalex api 
            downloader to local directory 
            parser raw pdf 
            quality check for parsed text 
            create document object and saves it
        '''

        '''collect the papers for the queries'''
        # collect 
        papers_list= self.collect.get_responses(queries)
        self.collect.write_collected_papers(papers_list)


        # download and parse 
        for paper in tqdm(papers_list): 
            ''' for each paper, get the document'''
            self.logger.warning(f'current paper {paper.paper_id}')

            '''download paper from network'''
            # openalex paper 
            downloaded_pdf_path = self.download.downloading(paper_id=paper.paper_id, url= paper.first_pdf_url )

            if downloaded_pdf_path: 
                self.logger.debug(f'successfully downloaded {paper.paper_id} to {downloaded_pdf_path}')
            else: 
                self.logger.debug(f'failed to download {paper.paper_id}')
                continue # to next paper in list

            ''' parse pdf '''
            # now parse the pdf
            parsed_text = self.parser.parsing(downloaded_pdf_path)
            if not parsed_text: 
                self.logger.debug('pdf cannot be parsed')
                continue # to next paper in list 
            else: 
                self.logger.debug('pdf can be parsed now')

            ''' quality check of parsing '''
            # improve/ check quality of the parsed text 
            cleaned_text = self.quality.clean_text(parsed_text.parsed_text)
            worth_saving= self.quality.good_quality(cleaned_text) # True= yes, False= no 

            if not worth_saving: 
                # KEEP RAW PDF IN DIRECTORY FOR NOW, MAY CHANGE PROCESSING OR JUST DELETE WITH PARSING.REMOVE_PDF .... 
                self.logger.debug(f'bad quality text is parsed, not worth keeping in DB')
                continue # to next paper 
            else: 
                self.logger.debug('good quality text, keep for vector DB')


            ''' create document- contains text as well as metadata'''
            # # save the paper to .../processed/ 
            # directory_processed_pdf= save_processed_text(paper_id = paper.paper_id, text = cleaned_text)

            #--- push all info into Document wrapper for ease of code 
            document = Document(**paper.model_dump(), # faster than paper.dict() for pydantic 
                                directory_raw_pdf=str(downloaded_pdf_path), 
                                metadata=parsed_text.metadata, 
                                pages= parsed_text.pages, 
                                pdf_header =parsed_text.pdf_header, 
                                # directory_processed_pdf=str(directory_processed_pdf), 
                                full_text=cleaned_text
                                )

            save_processed_document(document=document)

            self.logger.info(f'document successfully created for {paper.paper_id}')

            












