

'''
used for testing various functionalities 
'''


from src.utils.paper_db import PaperDB
from src.schemas.db_basemodel import SeenPapersInfo


class TestingPaperDB: 
    p1 =  SeenPapersInfo(
        paper_id="example_paper_id_1",
        status="successful",
        url="url 1",
        doi="12345",
        year=2000,
        citation_count=12
    )
    p2 =  SeenPapersInfo(
        paper_id="example_paper_id_2",
        status="failed",
        url="url 1",
        doi="12345",
        year=2000,
        citation_count=12
    )
    p3 =  SeenPapersInfo(
        paper_id="example_paper_id_3",
        status="successful",
        url="url 1",
        doi="12345",
        year=2000,
        citation_count=12
    )
    p4 =  SeenPapersInfo(
            paper_id="example_paper_id_4",
            status="successful",
            url="url 1",
            doi="12345",
            year=2000,
            citation_count=12
        )

    papers = [p1,p2,p3, p4] # list of basemodels seenpapersinfo 

    paper_id= 'example_paper_id_1'

    def trial(self): 
        print('here')

        pdb = PaperDB()
        pdb.open_db()
        print(pdb.connection)

        pdb.get_table() # need to only do once 

        pdb.batch_insert_papers(self.papers)
        pdb.read_db()

        pdb.search(self.paper_id)

        pdb.close_db()
        pass 



TestingPaperDB().trial()
# python -m tests.testing