
import sqlite3
import logging 

from src.constants.filepaths import FilePaths 
from src.schemas.db_basemodel import SeenPapersInfo

# TODO: integrate with the code lifecycle manager 
'''
manger start up calls
    open df 
    get table 

passes to working code 
    do batch update 
    do searches 

manager close up 

keep PaperDB reference in mind to maintain the in memory self.connection 
keep track of class references 

track pdb = PaperDB()
track retrieverbm25= RetrieverBM25()

as long as the opening // working with db is not done in init, then it is easy to do this 
    keep init simple

'''
class PaperDB: 
    '''
    function for dealing with seen_papers db 
    
    # CALL: sequence 
        # open db 
        # get table 
        # insert papers, repeat as many times as wanted 
        # read databse for full list of existing entries, repeat as many times as wanted 
        # search for list of paper ids, repeat as many times as wanted 
        # close db 

    '''
    def __init__(self) -> None:
        self.connection = None # start off without connection 
        self.db_name= 'papers'

        self.logger = logging.getLogger('main_logger')
        

    def open_db(self): 
        '''
        open db connection 
        if the connection already exists, return 
        keep alive for duration of needed lifecycle 
        '''
        if self.connection: 
            return 
        # connection doesn't exist, so create it 
        self.connection = sqlite3.connect(f'{FilePaths.SEEN_PAPERS}/seen_papers.db', 
                                          check_same_thread=False) # FIXME can address later on for multi user interactions 
        return 

    def close_db(self): 
        '''
        close connection
        '''
        self.connection = None 

    # DONE: grab table 
    def get_table(self): 
        '''
        make table named: papers 
        only have to do once at after open_db function 
        '''
        if not self.connection: 
            raise Exception('code called connection when it wasnt defined ')

        
        table = """
            CREATE TABLE IF NOT EXISTS papers (
            db_id INTEGER PRIMARY KEY AUTOINCREMENT, 
            status TEXT, 
            paper_id TEXT UNIQUE, 
            title TEXT, 
            doi TEXT, 
            year INTEGER, 
            citation_count INTEGER, 
            openalex_url TEXT, 
            first_pdf_url TEXT, 
            source TEXT
            )
            """

        cursor = self.connection.cursor()
        cursor.execute(table)

        cursor.close()
        self.connection.commit() # save changes 

        return 
        

    # TODO: insert paper 
    def batch_insert_papers(self, papers: list[SeenPapersInfo]): 
        '''
        does batch update for seen papers 
        '''
        if not self.connection: 
            raise Exception('code called connection when it wasnt defined ')


        # NOTE: get papers info 
            # if using tuples, example format below: 
            # sample= [('temp_id', 'accepted', 'temp_url', 'temp_doi', 1, 2) ]
            # for each object, extract keys, join values with commas 
            # insert_command = f"""
            #     INSERT INTO {self.db_name} (paper_id, status, url, doi, year, citation_count)
            #     VALUES (?,?,?,?,?,?)
            #     """
            # or use dict with placeholders 

        cursor = self.connection.cursor()
        try: 
            # NOTE: use INSERT OR IGNORE rather than just INSERT. this makes sure that unseen papers in the list get added 
            # otherwise the entite batch isn't updated 
            # this means that the try except block isn't needed, whereas it is needed in just INSERT
            insert_command = f"""
            INSERT OR IGNORE INTO {self.db_name} (status, paper_id, title, doi, year, citation_count, openalex_url, first_pdf_url, source)
            VALUES (:status, :paper_id, :title, :doi, :year, :citation_count, :openalex_url, :first_pdf_url, :source)
            """
            cursor.executemany(insert_command, [paper.model_dump() for paper in papers])
        except: 
            print('paper_id already in db, not unique error ')

        
        cursor.close()
        self.connection.commit() 

        self.logger.debug(f'set of papers inserted into db {[paper.paper_id for paper in papers]}')
        return 
        
        
    # DONE: read db 
    def read_db(self) -> None:
        '''
        read db and print all existing values to terminal
        ''' 
        if not self.connection: 
            raise Exception('code called connection when it wasnt defined ')

        cursor = self.connection.cursor()

        selecting = f"""SELECT paper_id, title FROM {self.db_name}"""
        cursor.execute(selecting)
        selected = cursor.fetchall()

        for paper in selected: 
            print(paper)

        cursor.close()
        return 


    # DONE: search for single paper 
    def search(self, given_paper_id: str) -> None| tuple: 
        ''' 
        single paper id search, returns tuple of row if paper id is found or None if paper id isnt in db 
        '''
        if not self.connection: 
            raise Exception('code called connection when it wasnt defined ')

        cursor = self.connection.cursor()

       
        selecting_paper_id = f"""SELECT * FROM {self.db_name} WHERE paper_id = ?"""
            # can also do HERE paper_id = :paper_id for matching with dict format cursor.execute(..., {"paper_id": target_id})
        cursor.execute(selecting_paper_id, (given_paper_id, )) # convert to tuple 
        selected = cursor.fetchone() # fetch one to save processing time

        cursor.close()
        return selected # example form (2, 'example_paper_id_1', 'successful', 'url 1', '12345', 2000, 12)


    '''
    # TODO optional make batch search function so i can change single seearch to multi search if wanted  
    batch search which papers are not in dict 
        given list of paper_ids, return which are not see in db, return value as set st lookup time = O(1)  
    batch search saves on processing time st cursor isnt called n times and search is not carried out n times 
    '''
# FIXME change to actual working db 


# # print(Path(__file__).resolve().parent)



# import sqlite3
# # # # trial for now 

# connection = sqlite3.connect('data/metadata/seen_papers.db')
# print(connection)
# cursor = connection.cursor()
# print(cursor)

# # grab table 
# # """
# form_table = """
# CREATE TABLE IF NOT EXISTS papers (
# db_id INTEGER PRIMARY KEY AUTOINCREMENT, 
# paper_id TEXT UNIQUE, 
# status TEXT, 
# url TEXT, 
# doi TEXT, 
# year INTEGER, 
# citation_count INTEGER
# )
# """

# cursor.execute(form_table)
# connection.commit() # save changes 

# # example 
# sample= [
#     ('temp_id', 'accepted', 'temp_url', 'temp_doi', 1, 2)
# ]


# try: 
#     insert_command = """
#     INSERT INTO papers (paper_id, status, url, doi, year, citation_count)
#     VALUES (?,?,?,?,?,?)
#     """
#     cursor.executemany(insert_command, sample)
#     connection.commit()
# except: 
#     print('paper_id already in db, not unique error ')

# # except:
# #     print('exists already')

# # read data in table 
# selecting = """SELECT db_id, paper_id, doi, status FROM papers"""
# cursor.execute(selecting)
# selected = cursor.fetchall()
# print(selected)


# # close connection and cursor 
# cursor.close() # close after db operation 
# connection.close() # close after db session 



# # python -m src.utils.paper_db


# # import sqlite3
# # # # # trial for now 

# # connection = sqlite3.connect('data/metadata/seen_papers.db')
# # print(connection)
# # cursor = connection.cursor()
# # print(cursor)

# # # grab table 
# # # form_table = """
# # # CREATE TABLE IF NOT EXISTS papers (
# # # db_id INTEGER PRIMARY KEY AUTOINCREMENT, 
# # # paper_id TEXT UNIQUE, 
# # # status TEXT, 
# # # url TEXT, 
# # # doi TEXT, 
# # # year INTEGER, 
# # # citation_count INTEGER
# # # )
# # # """
# # form_table = """
# # CREATE TABLE IF NOT EXISTS papers (
# # db_id INTEGER PRIMARY KEY AUTOINCREMENT, 
# # paper_id TEXT UNIQUE, 
# # status TEXT
# # )
# # """

# # cursor.execute(form_table)
# # connection.commit() # save changes 

# # # example 
# # # sample= [
# # #     ('temp_id', 'accepted', 'temp_url', 'temp_doi', 1, 2)
# # # ]
# # sample= [
# #     ('temp_id', 'accepted')
# # ]

# # # try: 
# # # insert_command = """
# # # INSERT INTO papers (paper_id, status, url, doi, year, citation_count)
# # # VALUES (?,?,?,?,?,?)
# # # """
# # try: 
# #     insert_command = """
# #     INSERT INTO papers (paper_id, status)
# #     VALUES (?,?)
# #     """
# #     cursor.executemany(insert_command, sample)
# #     connection.commit()
# # except: 
# #     print('paper_id already in db, not unique error ')

# # # except:
# # #     print('exists already')

# # # read data in table 
# # selecting = """SELECT db_id, paper_id, status FROM papers"""
# # cursor.execute(selecting)
# # selected = cursor.fetchall()
# # print(selected)


# # # close connection and cursor 
# # cursor.close() # close after db operation 
# # connection.close() # close after db session 



# # # python -m src.utils.paper_db