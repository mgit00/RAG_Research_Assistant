
'''
this calls the pipeline for document creation
'''

from src.ingestion.document_loading.collect import Collect
from src.ingestion.document_loading.downloader import Downloader
from src.ingestion.document_loading.parser import Parser

from src.utils.ingestion_basemodel import Document

import logging 

QUERIES= [
            "retrieval augmented generation",
            # "large language models",
            # "transformers",
            # "text embeddings",
            # "vector databases",
            # "LLM agents",
            # "RAG evaluation",
        ]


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

    def driver(self, queries: list [str]): 
        '''
        given queries, do the work until quality check 

        collect
        downloader
        parser
        quality
        '''


        # collect 
        
        papers_list= self.collect.get_responses(queries)
        self.collect.write_collected_papers(papers_list)

        # download and parse 
        
        
        for paper in papers_list: 
            self.logger.warning('fcurrent paper {paper.paper_id}')
            # openalex paper 
            downloaded_pdf_path = self.download.downloading(paper_id=paper.paper_id, url= paper.first_pdf_url )

            if downloaded_pdf_path: 
                self.logger.debug(f'successfully downloaded {paper.paper_id} to {downloaded_pdf_path}')
            else: 
                self.logger.debug(f'failed to download {paper.paper_id}')
                continue # to next paper in list


            # now parse the pdfs 
            parsed_return = self.parser.parsing(downloaded_pdf_path)
            if not parsed_return: 
                self.logger.debug(f'pdf cannot be parsed')
                continue # to next paper in list 
            fulltext, parsed_info_instance = parsed_return 

            #--- push all info into Document wrapper for ease 
            Document(**paper, **parsed_info_instance, 
                     full_text = fulltext, 
                     full_processed_pdf_path=)

            self.parser.save_document(paper_id = paper.paper_id, fulltext = fulltext )









