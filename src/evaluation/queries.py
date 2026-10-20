from pydantic import BaseModel, Field
from enum import Enum 

# [x] : can add more examples if wanted 
class Categories(str, Enum): 
    ''' 
    inhert str to ensure that pydantic works properly 
    pydantic may give embedding instead of associated str when using model_dump 
    '''
    FACT = 'factual' # What datasets were used to evaluate the proposed retrieval method?
    CONCEPT = 'conceptual' # Why can retrieval augmentation reduce factual errors in language models?
    COMPARE= 'comparative' # How does dense retrieval differ from BM25? 

class Difficulty(int, Enum): 
    # [.name], (.value) 
    EASY= 1 
    MEDIUM = 2 
    HARD = 3 


class EvaluationQuery(BaseModel): 
    '''
    make the evaluation queries/schema for the downloaded papers 
    '''
    id: int 
    query: str 

    category: Categories  # no default values for this class 
    difficulty: Difficulty 

    relevant_paper: list[str] = Field(default_factory=list )
    relevant_chunks: list[str] = Field(default_factory= list) # field is good practice, especially for basesettings

    note: str| None = None 



class EvaluationQueries: 
    # no need to create class instance to use it, loaded only 1 time
    # this means it is same across diff instances
    # allows mutability across all instances

    '''    
    these papers were retrieved with 5 responses to the 2 following prompts: 
        "retrieval augmented generation",
        "large language models",
    "paper_id": "https://openalex.org/W4319662928",
    "paper_id": "https://openalex.org/W4323655724",
    "paper_id": "https://openalex.org/W4362515116",
    "paper_id": "https://openalex.org/W4362515116",
    "paper_id": "https://openalex.org/W4389519118",
    "paper_id": "https://openalex.org/W4389984066",
    "paper_id": "https://openalex.org/W4393147129",
    "paper_id": "https://openalex.org/W4402670290",
    "paper_id": "https://openalex.org/W4411630045",

    # bad papers: 



    these are paper-level for now 
        this will allow me to better compare the baseline chunker vs section aware chunker 
        these chunking methods give different chunks, so the goal of evaluation is based on guessing the right paper 
            rather than different chunks of different chunking mechanisms  
    '''

    @classmethod
    def load_queries(cls) ->  list[EvaluationQuery]:
        # cls allows to access class var itself 
        res = []
        for name, object in vars(cls).items(): 
            if isinstance(object, EvaluationQuery): 
                res.append(object) 
        return res 

    
    eq26= EvaluationQuery(
        id= 26, 
        query = 'how does multihop QA differ in performance to ASQA?', 
        category=Categories.COMPARE, # can also use .factual 
        difficulty = Difficulty.HARD, 
        relevant_paper= ['https://openalex.org/W4389519118'],
    )

    eq25= EvaluationQuery(
        id= 25, 
        query = 'what is open domain summerization?', 
        category=Categories.FACT, # can also use .factual 
        difficulty = Difficulty.EASY, 
        relevant_paper= ['https://openalex.org/W4389519118'],
    )

    eq24= EvaluationQuery(
        id= 24, 
        query = 'how do humans differ from LMs when creating content?', 
        category=Categories.COMPARE, # can also use .factual 
        difficulty = Difficulty.MEDIUM, 
        relevant_paper= ['https://openalex.org/W4389519118'],
        note= 'use the same term LM, but reverse the sentence/paragraph structure '
    )
    
    eq23= EvaluationQuery(
        id= 23, 
        query = 'what is flare?', 
        category=Categories.FACT, # can also use .factual 
        difficulty = Difficulty.EASY, 
        relevant_paper= ['https://openalex.org/W4389519118'],
    )

    eq22= EvaluationQuery(
        id= 22, 
        query = 'how do you improve LLMs answering medical questions?', 
        category=Categories.CONCEPT, # can also use .factual 
        difficulty = Difficulty.MEDIUM, 
        relevant_paper= ['https://openalex.org/W4384071683'],
    )

    eq21= EvaluationQuery(
        id= 21, 
        query = 'what is self consitency?', 
        category=Categories.FACT, # can also use .factual 
        difficulty = Difficulty.HARD, 
        relevant_paper= ['https://openalex.org/W4384071683'],
        note= 'there is not an explicit definition in the text, so this information has to be pieced together and inferred'
    )

    eq20= EvaluationQuery(
        id= 20, 
        query = 'explain the difference between pubmedgpt and flan-palm on the medQA?', 
        category=Categories.COMPARE, # can also use .factual 
        difficulty = Difficulty.EASY, 
        relevant_paper= ['https://openalex.org/W4384071683'],
    )

    eq19= EvaluationQuery(
        id= 19, 
        query = 'what are general practices of industrial level LLMs?', 
        category=Categories.CONCEPT, # can also use .factual 
        difficulty = Difficulty.HARD, 
        relevant_paper= ['https://openalex.org/W4362515116'],
    )

    eq18= EvaluationQuery(
        id= 18, 
        query = 'what is an attention sink?', 
        category=Categories.FACT, # can also use .factual 
        difficulty = Difficulty.EASY, 
        relevant_paper= ['https://openalex.org/W4362515116'],
    )

    eq17= EvaluationQuery(
        id= 17, 
        query = 'what is the difference between sparse attention and attention grouping?', 
        category=Categories.CONCEPT, # can also use .factual 
        difficulty = Difficulty.HARD, 
        relevant_paper= ['https://openalex.org/W4362515116'],
    )

    eq16= EvaluationQuery(
        id= 16, 
        query = 'what are the data preprocessing steps?', 
        category=Categories.FACT, # can also use .factual 
        difficulty = Difficulty.MEDIUM, 
        relevant_paper= ['https://openalex.org/W4362515116'],
        note= 'targets 1 section entirely'
    )

    eq15= EvaluationQuery(
        id= 15, 
        query = 'how much does llama allocate its tokens to mathematical resoning?', 
        category=Categories.FACT, # can also use .factual 
        difficulty = Difficulty.EASY, 
        relevant_paper= ['https://openalex.org/W4362515116'],
    )

    eq14= EvaluationQuery(
        id= 14, 
        query = 'how do modern language models differ from older models?', 
        category=Categories.CONCEPT, # can also use .factual 
        difficulty = Difficulty.MEDIUM, 
        relevant_paper= ['https://openalex.org/W4362515116'],
    )

    eq13= EvaluationQuery(
        id= 13, 
        query = 'what is the difference between convolution neural nets and transfomers?', 
        category=Categories.COMPARE, # can also use .factual 
        difficulty = Difficulty.EASY, 
        relevant_paper= ['https://openalex.org/W4362515116'], 
    ) 

    # eq12= EvaluationQuery(
    #     id= 12, 
    #     query = 'what are the drawbacks to chatpgt usage?', 
    #     category=Categories.CONCEPT, # can also use .factual 
    #     difficulty = Difficulty.HARD, 
    #     relevant_paper= ['https://openalex.org/W4323655724'], 
    #     note= 'tests high concept understanding'
    # ) 

    # eq11= EvaluationQuery(
    #     id= 11, 
    #     query = 'which city banned large language models?', 
    #     category=Categories.FACT, # can also use .factual 
    #     difficulty = Difficulty.HARD, 
    #     relevant_paper= ['https://openalex.org/W4323655724'], 
    #     note= 'same as 10, but wht using differnt unused term - tests conceptual understanding  '
    # ) 


    # eq10= EvaluationQuery(
    #     id= 10, 
    #     query = 'which city banned chatgpt?', 
    #     category=Categories.FACT, # can also use .factual 
    #     difficulty = Difficulty.EASY, 
    #     relevant_paper= ['https://openalex.org/W4323655724'], 
    # ) 

    # eq9= EvaluationQuery(
    #     id= 9, 
    #     query = 'how do you deal with copyright issues?', 
    #     category=Categories.CONCEPT, # can also use .factual 
    #     difficulty = Difficulty.EASY, 
    #     relevant_paper= ['https://openalex.org/W4323655724'], 
    # ) 

    # eq8= EvaluationQuery(
    #     id= 7, 
    #     query = 'how does a learner use llms differently than teachers?', 
    #     category=Categories.COMPARE, # can also use .factual 
    #     difficulty = Difficulty.HARD, 
    #     relevant_paper= ['https://openalex.org/W4323655724'], 
    #     note= 'similar to 7, but uses term: llms, which isnt directly used in text ' 
    # ) 

    # eq7= EvaluationQuery(
    #     id= 7, 
    #     query = 'how does a learner use large language models differently than teachers?', 
    #     category=Categories.COMPARE, # can also use .factual 
    #     difficulty = Difficulty.MEDIUM, 
    #     relevant_paper= ['https://openalex.org/W4323655724'], 
    # ) 
    
    # eq6= EvaluationQuery(
    #     id= 6, 
    #     query = 'what can large language models be used for?', 
    #     category=Categories.CONCEPT, # can also use .factual 
    #     difficulty = Difficulty.EASY, 
    #     relevant_paper= ['https://openalex.org/W4323655724'], 
    # ) 
    
    # eq5= EvaluationQuery(
    #     id= 5, 
    #     query = 'which company made chatgpt?', 
    #     category=Categories.FACT, # can also use .factual 
    #     difficulty = Difficulty.MEDIUM, 
    #     relevant_paper= ['https://openalex.org/W4319662928'], 
    # ) 
    
    # eq4= EvaluationQuery(
    #     id= 4, 
    #     query = 'where was chatgpt made?', 
    #     category=Categories.FACT, # can also use .factual 
    #     difficulty = Difficulty.HARD, 
    #     relevant_paper= ['https://openalex.org/W4319662928'], 
    # )  
    
    # eq3= EvaluationQuery(
    #     id= 3, 
    #     query = 'how were questions formatted?', 
    #     category=Categories.FACT, # can also use .factual 
    #     difficulty = Difficulty.HARD, 
    #     relevant_paper= ['https://openalex.org/W4319662928'], 
    #     )  

    # eq2= EvaluationQuery(
    #     id= 2, 
    #     query = 'where can chatgpt be used?', 
    #     category=Categories.CONCEPT, # can also use .factual 
    #     difficulty = Difficulty.MEDIUM, 
    #     relevant_paper= ['https://openalex.org/W4319662928'], 
    # )   

    # eq1= EvaluationQuery(
    #     id= 1, 
    #     query = 'how does chatgpt compare with pubmedgpt?', 
    #     category=Categories.COMPARE, # can also use .factual 
    #     difficulty = Difficulty.EASY, 
    #     relevant_paper= ['https://openalex.org/W4319662928'], 
    #     # relevant_chunks=[] # have to incorporate baseline and section aware, check right paper id first 
    # )   