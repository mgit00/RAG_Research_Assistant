'''
this deals with making section aware chunking 
'''


import re 
from src.utils.ingestion_basemodel import SectionAwareChunk


class SectionAwareChunking: 
    def __init__(self): 
        self.pattern = re.compile( # r"^\d+(?:\.\d+)*|[IVX]+)[\s\.\-]+(.{2,100})$" 
            r"^(" # anchor of ^ to start of line, start of group 1 
            r"\d+(?:\.\d+)*" # normal numbers (1+ digits and digits with . as well)
            # ?: prevents making uneccessary groups 
            r"|"# or 
            r"[IVX]+" # roman numeral 
            r")" # close group 1 
            r"[\s\.\-]+" # space, dot, dash - not saved because outside of capturing parenthesis
            r"(" # group 2 start
            r".{2,100}" # . for any character, limited by length 2 to 100 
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

    def check_line(self, line: str) -> bool: 
        line = line.strip() # remove spaces before and after middle 

        print(self.pattern.match(line).groups())
        if line.lower() in self.common_headings or self.pattern.match(line): 
            return True 

        return False 

    def section_split(self, full_text: str): 
        '''
        this detects the sections based on the full text
        ''' 
        full_text= full_text[:1000]







        return full_text[:1000]



from src.utils.helper import load_document
# doc = load_document('data/processed/W4323655724.jsonl')
# split = SectionAwareChunking().section_split(doc.full_text)

# print(split)


l = '1.1 here'
split = SectionAwareChunking().check_line(l)
print(split)

# python -m src.ingestion.section_aware_chunking    