'''
this file collects the api responses from the set of queries
calls on openalex search 
    gets pure responses from openalex 
    saved to papers.jsonl


---
get_responses 
write collected papers 
'''
from scripts.config.rag_settings import rag_settings
from scripts.ingestion.steps.openalex_api import OpenAlexAPI
from scripts.utils.schemas import OpenAlexPaper 
from scripts.utils.constants import FilePaths
from scripts.data_management.paper_db import paper_table_instance

import logging
import json 
from pydantic import validate_call 


# [x] : called in data_ingestion_driver
class Collect: 
    def __init__(self ): 
        self.papers_filepath = FilePaths.metadata_papers.value
        self.logger = logging.getLogger('main_logger')
    
    @validate_call
    # def collect_papers(self, queries) -> list[OpenAlexPaper]: # saves to self.papers_filepath
    def driver(self, queries:list[str] ) -> list[OpenAlexPaper]: # saves to self.papers_filepath 
        ''' 
        takes in list of queries 
        returns OpenAlex responses 

        will save response to papers.jsonl 
        
        applies the query to the openalex api
        can handle multiple queries if wanted
            this gives more flexibility for the type of calls 
        '''
        all_papers = []

        for query in queries:
            search_results = OpenAlexAPI.search_papers(query)

            self.logger.debug(f'api querying {rag_settings.response_count}: '+ query)

            for paper in search_results['results']: 
                paper_info = {
                    "paper_id": paper.get('id') ,
                    "title": paper.get("display_name"),
                    "doi": paper.get("doi") ,
                    "year": paper.get("publication_year"),
                    "citation_count": paper.get("cited_by_count", 0),
                    "openalex_url": paper.get('id') ,
                    "first_pdf_url": self.get_url(paper.get("locations", [])), # get the first pdf url- will be used for downloading pdf 
                    "source": 'openalex',
                    # "locations": paper.get("locations", []),
                }

                # remove None keys to enable to fall back to defaults 
                paper_info = {key: val for key, val in paper_info.items() if val!= None  }
                

                # keep in try except block if something goes wrong with validation 
                try: 
                    all_papers.append(OpenAlexPaper(**paper_info)) 
                except: 
                    print('not able to append to all papers')
                    continue 

        self.write_collected_papers(all_papers) # save metadata/papers.jsonl to disk 
        self.add_collected_papers_db(all_papers) # save the paper queries to the disk 
        
        return all_papers

     
    @validate_call
    def get_url(self, locations) -> str|None  : 
        ''' called in get_responses'''
        for location in locations: 
            if location['pdf_url']: 
                return location['pdf_url']

        self.logger.error('no url found')
        return None 
    
    def write_collected_papers(self, all_papers: list[OpenAlexPaper]) -> None : 
        '''
        writes the retrieved data from the api into metadata.jsonl
        each set of queries overwrites this
        as a result, the papers.jsonl file is more of a working storage of papers 
        full history of papers to be found in live and dead letter queue 
        '''
        with open(self.papers_filepath, 'a', encoding = 'utf-8') as file: # write wipes exisitng info, otherwise use append 'a'
            for paper in all_papers: 
                file.write(json.dumps(paper.__dict__, indent = 4) + '\n\n\n')

        return 


    def add_collected_papers_db(self, all_papers: list[OpenAlexPaper]) -> None : 
        '''
        this function adds the collected papers to the paper_table db with the status: queried
        later on, this will be called to process the papers 
        '''
        paper_table_instance.batch_insert_queried_papers(all_papers)
        return 



    '''
    collect the original papers.jsonl which are associated with the eval query
    this acts as baseline
    '''
    def other_driver(self ) -> list[OpenAlexPaper]: # saves to self.papers_filepath 
        ''' 
        this takes the baseline papers for the eval
        '''
        all_papers = []

        filename = 'data/metadata/papers.jsonl'
        with open(filename, "r", encoding="utf-8") as file:
            all_papers = [
                OpenAlexPaper.model_validate_json(block)
                for block in file.read().strip().split("\n\n\n")
                if block.strip()
                ]


        self.write_collected_papers(all_papers) # save metadata/papers.jsonl to disk 
        self.add_collected_papers_db(all_papers) # save the paper queries to the disk 
        
        return all_papers

        


# python -m scripts.ingestion.collect

# from scripts.utils.logger import make_logger
# make_logger()
# c = Collect().driver([
#     "retrieval augmented generation"
# ])

# print(paper_table_instance.read_db())

