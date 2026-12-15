# # with open('data/metadata/papers.jsonl', 'r', encoding='utf-8') as file:
    
# #     paper_count = sum(1 for line in file if line.startswith('{'))

# # print(paper_count)


# from scripts.utils.schemas import OpenAlexPaper, Document


# # with open('data/metadata/papers.jsonl', "r", encoding="utf-8") as file:
# #     res=  [
# #         OpenAlexPaper.model_validate_json(line)
# #         for line in file
# #         if line.strip()
# #     ]


# filename= 'data/metadata/papers.jsonl'
# # with open(filename, "r", encoding="utf-8") as f:
# #     res = f.read().strip().split("\n\n\n")

# # with open(filename, "r", encoding="utf-8") as file:
# #     res = [
# #         OpenAlexPaper.model_validate_json(block)
# #         for block in file.read().strip().split("\n\n\n")
# #         if block.strip()
# #     ]

# # print(res[:5])


# folder= '../data/processed'

# from pathlib import Path

# # folder = Path(folder)

# # # List of Path objects
# # files = [f for f in folder.iterdir() if f.is_file()]

# # # Or as plain strings (file names only):
# # file_names = [f.name for f in folder.iterdir() if f.is_file()]


# # print(len(file_names))
# # print(file_names[:5])


# folder = Path('../data/processed')
# papers = [
#     Document.model_validate_json(f.read_text(encoding="utf-8").strip())
#     for f in sorted(folder.glob("*.jsonl"))
#     if f.stat().st_size > 0
# ]

# print(len(papers))
# # print(papers[:5])

# papers= [paper.model_dump() for paper in papers]
# import json 
# for p in papers: 
#     p['metadata'] = json.dumps(p['metadata'])


# ### insert into db as processed !!! bc full text already exists 

# from scripts.data_management.paper_db import paper_table_instance

# paper_table_instance.open_db()
# paper_table_instance.get_table()

# cursor = paper_table_instance.connection.cursor()
# try: 
#     # NOTE: use INSERT OR IGNORE rather than just INSERT. this makes sure that unseen papers in the list get added 
#     # otherwise the entite batch isn't updated 
#     # this means that the try except block isn't needed, whereas it is needed in just INSERT
#     # only adds unseen papers 
#     insert_command = f"""
#     INSERT OR IGNORE INTO {paper_table_instance.db_name} (status, paper_id, title, doi, year, citation_count, openalex_url, first_pdf_url, source, metadata, pages, pdf_header, text)
#     VALUES ('successful_document', :paper_id, :title, :doi, :year, :citation_count, :openalex_url, :first_pdf_url, :source, :metadata, :pages, :pdf_header, :text)
#     """
#     cursor.executemany(insert_command, papers) # extra keys are ignored automatrically always 
# except: 
#     print('failed to insert queried papers ')


# cursor.close()
# paper_table_instance.connection.commit() 


# paper_table_instance.close_db()





# # # python 

# # from pathlib import Path 

# # f= 'data/databases/paper_table.db'

# # print(Path(f).stem)



# # python -m del



from openai import OpenAI

from scripts.config.config_settings import config_settings

client = OpenAI(api_key= config_settings.openai_api_key)



def generate_rag_response(user_query: str, retrieved_chunks: list[str]) -> str:
  # 1. Format the retrieved documents into a single context block
  context = "\n\n---\n\n".join(retrieved_chunks)

  # 2. Define strict instructions to prevent hallucinations
  system_prompt = (
      "You are a helpful assistant. Answer the user's question using ONLY "
      "the provided context below. If the answer is not in the context, "
      "say 'I do not have enough information to answer that.' Do not make up facts."
  )

  # 3. Combine context and query in the user message
  user_message = f"Context:\n{context}\n\nQuestion: {user_query}"

  # 4. Call the OpenAI API
  response = client.chat.completions.create(
      model="gpt-6-luna",
      temperature=config_settings.temperature,  # Low temperature keeps answers factual and grounded
      messages=[
          {"role": "system", "content": system_prompt},
          {"role": "user", "content": user_message},
      ],
  )

  return response.choices[0].message.content


# Example usage
chunks = [
    "Project Apollo started in 1961 and successfully landed humans on the Moon in 1969.",
    "The Apollo 11 mission carried Neil Armstrong, Buzz Aldrin, and Michael Collins.",
]
answer = generate_rag_response("Who was on Apollo 11?", chunks)
print(answer)


# python -m del