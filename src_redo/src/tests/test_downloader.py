from RAG.ingestion.document_processing.downloader import Downloader

downloader = Downloader()

downloaded= downloader.downloading( paper_id="https://openalex.org/W4389984066",url ='https://arxiv.org/pdf/2312.10997')

print(downloaded[:50])


