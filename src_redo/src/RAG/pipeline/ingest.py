'''
this calls the ingestion pipeline
'''

from RAG.ingestion.query_openalex.collect import Collect
from RAG.ingestion.document_processing.process import Process
from RAG.ingestion.make_directory import make_directory
from RAG.utils.filepaths_enum import FilePaths

QUERIES = [
            "retrieval augmented generation",
            # "large language models",
            # "transformers",
            # "text embeddings",
            # "vector databases",
            # "LLM agents",
            # "RAG evaluation",
        ]


class Ingest: 
    def __init__(self):
        self.make_directory = make_directory() # make the folders 

        # call instances 
        # collect instance 
        self.collect = Collect()
        self.process= Process()


    def driver(self, queries: list = QUERIES): 
        '''
        query openalex 
        process the documents which can be retrieved from it 
        '''

        # query openalex 
        collected_papers= self.collect.collect_papers(queries) 
        self.collect.write_collected_papers(collected_papers)
        print('all papers retrieved for queries and saved to' , FilePaths.METADATA.value+ '/papers.jsonl')

        # now process the documents 
        for paper in collected_papers: 
            print('current paper: ', paper.paper_id)
            # process 
            document  = self.process.processing(paper)
            
            if not document: # if the pdf is not able to be downloaded/parsed, then ignore the document 
                pass 

            print('saved paper in raw and parsed format- paper id', paper.paper_id, )


        return 
    



         

