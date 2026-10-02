''' main driver for data ingestion process'''

from src.rag_scripts.data_ingestion.collect import Collect 
from src.rag_scripts.data_ingestion.document_ingestion.document_ingestion_driver import DocumentIngestionDriver
from src.utils.helper import append_json_dict

from src.constants.filepaths import FilePaths 

from src.schemas.ingestion_basemodel import OpenAlexPaper, Document
from src.constants.methods import ChunkingMethods, TokenizationMethods, RetrievalMethods
from src.schemas.retrievers_basemodel import RetrieverSpecs

from src.constants.filepaths import FilePaths

from tqdm import tqdm 
import logging 
from pathlib import Path 
from pydantic import validate_call
from collections import defaultdict

# TODO: retriever portion has to be done 
# CALL: give list of queries

class DataIngestionProcess: 
    '''
    follows entire data ingestion pipeline from quering api to adding text to db

    collect.py 
    document_ingestion_driver.py 
    chunking <- methods 
    retriever/ DB 

    this process is done to create and add to retrievers as the openalex api is queried 
    as a result, there will be multiple retrievers created (go gauge performance of them)
        these will be saved in retrievers/ folder 
    '''

    def __init__(self) -> None:
        self.logger = logging.getLogger('main_logger')

        self.collect= Collect()
        self.process = DocumentIngestionDriver()
            # give OpenAlexPaper, returns Document with full quality checked text 

    def driver(self, queries: list[str]) -> None : 
        '''
        driver for ingestion 
        if the paper cannot be ingested properly, place metadata in dead letter queue
        '''
       
        documents = self.collect_to_fulltext(queries)
        if not documents: 
            self.logger.debug(f'no proper documents for {queries}')
            return 

        # there are documents to be processed and placed into retrieval architecture/db 
        all_processed_tokenized_chunks =self.fulltext_to_splittext(documents)

        # pass the variously chunked and tokenized text set to retriever creation 
        for method_specification, tokenized_chunk_list in all_processed_tokenized_chunks.items(): 
            self.retriever_creation(tokenized_chunks=tokenized_chunk_list,
                                    chunking_method = method_specification[0], 
                                    tokenization_method= method_specification[1] )


            self.logger.debug('chunking done for document')

    ### retriver creation 
    @validate_call
    def retriever_creation(self, tokenized_chunks: list[list[str]], chunking_method: ChunkingMethods, tokenization_method: TokenizationMethods) -> None: 
        ''' 
        this creates the retriever given INFO 

        the info is bundled in such a way that it is easy to create retrivers with different configurations including 
            different chunking, tokenization, and retrieval architectures 
        the info contains: tokenized chunks, retriever specs
            retriever specs (ChunkingMethods, TokenizationMethods, RetrieverMethods )
        '''
        # TODO: deal with saving ... 

        path = Path(FilePaths.RETRIEVERS)
        new = f'{path}/{}'

        for retrival_method in RetrievalMethods: 
            retrival_method.value # TODO: how to do this???? 
        pass 

    ### chunking and tokenizing 
    @validate_call
    def fulltext_to_splittext(self, documents: list[Document]) -> dict[tuple[ChunkingMethods, TokenizationMethods], list[list[str]]] : 
        '''
        takes in all documents and transforms them with the permuations of chunkers and tokenizers 
            gives back set of lists of tokenized_chunks 
            number of lists is n chunking methods * n tokenization methods 
            key = a chunking method, a tokenizatoin method 
            value = list of tokenized chunks 
        '''
        # clear tracker 
        self.permuation_tracker= defaultdict(list)
        
        for document in documents: 
            self.chunk_tokenize_text(document)

        return self.permuation_tracker

    
    def chunk_tokenize_text(self, document: Document) -> None: 
        '''
        this chunks and tokenized in all the ways specified by the enum classes 
        
        the resulting tokenized_text is saved in the global permuation tracker
            this is to be used by the retriver creation process later on 
        
        split full text into decomposed text 
            chunking = split on meaningful structures 
            tokenization = split on smallest unit for retriever
        '''
        for chunking_method in ChunkingMethods: 
            text_chunked= chunking_method.value().driver(document)

            for tokenizer_method in TokenizationMethods: 
                tokenized_chunk= tokenizer_method.value().apply_tokenization() # FIXME remove apply tokenization.... 

                # add text to global tracker now 
                self.permutation_tracker[(chunking_method, tokenizer_method)].append( tokenized_chunk) 

        return 


    ### collecting to processed full text 
    def collect_to_fulltext(self, queries:list[str]) -> list[Document] | None : 
        ''' 
        controls driver until full text is found in Document format 
        sends letter to deadletterqueue if needed

        # process each list of chunks after query 
            grab references 
        '''
        documents= []

        # get all the OpenAlexPapers 
        paper_responses = self.collect.driver(queries)
        for paper in tqdm(paper_responses, desc= 'Ingestion Progress'): 
            # download and process the paper 
            document= self.process.driver(paper)
            if not document : 
                self.logger.warning(f'{paper.paper_id} cannot be downloaded and processsed ')
                # add this to dead letter queue 
                self.dead_letter_queue(paper)
                continue  
            self.logger.info(f'{paper.paper_id} is successfully downloaded and processsed to {document.directory_processed_pdf}')

            documents.append(document)
        return documents 


    ### handling processed paper metadata 
    def dead_letter_queue(self, paper: OpenAlexPaper ) -> None: 
        ''' add paper to .jsonl file for later analysis '''
        append_json_dict(info = paper.model_dump(), path = Path(FilePaths.DEAD_LETTER_QUEUE + '/ingestion_DLQ.jsonl'))
        self.logger.info(f'{paper.paper_id} placed into ingestion dead letter queue')
        return 

    def completely_processed_papers(self, paper: OpenAlexPaper) -> None: 
        ''' 
        paper metadata added to corpus dictionary
        enables to track all processed papers 
        '''
        # TODO: connect to finished paper processing in driver of this class 

        append_json_dict(info = paper.model_dump(), path = Path(FilePaths.METADATA + '/corpus_dictionary.jsonl'))
        self.logger.info(f'{paper.paper_id} fully ingested, placed into corpus dictionary')
        return 