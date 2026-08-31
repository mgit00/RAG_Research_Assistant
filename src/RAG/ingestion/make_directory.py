
from RAG.utils.filepaths_enum import FilePaths
from pathlib import Path 


def make_directory(): 
    '''make directory if needed for all paths in Filepath '''
    for path in FilePaths: 
        Path(path.value).mkdir(parents= True, exist_ok=True )

