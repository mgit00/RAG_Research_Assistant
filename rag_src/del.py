# with open('../data/metadata/papers.jsonl', 'r', encoding='utf-8') as file:
    
#     paper_count = sum(1 for line in file if line.startswith('{'))

# print(paper_count)

# # python 

from pathlib import Path 

f= 'data/databases/paper_table.db'

print(Path(f).stem)



# python -m del