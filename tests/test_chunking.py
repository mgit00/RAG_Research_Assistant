
'''
tested  
'''
from src.ingestion.chunking import Chunking
from src.utils.ingestion_basemodel import Chunk, Document

import json 


data = 'data/processed/W4323655724.jsonl'



def test_chunking(): 
    chunking = Chunking()

    # get the data, and covert back to Document instance for ease of accessing code
    with open(data, 'r' ) as file: 
        data_dict = json.load(file)

    document = Document(**data_dict)
    print(document.paper_id)

    text = document.full_text

    # chunk text 
    chunks = chunking.chunk_text(text)

    temp= chunks[:3]

    for t in temp: 
        print(t)

def test_create_chunks(): 
    chunking = Chunking()

    # get the data, and covert back to Document instance for ease of accessing code
    with open(data, 'r' ) as file: 
        data_dict = json.load(file)

    document = Document(**data_dict)

    # chunk text 
    chunks = chunking.create_chunks(document)

    print(chunks[0])


def test_driver(): 
    chunking = Chunking()
    chunking.driver()


# test_chunking() 
# test_create_chunks()
test_driver()


# python -m tests.test_chunking