
from src.ingestion.collect import Collect
from src.ingestion.processing_paper.process import Process 

from src.ingestion.chunking_methods.baseline_chunker import BaselineChunker 
from src.ingestion.chunking_methods.section_aware_chunker import SectionAwareChunker 

from src.api_connections.payload import ChunkingMethods
from src.settings import settings_manager

from tqdm import tqdm
import logging 

class Ingestion: 
    '''
    this class sees through: 
        pulling papers from openalex api 
        downloading them 
        processing and doing a quality check on them 
        chunking them 
            either with baseline or section-aware chunker 
    '''
    def __init__(self):
        self.logger = logging.getLogger('main_logger')
        self.collect = Collect()
        self.process = Process()
        self.baseline_chunker= BaselineChunker()
        self.section_aware_chunker= SectionAwareChunker()



    def driver(self, queries: list[str]): 
        # get all the OpenAlexPapers 
        paper_responses = self.collect.driver(queries)
        for paper in tqdm(paper_responses, desc= 'Ingestion Progress'): 
            # download and process the paper 
            document= self.process.driver(paper)
            if not document : 
                self.logger.warning(f'{paper.paper_id} cannot be downloaded and processsed ')
                return 
            self.logger.info(f'{paper.paper_id} is successfully downloaded and processsed to {document.directory_processed_pdf}')


            # chunk the text 
            self.logger.debug('chunking text')
                # choose mode 
            if settings_manager.settings.chunking_method == ChunkingMethods.ALL: 
                # baseline 
                self.baseline_chunker.driver(document)
                # section aware 
                self.section_aware_chunker.driver(document)


                pass 
            elif settings_manager.settings.chunking_method== ChunkingMethods.BASELINE: 
                self.baseline_chunker.driver(document)
                pass 

            elif settings_manager.settings.chunking_method == ChunkingMethods.SECTION_AWARE: 
                self.section_aware_chunker.driver(document)
                pass 

            self.logger.debug('chunking done for document')




