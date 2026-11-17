'''
class to chunk text and update the retrievers 
'''
from src.pipeline.abc_driver import ABCDriver
from src.config.data_management import data_manager

from src.rag_scripts.data_ingestion.chunking.baseline_chunker import BaselineChunker
from src.rag_scripts.data_ingestion.chunking.section_aware_chunker import SectionAwareChunker

from src.schemas.ingestion_basemodel import Document, Chunk 
from src.constants.filepaths import FilePaths

from collections import defaultdict 
from pathlib import Path 
from tqdm import tqdm 
import json 


class UpdateChunkRetriever(ABCDriver): 
    def run_driver(self) -> None :
        '''
        # CALL: nothing is needed to be passed (read from disk), and nothing is returned (data_manager state is updated )
        # FIXME when to resave state ??????
        # FIXME remove all files in chunk folders first 
        # FIXME what if no papers found? give error exception

        this passes data in disk to chunking and retriever updates 
        '''
        # get all Document objects from processed paper disk 
        documents=[]

        folder = Path(FilePaths.PROCESSED_PDFS.value)
        files = list(folder.glob('*.jsonl'))

        for path in files:  
            with open(path, 'r' ) as file: 
                # laod file as dictionary 
                data_dict = json.load(file) 
                # convert to document object for ease 
                document = Document(**data_dict)
                documents.append(document)


            

        # DONE: split the fulltext based on chunking 
        chunks_methods= self.chunk_text(documents)
        self.logger.info(f'full texts are chunked in various implemented methods')

        # DONE: update all retrivers copus 
        self.update_retrievers(chunks_methods['baseline'], chunks_methods['section_aware'])
        self.logger.info(f'implemented retrievers have been updated with chunked text')

        self.logger.warning(f'ingestion step complete for queries set ')

        return 
    
    def update_retrievers(self, baseline_chunks: list[Chunk], section_aware_chunks: list[Chunk] ) -> None : 
        '''
        # CALL: given the different chunks, the associated retrievers will be updated
        ''' 
        # 'baseline', 'section_aware' chunking methods are used
        # apply these to each of the retriever types implmented 
            # TODO: current retriever set is bm25 

        # update baseline bm25 
        data_manager.retrieverbm25_class_baseline_chunking.update_retriever(baseline_chunks,[] ) # FIXME: section_aware_chunks, self.queries) track queries somewhere, should be matched with all data in processed disk, or remove feature here and just track gloablly in disk 
        # update section aware bm25 
        data_manager.retrieverbm25_class_section_aware_chunking.update_retriever(section_aware_chunks, [])
        # update baseline dense 
        data_manager.retriever_dense_class_baseline_chunking.update_retriever(baseline_chunks)
        # update section aware dense 
        data_manager.retriever_dense_class_section_aware_chunking.update_retriever(section_aware_chunks)


    
    def chunk_text(self, documents: list[Document] ) -> dict[str, list[Chunk]]: # return dictionary of chunked text based on method of chunking 
        '''
        # CALL given list of documents, returns the chunks methods list 
        this chunks the full text 
        returns dict, example: res['baseline] = list of list of strings 
        '''
        res = defaultdict(list)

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

            res['baseline'].extend(baseline)
            res['section_aware'].extend(section_aware)

        return res 