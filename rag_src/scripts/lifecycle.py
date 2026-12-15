#### --- 
# my api 

from scripts.utils.logger import make_logger
from scripts.ingestion.collect import Collect
from scripts.data_management.paper_db import paper_table_instance
from scripts.ingestion.processing import Processing
from scripts.data_management.chunk_db import chunk_table_instance
from scripts.ingestion.chunking import Chunking 
from scripts.ingestion.retriver_updates import RetriverUpdates
from scripts.ingestion.retrievers.retriever_manager import retriever_manager



def open_app(): 
    make_logger()

    # open dbs 
    print('PAPER TABLE ')
    paper_table_instance.open_db()
    paper_table_instance.get_table() # create table if needed 

    print('CHUNK TABLE ')
    chunk_table_instance.open_db()
    chunk_table_instance.get_table() #

    # open retrivers 
    retriever_manager.open_data_manager()


def close_app(): 

    # close retrivers 
    retriever_manager.close_data_manager()

    # close dbs 
    paper_table_instance.close_db()
    chunk_table_instance.close_db()



def lifecycle(): 
    '''
    this is used to open and close up db 
    '''
    open_app()

    #####
    print(paper_table_instance.read_db())
    print(chunk_table_instance.read_db())
    # c = Collect()
    # c.driver([ "retrieval augmented generation" ])


    # print(paper_table_instance.read_db())


    # p = Processing()
    # # p.grab_unprocessed()
    # p.process(p.grab_unprocessed())

    # print(paper_table_instance.read_db())
    

    c= Chunking()
    c.driver()

    print(chunk_table_instance.read_db())

    ru= RetriverUpdates()
    d = ru.grab_unaddded_chunks()
    print([ (k, len(v)) for k,v in d.items()])
    ru.update_retrievers(d['baseline_chunks'], d['section_aware_chunks'])



    print(chunk_table_instance.read_db())


    ####----

    close_app()




lifecycle()

# python -m scripts.lifecycle


    
