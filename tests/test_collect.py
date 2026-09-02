from src.ingestion.document_loading.collect import Collect 





def testing_collect(): 
    queries  = ["retrieval augmented generation",
                "large language models",]


    collect = Collect()
    res= collect.get_responses(queries)

    collect.write_collected_papers(res)

testing_collect()
# python -m tests.test_collect 