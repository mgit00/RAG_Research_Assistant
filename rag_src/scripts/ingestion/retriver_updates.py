import logging 

from scripts.utils.schemas import Chunk 
from scripts.data_management.chunk_db import chunk_table_instance 
from scripts.ingestion.retrievers.retriever_manager import retriever_manager
from scripts.config.rag_settings import rag_settings

class RetriverUpdates: 
    '''
    this class takes the info form chunk table and converts it into retriver updates 
    the chunks taked from the table will be the ones which are not already put into the retriever 
        this is dependent on the type of retriever though 
        bm25 requires all, however this is handled well in the class so just new list of chunks can be passed in 
    '''
    def __init__(self) -> None:
        self.logger = logging.getLogger('main_logger')

    def driver(self) :
        sets = self.grab_unaddded_chunks()
        self.update_retrievers(sets['baseline_chunks'], sets['section_aware_chunks'])
        return 

    def grab_unaddded_chunks(self) -> dict[str, list[Chunk]]: 
        '''
        this takes the chunk table and gets the chunks which havent yet been added to the retrivers 
        then, it is added to the retriver 
        and the status in the table is changed to 'added_to_retriver'
        '''

        if not chunk_table_instance.connection: 
            raise Exception('code called connection when it wasnt defined ')
        
        # open up cursor 
        cursor = chunk_table_instance.connection.cursor()

        # get the rows which are of status queried 
        command = f"""SELECT * FROM {chunk_table_instance.db_name}
                WHERE status = 'chunked' 
                LIMIT {rag_settings.limit_retriver_updates} """ 

        queried = cursor.execute(command).fetchall() # fetchall for rows rather than cursor object 
        cursor.close()

        baseline_chunks = []
        section_aware_chunks = []

        # convert the rows into the basemodel form 
        for (status, chunk_id, paper_id, chunk_index, chunk_method, text_chunk, section, title, doi, year, citation_count, source) in queried: 
            chunk= Chunk(
                chunk_id = chunk_id, 
                paper_id=paper_id,
                chunk_index= chunk_index, 
                chunk_method=chunk_method, 
                text_chunk= text_chunk, 
                section = section, 
                title=title,
                doi=doi,
                year=year,
                citation_count=citation_count,                   
                source=source,
            )

            if chunk_method == 'baseline': 
                baseline_chunks.append(chunk)
            else: 
                section_aware_chunks.append(chunk)

        print('baseline chunks', [(chunk.chunk_id, chunk.text_chunk[:30]) for chunk in baseline_chunks])
        print('section aware chunks', [(chunk.chunk_id, chunk.text_chunk[:30]) for chunk in section_aware_chunks])
        return {'baseline_chunks': baseline_chunks, 'section_aware_chunks': section_aware_chunks}



    def update_retrievers(self, baseline_chunks: list[Chunk], section_aware_chunks: list[Chunk] ) -> None : 
        '''
        # CALL: given the different chunks, the associated retrievers will be updated
        ''' 
        # 'baseline', 'section_aware' chunking methods are used
        # apply these to each of the retriever types implmented 
            # TODO: current retriever set is bm25 

        # update baseline bm25 
        retriever_manager.retrieverbm25_class_baseline_chunking.update_retriever(baseline_chunks,[] ) # FIXME: section_aware_chunks, self.queries) track queries somewhere, should be matched with all data in processed disk, or remove feature here and just track gloablly in disk 
        self.logger.info(f'augmented baseline bm25 by {len(baseline_chunks)} ')
        
        # update section aware bm25 
        retriever_manager.retrieverbm25_class_section_aware_chunking.update_retriever(section_aware_chunks, [])
        self.logger.info(f'augmented section aware bm25 by {len(section_aware_chunks)} ')


        # update baseline dense 
        retriever_manager.retriever_dense_class_baseline_chunking.update_retriever(baseline_chunks)
        self.logger.info(f'augmented baseline dense by {len(baseline_chunks)} ')

        # update section aware dense 
        retriever_manager.retriever_dense_class_section_aware_chunking.update_retriever(section_aware_chunks)
        self.logger.info(f'augmented section aware dense by {len(section_aware_chunks)} ')

        self.logger.info(f'implemented retrievers have been updated with chunked text')


        updates = [{'chunk_id': chunk.chunk_id }for chunk in baseline_chunks]
        updates.extend( [{'chunk_id': chunk.chunk_id} for chunk in section_aware_chunks] )
        
        chunk_table_instance.batch_update_chunks(updates)
        self.logger.warning(f'ingestion step complete for queries set ')
