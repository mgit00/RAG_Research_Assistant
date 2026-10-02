from pathlib import Path

from config.user_settings import FilePaths

# XXX: uncessary?
for p in list(Path(FilePaths.PROCESSED_PDFS.value).glob('*.jsonl')): 
    print(p)



# python -m src.ingestion.vector_embedding