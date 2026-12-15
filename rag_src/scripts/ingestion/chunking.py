'''
this file takes the succesfully downloaded papers which aren't already chunked and chunks them 
this involvs the usage of another db chunk_table
'''

import logging
import json 
from tqdm import tqdm 

from scripts.utils.schemas import Chunk, Document
from scripts.data_management.paper_db import paper_table_instance
from scripts.data_management.chunk_db import chunk_table_instance
from scripts.utils.constants import FilePaths
from scripts.ingestion.chunkers.baseline_chunker import BaselineChunker 
from scripts.ingestion.chunkers.section_aware_chunker import SectionAwareChunker 
from scripts.config.rag_settings import rag_settings

class Chunking: 
    def __init__(self) -> None:
        self.logger =logging.getLogger('main_logger')

    def driver(self): 
        # get the documents which havent been chunked yet 
        documents = self.grab_fulltexts()

        # send documents to be chunked 
        self.chunk_text(documents)



    def grab_fulltexts(self) -> list : 
        '''
        this gets all the documents in paper_table where the paper isn't yet chunked 
        then, it is converted into Chunk objects 
        
        
        the text is chunked 
        this is then inserted into the table as chunked
        '''

        # get list of unchunked documents 
        # find 'successful_documents' in papers_table which arent processed in the chunk_table 
        
        # open up cursor 
        cursor = chunk_table_instance.connection.cursor()

        # link the paper_table to it temporarily 
        cursor.execute("ATTACH DATABASE ? AS paper_table_temp", (FilePaths.paper_table.value, ) )


        # get the rows which are of status queried 
        # papertable left join chunktable 
            # can first filter to successful document, then do left join 
        command = f"""
        SELECT paper_table.*
        FROM paper_table_temp.{paper_table_instance.db_name} as paper_table
            LEFT JOIN {chunk_table_instance.db_name} as chunk_table
            ON paper_table.paper_id = chunk_table.paper_id
        WHERE chunk_table.paper_id IS NULL
            AND paper_table.status = 'successful_document' 
        LIMIT {rag_settings.limit_chunking} 
        """ 

        chunk_unseen_papers = cursor.execute(command).fetchall() # fetchall for rows rather than cursor object 

        cursor.execute("DETACH DATABASE paper_table_temp")
        cursor.close()
        

        # get the associated Document object
        documents =  []

        for (status, paper_id, title, doi, year, citation_count, openalex_url, first_pdf_url, source, metadata, pages, pdf_header, text) in chunk_unseen_papers: 
            document= Document(
                paper_id=paper_id,
                title=title,
                doi=doi,
                year=year,
                citation_count=citation_count,
                openalex_url=openalex_url,
                first_pdf_url=first_pdf_url,
                source=source,
                metadata= json.loads(metadata), 
                pages= pages, 
                pdf_header= pdf_header, 
                text = text, 
                directory_raw_pdf=None, 
                directory_processed_pdf=None 
            )

            documents.append(document)

        # print ([(d.title, d.text[:30]) for d in documents])

        return documents

   
    
    def chunk_text(self, documents: list[Document] ) -> list[Chunk]: # return dictionary of chunked text based on method of chunking 
        '''
        this creates chunks from the list of documents 
        for ease, the chunks are split by the method of chunking 
        then, the data will be batch updated to the chunk db 
        # CALL given list of documents, returns the chunks methods list 
        this chunks the full text 
        returns dict, example: res['baseline] = list of list of strings 
        '''
        res =[]

        # baseline chunker 
        baseline_chunker = BaselineChunker()
        # section aware chunker 
        section_aware_chunker = SectionAwareChunker()
        # TODO can add more chunking methods 

        for document in tqdm(documents, desc= 'Ingestion Progress: split full text'): 
            # DONE for each document, chunk with various methods implemented 
            baseline = baseline_chunker.driver(document) 
            section_aware = section_aware_chunker.driver(document)
            # NOTE chunks saved to disk from the chunker.driver() call 

            res.extend(baseline)
            res.extend(section_aware)



        self.logger.info(f'full texts are chunked in various implemented methods')

        chunk_table_instance.batch_insert_chunks(res)

        return res 



