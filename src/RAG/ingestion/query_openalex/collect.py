'''
this file collects the papers from the search query 
calls on openalex search 
    gets pure responses from openalex 
'''
from RAG.app.config import config_settings 
from RAG.ingestion.query_openalex.openalex import OpenAlexAPI

from pathlib import Path 
import time 
import json 


class Collect: 
    def __init__(self): 
        # make directory if needed for metadata 
        filepath = Path(config_settings.filepaths.METADATA.value)
        Path(filepath).mkdir(parents= True, exist_ok=True)

        self.QUERIES = [
            "retrieval augmented generation",
            # "large language models",
            # "transformers",
            # "text embeddings",
            # "vector databases",
            # "LLM agents",
            # "RAG evaluation",
        ]

        self.papers_filepath = config_settings.filepaths.METADATA.value + '/papers.jsonl'
    

    def collect_papers(self) -> None: # saves to self.papers_filepath 
        print('here')

        all_papers = {} # key = id, value is paper_info 

        for query in self.QUERIES:
            search_results = OpenAlexAPI.search_papers(query)

            for paper in search_results['results']: 
                paper_id= paper['id'] # = paper.get('id') 
                paper_info = {
                    "paper_id": paper_id,
                    "title": paper.get("display_name"),
                    "doi": paper.get("doi"),
                    "year": paper.get("publication_year"),
                    "citation_count": paper.get("cited_by_count", 0),
                    "openalex_url": paper_id,
                    "locations": paper.get("locations", []),
                }

                all_papers[paper.get('id')] =  paper_info

        with open(self.papers_filepath, 'w', encoding = 'utf-8') as file: # write wipes exisitng info, otherwise use append 'a'
            for paper in all_papers.values(): 
                file.write(json.dumps(paper, indent = 4) + '\n\n\n')


        print('all papers retrieved for queries and saved to' , self.papers_filepath)

        return 
    