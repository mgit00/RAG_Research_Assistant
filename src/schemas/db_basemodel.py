
'''
this file contains schemas for the db information 
'''


from pydantic import BaseModel
from typing import Literal 


class SeenPapersInfo(BaseModel): 
    '''
    table format is: 
    CREATE TABLE IF NOT EXISTS papers (
        db_id INTEGER PRIMARY KEY AUTOINCREMENT, 
        paper_id TEXT UNIQUE, 
        status TEXT, 
        url TEXT, 
        doi TEXT, 
        year INTEGER, 
        citation_count INTEGER
        )
    '''

    # db_id done automatically 

    paper_id: str 
    status : Literal['successful', 'failed'] 
    url: str 
    doi: str 
    year: int 
    citation_count: int 
    