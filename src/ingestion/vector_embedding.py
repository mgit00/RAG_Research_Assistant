from pathlib import Path

from src.utils.filepaths_enum import FilePaths


for p in list(Path(FilePaths.PROCESSED_PDFS.value).glob('*.jsonl')): 
    print(p)



# python -m src.ingestion.vector_embedding