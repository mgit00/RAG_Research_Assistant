
'''
this driver deals with the ingestion step 
will inherit from the abc driver class 

since ingestion requires a lot of coordination, the code is 
best maintained by using sub-drivers within this ingestion driver 
'''

from src.pipeline.abc_driver import ABCDriver

from src.schemas.db_basemodel import SeenPapersInfo
from src.schemas.ingestion_basemodel import OpenAlexPaper, Document, Chunk

from src.rag_scripts.data_ingestion.collect import Collect
from src.pipeline.ingestion_subdrivers.get_fulltext import GetFulltext
from src.config.data_management import data_manager

from src.rag_scripts.data_ingestion.chunking.baseline_chunker import BaselineChunker
from src.rag_scripts.data_ingestion.chunking.section_aware_chunker import SectionAwareChunker


from tqdm import tqdm 
from collections import defaultdict

class Ingestion(ABCDriver): 
    '''
    ingestion step driver 
    collects papers from openalex query 
    then for each paper, 
        downloads, parses, and does quality check 
        this step is further controlled by another driver for better code organization 

    # TODO: more steps to add like chunking, tokenization, and retriver formation 
    '''
    def __init__(self, queries: list[str]) -> None:
        # NOTE can use super().__init__() here now, fixed reinits logger issue in parent class 
        super().__init__()
        self.logger.info('entered the ingestion driver')

        self.queries = queries 


    def run_driver(self) : # type: ignore[override] # TODO: set -> 
        '''
        ingestion phase is walked through here 
        '''
        # CALL: given a list of queries when init, add the info to the retrievers 

        # TODO: if the query is out of bounds for topic, figure out what to do- will this automatically be handled by not enough info response?
        
        # DONE collect the papers from openalexquery 
        collect = Collect()
        paper_responses = collect.driver(self.queries) 
        collect.write_collected_papers(paper_responses) # save responses to disk at papers.jsonl
        self.logger.info(f'{len(paper_responses)} collected for queries: {self.queries}')


        # DONE there is now a list of papers which should be processed to extract full text 
            # this includes: downloading, parsing, and quality check
            # from this processed, the full text will be extracted 
        documents= self.process_paper_responses(paper_responses)
        if not documents: 
            self.logger.info(f'no full text extracted documents, retreivers have no update to be done')
            return # if there are no extracted texts, exit ingestion
        self.logger.info(f'all full text documents extracted out of paper responses from queries set')

        # DONE: split the fulltext based on chunking 
        # NOTE: the distinctions between the documents will fall away by the end of this step 
        # however, the chunked text saved in disk will contain all metadata 
        chunks_methods= self.chunk_text(documents)
        self.logger.info(f'full texts are chunked in various implemented methods')

        # # TODO: give the retrivers the batch of tokenized chunks so that they will be updated
        # retriever_updates = RetrieverUpdates(chunks_methods, self.queries)
        # retriever_updates.run_driver() # update the retriver corpus 
        # # get scores 
        # retriever_scores = retriever_updates.scoring()

        # TODO: update all retrivers copus 
        self.update_retrievers(chunks_methods['baseline'], chunks_methods['section_aware'])
        self.logger.info(f'implemented retrievers have been updated with chunked text')

        self.logger.warning(f'ingestion step complete for queries set ')



    def update_retrievers(self, baseline_chunks: list[Chunk], section_aware_chunks: list[Chunk] ) -> None : 
        '''
        given the chunks, the associated retrievers will be updated
        ''' 
        # 'baseline', 'section_aware' chunking methods are used
        # apply these to each of the retriever types implmented 
            # TODO: current retriever set is bm25 

        # update baseline bm25 
        data_manager.retrieverbm25_class_baseline_chunking.update_retriever(baseline_chunks, self.queries)
        # update section aware bm25 
        data_manager.retrieverbm25_class_section_aware_chunking.update_retriever(baseline_chunks, self.queries)




    def chunk_text(self, documents: list[Document] ) -> dict[str, list[Chunk]]: # return dictionary of chunked text based on method of chunking 
        '''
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


    def process_paper_responses(self, paper_responses: list[OpenAlexPaper]) -> list[Document]: 
        '''
        process paper to get full text 
        update seen_papers database as needed 
        '''
        full_texts= [] # list of Document objects
        
        # NOTE the successful or failed tag will be used in the paper_db to track seen papers 
        seen_papers = [] # 

        # opening and getting db table is done in app_start with data_management.py 

        for paper in tqdm(paper_responses, desc= 'Ingestion Progress: extract full text'): 
            # skip processing paper if it is already seen by rag, check if in db 
            seen = data_manager.paperdb_class.search(paper.paper_id)

            if seen != None: # so that paper has already been seen by rag 
                self.logger.warning(f'paper {seen[1]} already seen by corpus, status: {seen[2]}')
                continue 


            # since there are many steps to extracting the full text, use another driver 
            create_document= GetFulltext(paper)
            document= create_document.run_driver()  

            if document: # ensure that a document can be processed from url link 
                # save document 
                create_document.save_document(document)
                # place to documents list 
                full_texts.append(document)
                # add seen_papers entry, place into live letter queue 
                seen_papers.append(SeenPapersInfo(
                    paper_id = paper.paper_id, 
                    status= 'successful', 
                    url= paper.first_pdf_url, doi= paper.doi, year= paper.year, citation_count=paper.citation_count
                ))
            else: 
                self.logger.warning(f'{paper.paper_id} in dlq, it cannot be downloaded and processsed ')
                # add seen_papers entry, place into dead letter queue 
                seen_papers.append(SeenPapersInfo(
                    paper_id = paper.paper_id, 
                    status= 'failed', 
                    url= paper.first_pdf_url, doi= paper.doi, year= paper.year, citation_count=paper.citation_count
                ))

            self.logger.debug(f'text extracted from {paper.paper_id}')
        # now, all the papers which are not previously inserted into corpus, are put through processing 
        # if possible, the full text is extracted and put into Document object 
        # either way, the success of the text extraction is noted in SeenPapersInfo object 
        # update db with this info, and continue onto Document chunking phase 

        # update db with currently seen papers
        data_manager.paperdb_class.batch_insert_papers(seen_papers)

        return full_texts





# FIXME remove code below 















# from src.ingestion.collect import Collect
# from rag_scripts.data_ingestion.document_ingestion.process import Process 

# from rag_scripts.data_ingestion.chunking.baseline_chunker import BaselineChunker 
# from rag_scripts.data_ingestion.chunking.section_aware_chunker import SectionAwareChunker 

# from config.config_settings import config_settings
# from config.user_settings import ChunkingMethods

# from schemas.ingestion_basemodel import OpenAlexPaper
# from src.utils.helper import append_json_dict
# from config.user_settings import FilePaths

# from tqdm import tqdm
# import logging 
# from pathlib import Path 

# # XXX migrate code over and remove 

# class Ingestion: 
#     '''
#     this class sees through: 
#         pulling papers from openalex api 
#         downloading them 
#         processing and doing a quality check on them 
#         chunking them 
#             either with baseline or section-aware chunker 
#     '''
#     def __init__(self):
#         self.logger = logging.getLogger('main_logger')
#         self.collect = Collect()
#         self.process = Process()
#         self.baseline_chunker= BaselineChunker()
#         self.section_aware_chunker= SectionAwareChunker()



#     def driver(self, queries: list[str]) -> None : 
#         '''
#         driver for ingestion 
#         if the paper cannot be ingested properly, place metadata in dead letter queue
#         '''
#         # get all the OpenAlexPapers 
#         paper_responses = self.collect.driver(queries)
#         for paper in tqdm(paper_responses, desc= 'Ingestion Progress'): 
#             # download and process the paper 
#             document= self.process.driver(paper)
#             if not document : 
#                 self.logger.warning(f'{paper.paper_id} cannot be downloaded and processsed ')
#                 # add this to dead letter queue 
#                 self.dead_letter_queue(paper)
#                 return 
#             self.logger.info(f'{paper.paper_id} is successfully downloaded and processsed to {document.directory_processed_pdf}')


#             # chunk the text 
#             self.logger.debug('chunking text')
#                 # choose mode 
        
#             if ChunkingMethods.BASELINE == config_settings.user_settings.chunking_method : 
#                 self.baseline_chunker.driver(document)
#                 pass 

#             if ChunkingMethods.SECTION_AWARE == config_settings.user_settings.chunking_method : 
#                 self.section_aware_chunker.driver(document)
#                 pass 

#             self.logger.debug('chunking done for document')




#     def dead_letter_queue(self, paper: OpenAlexPaper ) -> None: 
#         ''' add paper to .jsonl file for later analysis '''
#         append_json_dict(info = paper.model_dump(), path = Path(FilePaths.DEAD_LETTER_QUEUE + '/ingestion_DLQ.jsonl'))
#         self.logger.info(f'{paper.paper_id} placed into ingestion dead letter queue')
#         return 