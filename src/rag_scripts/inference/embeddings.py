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


