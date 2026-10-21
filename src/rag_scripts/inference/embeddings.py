'''
this handles the embeddings for the dense retriver 
'''

from src.config.config_settings import config_settings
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




# from src.schemas.ingestion_basemodel import Chunk 

# import json 
# from pathlib import Path 

# path= Path('data/chunks/W4362515116_0.jsonl')

# with open(path, 'r' ) as file: 
#     # laod file as dictionary 
#     data_dict = json.load(file) 
#     # convert to document object for ease 
#     chunk = Chunk(**data_dict)

# load in example chunk first 
# print(chunk)

# python -m src.rag_scripts.inference.embeddings

