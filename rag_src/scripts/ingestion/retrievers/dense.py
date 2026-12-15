'''
this class manages the dense retriever 
'''

# CALL: called beginning from data_manager.py 

from scripts.config.rag_settings import rag_settings 
from scripts.utils.constants import FilePaths
from scripts.config.config_settings import config_settings
from scripts.utils.schemas import DenseRetrieverBundle, Chunk 

import logging 
from pathlib import Path
import pickle 
import numpy as np 

'''
this handles the embeddings for the dense retriver 
'''

from sentence_transformers import SentenceTransformer

model = SentenceTransformer(config_settings.embedding_model_name)
def get_embeddings(text_chunks: list[str]  ) : 
    # model = SentenceTransformer(config_settings.embedding_model_name)
    embeddings = model.encode(
        text_chunks, 
        batch_size = 32, 
        show_progress_bar=True, 
        normalize_embeddings=True, 
        convert_to_numpy=True
    )

    return embeddings 



class DenseRetriever: 
    '''
    given a list of chunks, make the dense retriver 
    similar to bm25 for the functions to be called 
    '''
    def __init__(self, retriever_name:str) -> None:
        self.logger = logging.getLogger('main_logger')
        self.retriever_file = f'{FilePaths.RETRIEVERS.value}/{retriever_name}.pkl'
        self.retriever_name = retriever_name

        self.current_bundle= None

    def get_init_retriever(self)-> None : 
        ''' 
        if no retriever exists, it is created 
        otherwise, the existing retriever is given 
        '''
        if Path(self.retriever_file).is_file(): 
            self.current_bundle = self.load_retriver() 
            return 
        else: 
            # TODO verify that the bundle model name is the same as the settings model name after more models are implemented 
            # this prevents model loading errors 

            bundle = DenseRetrieverBundle(model_name = config_settings.embedding_model_name, 
                                embeddings= np.empty((0, 384)), 
                                chunks_metadata= []) # list of CHunks 
              
            
            self.current_bundle = bundle 
            # save the empty retriever 
            self.save_retriever()
            pass 


    def save_retriever(self) -> None :
        with open(self.retriever_file, 'wb') as retriever_file: 
            pickle.dump(self.current_bundle, retriever_file) 
        return 

    def load_retriver(self) -> DenseRetrieverBundle: 
        with open(self.retriever_file, 'rb') as retriver_file: 
            bundle = pickle.load(retriver_file)

        return bundle 


    def update_retriever(self, new_chunks : list[Chunk]) -> None: 
        '''
        updates the retriever embeddings and chunks list 
        no need to track queries, that will be done by processing class # TODO 
        '''
        if len(new_chunks) ==0: 
                self.logger.debug(f'no new chunks to append to dense, continuing on, prevents stack by 0 error, total of {len(self.current_bundle.chunks_metadata)}')
                return 
        
        # do embeddings 
        text_chunks = [chunk.text_chunk for chunk in new_chunks]
        new_embeddings = get_embeddings(text_chunks) # np array 

        # update the bundle model 
            # update embeddings 
            # update the chunks list 
        self.current_bundle.embeddings = np.vstack((self.current_bundle.embeddings, new_embeddings)) # NOTE complete reassignment for now
        self.current_bundle.chunks_metadata.extend(new_chunks)

        self.logger.debug(f'dense retriever updated: {self.retriever_name}, for total of {len(self.current_bundle.chunks_metadata)}')

    # TODO retrieve 
    def retrieve(self, eval_query: str)-> list[tuple[float, Chunk]] : # scores and associated tokenized chunks
        '''
        retrieve ranked chunks
        returns the scores and associated Chunk object 
        '''
        # TODO handle empty string

        query_embedding = get_embeddings([eval_query])[0]

        scores = self.current_bundle.embeddings @ query_embedding # get scores 

        # sort the scores 
        sorted_chunks= sorted(
            zip(scores, self.current_bundle.chunks_metadata), 
            key= lambda x: x[0], 
            reverse = True )

        
        # cut off all entries beyond cutoff value in rag settings 
            # this will lighten the load for computing scores 
        sorted_chunks = sorted_chunks [: rag_settings.cutoff_k]
        return sorted_chunks