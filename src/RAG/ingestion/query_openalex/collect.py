'''
this file collects the papers from the set of queries
calls on openalex search 
    gets pure responses from openalex 
    saved to papers.jsonl
'''

from RAG.ingestion.query_openalex.openalex import OpenAlexAPI
from RAG.utils.ingestion_basemodel import OpenAlexPaper 
from RAG.utils.filepaths_enum import FilePaths


from pathlib import Path 
import time 
import json 
from pydantic import validate_call 


class Collect: 
    def __init__(self ): 
        self.papers_filepath = FilePaths.METADATA.value+ '/papers.jsonl'
    
    @validate_call
    def collect_papers(self, queries) -> list[OpenAlexPaper]: # saves to self.papers_filepath 
        ''' applies the query to the openalex api'''
        all_papers = []

        for query in queries:
            search_results = OpenAlexAPI.search_papers(query)

            for paper in search_results['results']: 
                paper_info = {
                    "paper_id": paper.get('id') ,
                    "title": paper.get("display_name"),
                    "doi": paper.get("doi"),
                    "year": paper.get("publication_year"),
                    "citation_count": paper.get("cited_by_count", 0),
                    "openalex_url": paper.get('id') ,
                    "first_pdf_url": self.get_url(paper.get("locations", [])), # get the first pdf url- will be used for downloading pdf 
                    "locations": paper.get("locations", []),
                }
                

                all_papers.append(OpenAlexPaper(**paper_info)) 


        return all_papers

    
    @validate_call
    def get_url(self, locations) -> str : 
        for location in locations: 
            if location['pdf_url']: 
                return location['pdf_url']

        raise Exception('no pdf url found')
    
    def write_collected_papers(self, all_papers: list[OpenAlexPaper]) -> None : 
        ''' writes the retrieved data from the api into metadata.jsonl'''
        with open(self.papers_filepath, 'w', encoding = 'utf-8') as file: # write wipes exisitng info, otherwise use append 'a'
            for paper in all_papers: 
                file.write(json.dumps(paper.__dict__, indent = 4) + '\n\n\n')


        return 

    