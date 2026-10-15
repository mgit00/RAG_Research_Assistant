'''
pipeline sub driver to get full text from url
''' 

from src.pipeline.abc_driver import ABCDriver

from src.schemas.ingestion_basemodel import OpenAlexPaper, Document
from src.constants.filepaths import FilePaths

from src.rag_scripts.data_ingestion.document_ingestion.downloader import Downloader
from src.rag_scripts.data_ingestion.document_ingestion.parser import Parser 
from src.rag_scripts.data_ingestion.document_ingestion.quality import Quality

from pathlib import Path 
import json 

# TODO: move to seperate file - get fulltext 
class GetFulltext(ABCDriver): 
    '''
    # CALL: given paper, extracts fulltext 
    process each paper 
        download
        parse 
        quality check 
        save to disk 
    '''

    def __init__(self, paper: OpenAlexPaper) -> None:
        '''
        instantiating with paper will automatically do all processes needed 
        '''
        super().__init__()

        self.paper = paper 

        self.logger.info(f'driver processing paper {paper.paper_id}')

        self.downloader = Downloader()
        self.parser = Parser()
        self.quality = Quality()
        

    def run_driver(self) -> None| Document :
        '''
        downloading, parsing, quailty check all have breakpoints 
            - may need to break because unable to download from network 
            - may need to break because paper text is dangerous/invalid 
            - may need to break because paper text is bad quality 
        '''
        paper = self.paper

        # TODO: check if paper should be processed in the first place- has it already been inserted into letter queue???

        # download and save to disk 
        raw_pdf_path = self.downloader.driver(paper.paper_id, paper.first_pdf_url)
        if not raw_pdf_path: 
            self.logger.debug(f'download failed for {paper.paper_id}')
            return 

        # parse 
        parsedtext = self.parser.driver(raw_pdf_path)
        if not parsedtext: 
            self.logger.debug(f'text extraction failed for {paper.paper_id}')
            return

        # now, raw pdf path and ParsedText exist
        # see if the text is worth keeping 

        # quality check 
        cleaned_text = self.quality.clean_text(parsedtext.text)
        if not self.quality.good_quality(cleaned_text): 
            # bad quality text, discard 
            self.logger.debug(f'bad quality parsed text for {paper.paper_id}')
            return 

        
        # text is worth keeping, can return a non null value 
        
        # make Document 
        document = Document(**paper.model_dump(),
                            **parsedtext.model_dump(), 
                            directory_raw_pdf=str(raw_pdf_path), 
                            directory_processed_pdf= FilePaths.PROCESSED_PDFS.value +'/'+ paper.paper_id.split(sep= '/')[-1] + '.jsonl')
        
        return document 
         

    def save_document(self, document: Document) -> None: 
        path = Path(document.directory_processed_pdf)
    
        # can also use write json dict from helper.py 
        with open(path, 'w', encoding = 'utf-8') as file: # write wipes exisitng info, otherwise use append 'a'
            # file.write(json.dumps(document.__dict__, indent = 4) )
            file.write(json.dumps(document.model_dump(), indent = 4) ) # ensures preserved order 
        return 

