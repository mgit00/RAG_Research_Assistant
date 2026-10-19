
import logging 
from pydantic import validate_call

from src.schemas.ingestion_basemodel import Document, Chunk
from src.rag_scripts.data_ingestion.chunking.baseline_chunker import BaselineChunker
from src.constants.filepaths import FilePaths 

import re 

'''
this deals with making section aware chunking 
'''

# NOTE : used in data_ingestion_driver.py 

class SectionAwareChunker: 
    '''
    creates chunks based on section 
    
    uses save_chunks from baseline to save the list of chunks made 
    uses create_chunks to chunk the section-split text

    need to split based on section 
    need to create Chunk instance 

    for line in text: 
        if line is heading 
            if text_section: 
                create sectioned 
            set heading
        
            pass 
        if not: 
            add to text string counter 

    '''
    def __init__(self): 
        self.logger = logging.getLogger('main_logger') 

        self.pattern = re.compile( # r"^\d+(?:\.\d+)*|[IVX]+)[\s\.\-]+(.{2,100})$" 
            r"^(" # anchor of ^ to start of line, start of group 1 
            r"\d+(?:\.\d+)*" # normal numbers (1+ digits and digits with . as well)
            # ?: prevents making uneccessary groups 
            r"|"# or 
            r"[IVX]+" # roman numeral 
            r")" # close group 1 
            r"[\s\.\-]+" # space, dot, dash - not saved because outside of capturing parenthesis
            r"(" # group 2 start
            r".{5,30}" # . for any character, limited by length 2 to 100 
            r")" # end of group 2 
            r"$", # anchor to end of line 
            re.IGNORECASE,
        ) 

        self.common_headings = {
            "abstract",
            "introduction",
            "background",
            "related work",
            "method",
            "methodology",
            "methods",
            "experiments",
            "results",
            "discussion",
            "conclusion",
            "limitations",
            "references",
        }

        self.baseline_chunker = BaselineChunker()

    @validate_call 
    def driver(self, document: Document ) -> list[Chunk]: 
        ''' 
        driver code for this class 
        takes document, and returns list of chunks 
        '''
        all_chunks =[]
        text = document.text

        # split text on sections 
            # find sections 
        sections = self.get_sections(text) 
        self.logger.debug(f'document {document.paper_id} sectioned for chunker ')

        i=0 # chunk counter, doesn't directly indicate to section or chunk count in section 

        # for each section, use create_chunks from BaselineChunker 
        for section, text_section in sections.items(): 
            chunk_list = self.baseline_chunker.create_chunks(text_section)

            # for each chunk, define the chunk intance 
            for chunk in chunk_list: 
                chunk_instance = Chunk(
                                chunk_id = f'{document.paper_id.split("/")[-1]}_{i}' , 
                                chunk_index = i, 
                                text_chunk= chunk, 
                
                                # section metadata 
                                section= section, 
                
                                # paper metadata 
                                paper_id=document.paper_id, 
                                title = document.title, 
                                doi = document.doi , 
                                year = document.year, 
                                citation_count= document.citation_count, 
                                source = document.source
                            )

                all_chunks.append(chunk_instance)
                i+= 1 

        # save chunks now 
        self.baseline_chunker.save_chunks(chunks = all_chunks, 
                                          path = FilePaths.SECTION_AWARE_CHUNKS, 
                                          readable_path=FilePaths.SECTION_AWARE_CHUNKS_READABLE)
        return all_chunks 

    def get_sections(self, full_text_unsplit: str) -> dict[str, str]: 
        ''' takes the full text and returns the text sections 
        
        
        header is not done correctly, have to correlate to previously read header '''
        sections = {}
        full_text= full_text_unsplit.splitlines(keepends= True)

        # traverse through text line by line 
        current_header = None 
        section_text = [] # rejoin based on empty space, not on line
            # splitlines are kept to maintain original format 

        for line in full_text: 
            possible_header= self.check_line(line) # next (if next) header encountered 
            if possible_header: 
                sections[current_header] = ''.join( section_text)

                current_header = possible_header 
                section_text= [] # reset to gather below lines 
                 
            else: # non header text 
                section_text.append(line)

        # if there is text below which hasn't been added yet, add back 
        if section_text: 
            sections[current_header] = ''.join( section_text)

        return sections
         

    def check_line(self, line: str) -> None | str: 
        ''' returns the header if the line is a header, otherwise none '''
        line = line.strip().lower() # remove spaces before and after middle 
        # check common headings 
        if line in self.common_headings: 
            return line
        # check regex pattern matching 
        matching = self.pattern.match(line)
        if matching: 
            self.logger.warning(f'section made {matching.groups()}') # FIXME comment out, can improve chunker 
            return matching.groups()[1] # groups, not group- this gives entire string 

        return None 



# from src.utils.helper import load_document
# doc = load_document('data/processed/W4389519118.jsonl')
# split = SectionAwareChunker().driver(doc)

# for s in split[:4]: 
#     print(s)
#     print('\n\n\n')


