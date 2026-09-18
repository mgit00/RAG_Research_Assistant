
from src.ingestion.collect import Collect
from src.ingestion.processing_paper.process import Process 

from tqdm import tqdm
import logging 

class Ingestion: 
    def __init__(self):
        self.logger = logging.getLogger('main_logger')
        self.collect = Collect()
        self.process = Process()


    def driver(self, queries: list[str], response_count: int = 2 ): 
        # get all the OpenAlexPapers 
        paper_responses = self.collect.driver(queries, response_count)
        for paper in tqdm(paper_responses, desc= 'Ingestion Progress'): 
            # download and process the paper 
            document= self.process.driver(paper)
            if not document : 
                self.logger.warning(f'{paper.paper_id} cannot be downloaded and processsed ')
                return 

            self.logger.info(f'{paper.paper_id} is successfully downloaded and processsed to {document.directory_processed_pdf}')


