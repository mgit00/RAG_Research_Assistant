from RAG.ingestion.document_processing.parser import Parser
from pathlib import Path 

from RAG.utils.ingestion_basemodel import ParsedTextInfo

# parser = Parser()
# p = Path ('data/raw/W4389984066.pdf')
# parsed, infos = parser.parsing(p)

# print(parsed[:450])
# print(infos)

d = {'full_pdf_path': 'path', 'metadata': {'1':2}, 'pages': 4, 'pdf_header': 'header'}

temp = ParsedTextInfo(**d) # temp= ParsedText.model_validate(d)
print(temp)
print(temp.__dict__)
print(temp.model_dump())


