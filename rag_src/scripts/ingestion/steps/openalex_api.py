'''
this file connects to openalex api 
responds with search results for query 
'''
from scripts.config.rag_settings import rag_settings
from scripts.config.config_settings import config_settings
import requests 


# [x]: used for data_ingestion from collect 
class OpenAlexAPI: 
    @staticmethod
    def search_papers(query: str ):
        '''
        search = query 
        applied to openalex api 

        response.json() has 3 keys: ['meta', 'results', 'group_by']
            - results contains paper info 
        '''
       
        per_page = rag_settings.response_count 

        params = {
            "api_key": config_settings.openalex_api_key, # API_KEY = os.getenv("OPENALEX_API_KEY")
            "search": query, # "search.semantic": query
            "per_page": per_page,
            "filter": "open_access.is_oa:true,has_content.pdf:true", # filter to content so that there is existing pdf guanteed 
            # "sort": "cited_by_count:desc", # removing manual sort constraint so the API relies on text relevance scoring
                # or can explicitly switch to relevance sorting instead 
        }

        response = requests.get(config_settings.openalex_api_url, params=params, timeout=10) # timeout= 30 
        response.raise_for_status()

        return response.json()



