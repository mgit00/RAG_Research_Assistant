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

    # relevant_paper: list[str] = Field(default_factory=list )
    # relevant_chunks: list[str] = Field(default_factory= list) # field is good practice, especially for basesettings
    # want to use as dict key, so use tuples rather than lists 
    relevant_paper: tuple[str, ... ]
    relevant_chunks: tuple[str, ...] = tuple([])

    note: str| None = None 

    model_config = {"frozen": True} # allows dict to use this class object as key, cannot modify after init of class 
    

class EvaluationQueries(BaseModel): 
    def load_queries(self) -> list[EvaluationQuery]: 
        return self.queries

    queries: list[EvaluationQuery] = [
        # =========================================================
        # Active Retrieval Augmented Generation
        # =========================================================
        EvaluationQuery(
            id=1,
            query="What problem does Active Retrieval Augmented Generation aim to solve?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W4389519118"]),
            note="Identify the research motivation and the limitations of conventional retrieval-augmented generation."
        ),
        EvaluationQuery(
            id=2,
            query="How does active retrieval determine when additional external information should be retrieved during generation?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4389519118"]),
            note="Explain the retrieval decision process and its relationship to ongoing generation."
        ),
        EvaluationQuery(
            id=3,
            query="How does active retrieval differ from retrieving a fixed set of documents before generating an answer?",
            category=Categories.COMPARE,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4389519118"]),
            note="Compare retrieval timing, adaptability, and the interaction between retrieval and generation."
        ),
        EvaluationQuery(
            id=4,
            query="Under what circumstances can repeated retrieval improve answer quality, and what trade-offs can it introduce?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4389519118",
                "https://openalex.org/W4402670290"
            ]),
            note="Synthesize the potential benefits and costs of adaptive retrieval, grounding claims in the papers."
        ),

        # =========================================================
        # Benchmarking Retrieval-Augmented Generation for Medicine
        # =========================================================
        EvaluationQuery(
            id=5,
            query="What datasets, tasks, and evaluation metrics are used to benchmark retrieval-augmented generation for medicine?",
            category=Categories.FACT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4402670290"]),
            note="Extract the specific datasets, benchmark tasks, and metrics reported in the paper."
        ),
        EvaluationQuery(
            id=6,
            query="Why does evaluating medical RAG require attention to factual correctness, evidence quality, and domain-specific knowledge?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4402670290"]),
            note="Explain the importance of reliable evidence and medical-domain evaluation."
        ),
        EvaluationQuery(
            id=7,
            query="How does the evaluation of medical RAG systems differ from the evaluation of general-purpose RAG systems?",
            category=Categories.COMPARE,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4402670290",
                "https://openalex.org/W4389519118"
            ]),
            note="Compare domain-specific evaluation requirements with general retrieval and generation considerations."
        ),
        EvaluationQuery(
            id=8,
            query="Why might a medical RAG system generate an incorrect answer even when its retriever returns relevant documents?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4402670290",
                "https://openalex.org/W4389519118"
            ]),
            note="Analyze potential failures in evidence interpretation, context use, and answer generation."
        ),

        # =========================================================
        # A Survey of Large Language Models
        # =========================================================
        EvaluationQuery(
            id=9,
            query="What are the principal architectural and training approaches used to develop large language models?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W4362515116"]),
            note="Retrieve the architectures, training stages, and methods discussed in the survey."
        ),
        EvaluationQuery(
            id=10,
            query="Why does scaling model parameters and training data not automatically guarantee reliable language model outputs?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4362515116"]),
            note="Explain limitations associated with knowledge, reasoning, and reliability."
        ),
        EvaluationQuery(
            id=11,
            query="How do pre-training and instruction fine-tuning differ in their objectives and contributions to LLM behavior?",
            category=Categories.COMPARE,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4362515116"]),
            note="Compare the purposes and effects of different training stages."
        ),
        EvaluationQuery(
            id=12,
            query="How can retrieval augmentation address limitations of knowledge stored in language model parameters, and what limitations remain?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4362515116",
                "https://openalex.org/W4389519118"
            ]),
            note="Synthesize parametric knowledge limitations and retrieval-based approaches to external knowledge access."
        ),

        # =========================================================
        # A Survey on Evaluation of Large Language Models
        # =========================================================
        EvaluationQuery(
            id=13,
            query="What major categories of evaluation methods and benchmarks for large language models are discussed in the survey?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W4391136507"]),
            note="Identify the evaluation categories, benchmark types, and capabilities assessed."
        ),
        EvaluationQuery(
            id=14,
            query="Why is it difficult to design a benchmark that comprehensively measures the capabilities of an LLM?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4391136507"]),
            note="Explain challenges involving task diversity, benchmark validity, and evolving model capabilities."
        ),
        EvaluationQuery(
            id=15,
            query="How do automated LLM evaluation methods differ from human evaluation in terms of scalability, reliability, and judgment quality?",
            category=Categories.COMPARE,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple(["https://openalex.org/W4391136507"]),
            note="Compare evaluator types and the strengths and limitations described in the survey."
        ),
        EvaluationQuery(
            id=16,
            query="How should LLM evaluation account for data contamination, benchmark saturation, and differences between test performance and real-world usefulness?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4391136507",
                "https://openalex.org/W4362515116"
            ]),
            note="Synthesize threats to evaluation validity and their implications for interpreting model performance."
        ),

        # =========================================================
        # Swin Transformer
        # =========================================================
        EvaluationQuery(
            id=17,
            query="What are the main architectural components of the Swin Transformer?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W3138516171"]),
            note="Identify the hierarchical architecture, window-based attention, and shifted-window mechanism."
        ),
        EvaluationQuery(
            id=18,
            query="Why does the Swin Transformer use shifted windows rather than restricting attention to fixed, non-overlapping windows?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W3138516171"]),
            note="Explain how shifted windows enable information exchange across neighboring windows."
        ),
        EvaluationQuery(
            id=19,
            query="How does the Swin Transformer's hierarchical representation differ from the global self-attention approach used in a standard Vision Transformer?",
            category=Categories.COMPARE,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple(["https://openalex.org/W3138516171"]),
            note="Compare multiscale feature construction, attention scope, and computational considerations."
        ),
        EvaluationQuery(
            id=20,
            query="How do window-based attention and hierarchical feature maps help make transformer architectures practical for vision tasks?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W3138516171"]),
            note="Explain the relationship between attention complexity, feature hierarchy, and visual recognition."
        ),

        # =========================================================
        # MTEB: Massive Text Embedding Benchmark
        # =========================================================
        EvaluationQuery(
            id=21,
            query="What is the purpose of MTEB, and which types of text embedding tasks does it evaluate?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W4386576685"]),
            note="Retrieve the benchmark's purpose, task categories, and evaluation scope."
        ),
        EvaluationQuery(
            id=22,
            query="Why can a text embedding model perform well on semantic similarity while performing poorly on retrieval or clustering?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4386576685"]),
            note="Explain task-specific performance and why one metric may not represent general embedding quality."
        ),
        EvaluationQuery(
            id=23,
            query="How does evaluating embeddings across multiple task categories differ from evaluating them on a single retrieval benchmark?",
            category=Categories.COMPARE,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4386576685"]),
            note="Compare broad benchmark coverage with task-specific assessment."
        ),
        EvaluationQuery(
            id=24,
            query="How should MTEB results be interpreted when selecting an embedding model for a particular RAG application?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4386576685",
                "https://openalex.org/W4389519118"
            ]),
            note="Connect embedding benchmark results with the needs of a specific retrieval pipeline."
        ),

        # =========================================================
        # Spherical Text Embedding
        # =========================================================
        EvaluationQuery(
            id=25,
            query="What is the central idea behind spherical text embedding?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W2971324494"]),
            note="Retrieve the proposed representation and its key geometric assumptions."
        ),
        EvaluationQuery(
            id=26,
            query="Why can the geometric distribution of text embeddings influence similarity comparisons and retrieval outcomes?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W2971324494"]),
            note="Explain how embedding geometry relates to similarity measurement."
        ),
        EvaluationQuery(
            id=27,
            query="How does spherical text embedding differ from conventional text embedding approaches in its treatment of representation geometry?",
            category=Categories.COMPARE,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple(["https://openalex.org/W2971324494"]),
            note="Compare geometric assumptions, similarity structure, and the implications described by the authors."
        ),

        # =========================================================
        # Vector Databases
        # =========================================================
        EvaluationQuery(
            id=28,
            query="What is a vector database, and what core operations does it support?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple([
                "https://openalex.org/W4402548504",
                "https://openalex.org/W4400641571"
            ]),
            note="Identify the purpose, data representation, and principal operations of vector databases."
        ),
        EvaluationQuery(
            id=29,
            query="Why are approximate nearest-neighbor search and specialized vector indexes important for large-scale retrieval?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple([
                "https://openalex.org/W4402548504",
                "https://openalex.org/W4400641571"
            ]),
            note="Explain the trade-offs between search efficiency, scalability, and retrieval accuracy."
        ),
        EvaluationQuery(
            id=30,
            query="How do vector database systems differ in their indexing methods, query processing, and scalability strategies?",
            category=Categories.COMPARE,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4402548504",
                "https://openalex.org/W4400641571"
            ]),
            note="Synthesize system design differences discussed in the overview and management-system survey."
        ),
        EvaluationQuery(
            id=31,
            query="How do embedding model choice, similarity metrics, and vector index configuration interact to affect RAG retrieval quality?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4402548504",
                "https://openalex.org/W4400641571",
                "https://openalex.org/W4386576685",
                "https://openalex.org/W2971324494"
            ]),
            note="Integrate evidence about embedding quality, representation geometry, and database retrieval configuration."
        ),

        # =========================================================
        # LLM Agents for Education: Advances and Applications
        # =========================================================
        EvaluationQuery(
            id=32,
            query="What educational applications and capabilities of LLM agents are discussed in the survey?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W4416033994"]),
            note="Identify the educational use cases, agent roles, and capabilities described in the paper."
        ),
        EvaluationQuery(
            id=33,
            query="Why can LLM agents support more interactive educational experiences than systems that only generate static responses?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4416033994"]),
            note="Explain how interaction, adaptation, and task-oriented behavior may support learning."
        ),
        EvaluationQuery(
            id=34,
            query="How do tutoring-oriented LLM agents differ from agents designed to support educational administration or content creation?",
            category=Categories.COMPARE,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4416033994"]),
            note="Compare educational roles, intended users, and task requirements described in the survey."
        ),
        EvaluationQuery(
            id=35,
            query="What challenges arise when evaluating the effectiveness, reliability, and safety of LLM agents in educational settings?",
            category=Categories.FACT,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple(["https://openalex.org/W4416033994"]),
            note="Retrieve the evaluation challenges and limitations identified in the paper."
        ),

        # =========================================================
        # ExpeL: LLM Agents Are Experiential Learners
        # =========================================================
        EvaluationQuery(
            id=36,
            query="What is the central approach used by ExpeL to help LLM agents learn from experience?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W4393160747"]),
            note="Identify the proposed learning approach and its main components."
        ),
        EvaluationQuery(
            id=37,
            query="Why can retaining and reusing information from previous tasks improve an LLM agent's future performance?",
            category=Categories.CONCEPT,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4393160747"]),
            note="Explain how accumulated experience can inform subsequent decisions and actions."
        ),
        EvaluationQuery(
            id=38,
            query="How does experiential learning in ExpeL differ from relying only on a fixed pretrained language model?",
            category=Categories.COMPARE,
            difficulty=Difficulty.MEDIUM,
            relevant_paper=tuple(["https://openalex.org/W4393160747"]),
            note="Compare experience-based adaptation with behavior determined by pretrained parameters alone."
        ),

        # =========================================================
        # InspectorRAGet: An Introspection Platform for RAG Evaluation
        # =========================================================
        EvaluationQuery(
            id=39,
            query="What functionality does InspectorRAGet provide for inspecting and evaluating RAG systems?",
            category=Categories.FACT,
            difficulty=Difficulty.EASY,
            relevant_paper=tuple(["https://openalex.org/W4396243791"]),
            note="Identify the platform's main features and intended evaluation workflow."
        ),
        EvaluationQuery(
            id=40,
            query="How can introspection into individual RAG pipeline stages help diagnose errors that an end-to-end answer score cannot explain?",
            category=Categories.COMPARE,
            difficulty=Difficulty.HARD,
            relevant_paper=tuple([
                "https://openalex.org/W4396243791",
                "https://openalex.org/W4389519118",
                "https://openalex.org/W4402670290"
            ]),
            note="Compare pipeline-level diagnosis with final-answer evaluation, connecting retrieval behavior to downstream answer quality."
        ),
    ]












































    
# class EvaluationQueries(BaseModel): 
#     # option 1 
#     queries: list[EvaluationQuery] = [
#         # =========================================================
#         # Antarctic Ozone
#         # =========================================================

#         EvaluationQuery(
#         id=1,
#         query="What mechanism is proposed to explain the depletion of Antarctic ozone?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=["https://openalex.org/W1966269167"],
#         note="Retrieve the proposed ozone depletion mechanism."
#         ),

#         EvaluationQuery(
#         id=2,
#         query="Why are polar stratospheric conditions important for Antarctic ozone depletion?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W1966269167"],
#         note="Explain why Antarctic conditions enable severe ozone loss."
#         ),

#         EvaluationQuery(
#         id=3,
#         query="How does the explanation for Antarctic ozone depletion differ from ordinary atmospheric ozone variation?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=["https://openalex.org/W1966269167"],
#         note="Compare seasonal variability with chemically driven depletion."
#         ),

#         EvaluationQuery(
#         id=4,
#         query="What measurements are used by the Ozone Monitoring Instrument to retrieve ozone profiles?",
#         category=Categories.FACT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2128346119"],
#         note="Identify the measurement approach used for ozone profile retrieval."
#         ),

#         EvaluationQuery(
#         id=5,
#         query="Why is retrieving vertical ozone profiles more informative than measuring only total column ozone?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2128346119"],
#         note="Explain the value of altitude-resolved ozone measurements."
#         ),

#         EvaluationQuery(
#         id=6,
#         query="How does satellite-based ozone profile retrieval complement studies of Antarctic ozone depletion?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W2128346119",
#         "https://openalex.org/W1966269167"
#         ],
#         note="Compare observational techniques with depletion studies."
#         ),

#         EvaluationQuery(
#         id=7,
#         query="What cardiovascular effects are associated with ozone exposure?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=["https://openalex.org/W2136247506"],
#         note="Retrieve reported cardiovascular outcomes."
#         ),

#         EvaluationQuery(
#         id=8,
#         query="Why can ozone affect the cardiovascular system even though it is primarily an air pollutant?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2136247506"],
#         note="Explain biological mechanisms connecting ozone exposure and cardiovascular injury."
#         ),

#         EvaluationQuery(
#         id=9,
#         query="How does atmospheric ozone depletion differ from ground-level ozone health effects?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W2136247506"
#         ],
#         note="Compare stratospheric ozone loss with tropospheric ozone exposure."
#         ),

#         EvaluationQuery(
#         id=10,
#         query="Why is distinguishing between stratospheric ozone and ground-level ozone important when interpreting ozone research?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W2136247506"
#         ],
#         note="Differentiate environmental protection and human health perspectives."
#         ),

#         # =========================================================
#         # Deforestation
#         # =========================================================

#         EvaluationQuery(
#         id=11,
#         query="How does mining contribute to deforestation in the Brazilian Amazon?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=["https://openalex.org/W2760911225"],
#         note="Identify direct and indirect drivers linked to mining."
#         ),

#         EvaluationQuery(
#         id=12,
#         query="Why can mining activities increase forest loss beyond the immediate mine footprint?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2760911225"],
#         note="Explain indirect mechanisms such as roads and settlement expansion."
#         ),

#         EvaluationQuery(
#         id=13,
#         query="How do direct and indirect mining impacts on deforestation differ?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2760911225"],
#         note="Compare immediate land clearing with secondary impacts."
#         ),

#         EvaluationQuery(
#         id=14,
#         query="What relationship does the paper identify between the real exchange rate and deforestation?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=["https://openalex.org/W2031610896"],
#         note="Retrieve the reported economic relationship."
#         ),

#         EvaluationQuery(
#         id=15,
#         query="Why might changes in the real exchange rate influence land-use decisions that affect forests?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.HARD,
#         relevant_paper=["https://openalex.org/W2031610896"],
#         note="Explain economic incentives affecting deforestation."
#         ),

#         EvaluationQuery(
#         id=16,
#         query="How does the exchange-rate explanation for deforestation differ from the mining-driven explanation?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W2031610896",
#         "https://openalex.org/W2760911225"
#         ],
#         note="Compare macroeconomic and industrial drivers."
#         ),

#         EvaluationQuery(
#         id=17,
#         query="What evidence suggests that mining can create cascading environmental impacts in the Amazon?",
#         category=Categories.FACT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2760911225"],
#         note="Retrieve evidence supporting cascading impacts."
#         ),

#         EvaluationQuery(
#         id=18,
#         query="Why are economic drivers important to understanding long-term deforestation trends?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2031610896"],
#         note="Explain the role of economic incentives."
#         ),

#         EvaluationQuery(
#         id=19,
#         query="How do localized industrial activities and national economic conditions interact in influencing forest loss?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W2760911225",
#         "https://openalex.org/W2031610896"
#         ],
#         note="Compare local and national drivers of deforestation."
#         ),

#         EvaluationQuery(
#         id=20,
#         query="What policy implications emerge from studies linking mining and economic conditions to deforestation?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W2760911225",
#         "https://openalex.org/W2031610896"
#         ],
#         note="Synthesize policy implications across both papers."
#         ),

#         # =========================================================
#         # Reforestation
#         # =========================================================

#         EvaluationQuery(
#         id=21,
#         query="What challenges does the United States reforestation pipeline face?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=["https://openalex.org/W3128049652"],
#         note="Identify the principal pipeline challenges."
#         ),

#         EvaluationQuery(
#         id=22,
#         query="Why is producing sufficient tree seedlings an important bottleneck for reforestation?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W3128049652"],
#         note="Explain nursery and seedling supply constraints."
#         ),

#         EvaluationQuery(
#         id=23,
#         query="How do logistical challenges differ from ecological challenges in reforestation efforts?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W3128049652"],
#         note="Compare implementation and ecological considerations."
#         ),

#         EvaluationQuery(
#         id=24,
#         query="What opportunities for biodiversity improvement are identified under the world's largest reforestation programme?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=["https://openalex.org/W2513775986"],
#         note="Retrieve identified biodiversity opportunities."
#         ),

#         EvaluationQuery(
#         id=25,
#         query="Why can reforestation increase biodiversity under certain management approaches?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2513775986"],
#         note="Explain management practices that improve biodiversity outcomes."
#         ),

#         EvaluationQuery(
#         id=26,
#         query="How do biodiversity-focused reforestation goals differ from carbon-focused reforestation goals?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W2513775986",
#         "https://openalex.org/W2859995346"
#         ],
#         note="Compare ecological and climate objectives."
#         ),

#         EvaluationQuery(
#         id=27,
#         query="What role does reforestation play in carbon sequestration?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=["https://openalex.org/W2859995346"],
#         note="Retrieve the paper's description of carbon sequestration."
#         ),

#         EvaluationQuery(
#         id=28,
#         query="Why can reforestation contribute to climate-change mitigation through carbon storage?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=["https://openalex.org/W2859995346"],
#         note="Explain how forests accumulate and store carbon."
#         ),

#         EvaluationQuery(
#         id=29,
#         query="How does the paper distinguish short-term and long-term carbon sequestration benefits of reforestation?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=["https://openalex.org/W2859995346"],
#         note="Compare temporal aspects of carbon storage."
#         ),

#         EvaluationQuery(
#         id=30,
#         query="What factors determine the effectiveness of reforestation as a climate strategy?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.HARD,
#         relevant_paper=["https://openalex.org/W2859995346"],
#         note="Synthesize factors affecting long-term sequestration."
#         ),

#         # =========================================================
#         # Cross-paper synthesis
#         # =========================================================

#         EvaluationQuery(
#         id=31,
#         query="How do satellite observations support environmental monitoring across ozone-related studies?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W2128346119",
#         "https://openalex.org/W1966269167"
#         ],
#         note="Compare monitoring methods across ozone studies."
#         ),

#         EvaluationQuery(
#         id=32,
#         query="What types of evidence are used to establish environmental change in the ozone papers?",
#         category=Categories.FACT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W2128346119"
#         ],
#         note="Identify observational evidence used across ozone research."
#         ),

#         EvaluationQuery(
#         id=33,
#         query="Why are observational measurements essential for validating environmental hypotheses?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W2128346119",
#         "https://openalex.org/W2760911225"
#         ],
#         note="Explain the role of empirical observations."
#         ),

#         EvaluationQuery(
#         id=34,
#         query="How do remote sensing approaches differ from field-based environmental observations?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W2128346119",
#         "https://openalex.org/W2760911225"
#         ],
#         note="Compare satellite observations with land-based measurements."
#         ),

#         EvaluationQuery(
#         id=35,
#         query="What environmental problems addressed by these papers involve human-driven change?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W2760911225",
#         "https://openalex.org/W2859995346"
#         ],
#         note="Identify anthropogenic environmental issues."
#         ),

#         EvaluationQuery(
#         id=36,
#         query="Why do environmental interventions often require balancing ecological and societal priorities?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W3128049652",
#         "https://openalex.org/W2513775986",
#         "https://openalex.org/W2859995346"
#         ],
#         note="Explain trade-offs between implementation and environmental outcomes."
#         ),

#         EvaluationQuery(
#         id=37,
#         query="How do mitigation strategies for ozone depletion differ from mitigation strategies for deforestation?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W2760911225"
#         ],
#         note="Compare atmospheric protection with land-use management."
#         ),

#         EvaluationQuery(
#         id=38,
#         query="How do prevention-focused environmental policies differ from restoration-focused policies?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W3128049652",
#         "https://openalex.org/W2859995346"
#         ],
#         note="Compare preventing environmental damage with restoring ecosystems."
#         ),

#         EvaluationQuery(
#         id=39,
#         query="Why can successful environmental management require integrating scientific monitoring with policy implementation?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W2128346119",
#         "https://openalex.org/W3128049652"
#         ],
#         note="Synthesize evidence connecting science and policy."
#         ),

#         EvaluationQuery(
#         id=40,
#         query="How do the ozone, deforestation, and reforestation papers collectively illustrate different stages of environmental management?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W1966269167",
#         "https://openalex.org/W2760911225",
#         "https://openalex.org/W3128049652",
#         "https://openalex.org/W2859995346"
#         ],
#         note="Compare detection, impact assessment, mitigation, and restoration across the corpus."
#         ),
#         ]

#     def load_queries(self) -> list[EvaluationQuery]: 
#         return self.queries






# class EvaluationQueries: 
#     queries =  [
#         # ---------------------------------------------------------
#         # RAG evaluation and benchmarking
#         # ---------------------------------------------------------
#         EvaluationQuery(
#         id=1,
#         query="What evaluation benchmarks are used to assess retrieval-augmented generation systems?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4393147129",
#         "https://openalex.org/W4402670290",
#         ],
#         note="Identify benchmarks explicitly discussed in the cited papers.",
#         ),
#         EvaluationQuery(
#         id=2,
#         query="Why can active retrieval improve the quality of answers generated by a retrieval-augmented language model?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W4389519118",
#         ],
#         note="Explain the motivation for retrieving information dynamically during generation.",
#         ),
#         EvaluationQuery(
#         id=3,
#         query="How do different evaluation approaches for RAG systems measure retrieval quality and answer generation quality?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4393147129",
#         "https://openalex.org/W4412377073",
#         ],
#         note="Compare evaluation targets, metrics, and methodologies.",
#         ),
#         EvaluationQuery(
#         id=4,
#         query="What are the main components of the MTEB benchmark, and what tasks does it evaluate?",
#         category=Categories.FACT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W4386576685",
#         ],
#         note="Retrieve benchmark tasks and evaluation coverage.",
#         ),
#         EvaluationQuery(
#         id=5,
#         query="How can embedding quality and vector database design influence the effectiveness of a RAG pipeline?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W4386576685",
#         "https://openalex.org/W4402548504",
#         "https://openalex.org/W4400641571",
#         "https://openalex.org/W4402672004",
#         ],
#         note="Synthesize evidence about embedding representations and retrieval infrastructure.",
#         ),
#         EvaluationQuery(
#         id=6,
#         query="How does the RAT unified Bayesian model approach RAG evaluation differently from general benchmark-based evaluation methods?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W7204246190",
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4393147129",
#         ],
#         note="Compare Bayesian evaluation with benchmark-driven approaches.",
#         ),
#         EvaluationQuery(
#         id=7,
#         query="What are the principal evaluation dimensions used to assess a RAG system?",
#         category=Categories.FACT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4412377073",
#         ],
#         note="Identify the evaluation dimensions explicitly defined in the papers.",
#         ),
#         EvaluationQuery(
#         id=8,
#         query="Why is evaluating a complete RAG pipeline more complex than evaluating a standalone language model?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4391136507",
#         ],
#         note="Explain interactions between retrieval, context construction, and generation.",
#         ),
#         EvaluationQuery(
#         id=9,
#         query="How does evaluating retrieval relevance differ from evaluating the faithfulness of a generated answer?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4412377073",
#         ],
#         note="Distinguish retrieval-stage relevance from generation-stage grounding.",
#         ),
#         EvaluationQuery(
#         id=10,
#         query="What limitations of existing RAG benchmarks are identified in the evaluation survey?",
#         category=Categories.FACT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4393147129",
#         ],
#         note="Retrieve the specific limitations discussed by the authors.",
#         ),
#         EvaluationQuery(
#         id=11,
#         query="Why can a high retrieval score fail to guarantee a correct final answer in a RAG system?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4393147129",
#         ],
#         note="Explain why retrieval success and generation correctness are distinct.",
#         ),
#         EvaluationQuery(
#         id=12,
#         query="How do automated evaluation methods compare with human judgments when assessing RAG outputs?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4412377073",
#         "https://openalex.org/W4391136507",
#         ],
#         note="Synthesize reported advantages, limitations, and evaluation trade-offs.",
#         ),
#         EvaluationQuery(
#         id=13,
#         query="What role do reference answers and ground-truth contexts play in RAG evaluation?",
#         category=Categories.FACT,
#         difficulty=Difficulty.MEDIUM,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4393147129",
#         ],
#         note="Identify the supervision signals required by evaluation approaches.",
#         ),
#         EvaluationQuery(
#         id=14,
#         query="Why is faithfulness an important metric for evaluating retrieval-augmented generation?",
#         category=Categories.CONCEPT,
#         difficulty=Difficulty.EASY,
#         relevant_paper=[
#         "https://openalex.org/W4406771321",
#         "https://openalex.org/W4412377073",
#         ],
#         note="Explain how faithfulness relates to evidence-grounded generation.",
#         ),
#         EvaluationQuery(
#         id=15,
#         query="How do end-to-end RAG benchmarks differ from evaluations that isolate individual pipeline components?",
#         category=Categories.COMPARE,
#         difficulty=Difficulty.HARD,
#         relevant_paper=[
#         "https://openalex.org/W4393147129",
#         "https://openalex.org/W4406771321",
#         ],
#         note="Compare system-level evaluation with component-level diagnosis.",
#         ),

#         # ---------------------------------------------------------
#         # Active retrieval and medical RAG
#         # ---------------------------------------------------------
#         EvaluationQuery(
#             id=16,
#             query="What problem does Active Retrieval Augmented Generation aim to address?",
#             category=Categories.FACT,
#             difficulty=Difficulty.EASY,
#             relevant_paper=[
#                 "https://openalex.org/W4389519118",
#             ],
#             note="Retrieve the research motivation and problem statement.",
#         ),
#         EvaluationQuery(
#             id=17,
#             query="Why might retrieving information repeatedly during generation be more effective than retrieving only once?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4389519118",
#             ],
#             note="Explain adaptive retrieval in relation to evolving generation needs.",
#         ),
#         EvaluationQuery(
#             id=18,
#             query="How does active retrieval differ from a conventional retrieve-then-generate approach?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4389519118",
#                 "https://openalex.org/W4362515116",
#             ],
#             note="Compare retrieval timing and the interaction between retrieval and generation.",
#         ),
#         EvaluationQuery(
#             id=19,
#             query="What datasets and evaluation tasks are used to benchmark retrieval-augmented generation for medicine?",
#             category=Categories.FACT,
#             difficulty=Difficulty.EASY,
#             relevant_paper=[
#                 "https://openalex.org/W4402670290",
#             ],
#             note="Extract named datasets, tasks, and evaluation settings from the medical benchmark.",
#         ),
#         EvaluationQuery(
#             id=20,
#             query="Why does medical RAG require careful evaluation of factual correctness and evidence grounding?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4402670290",
#                 "https://openalex.org/W4406771321",
#             ],
#             note="Connect domain-specific risks with RAG evaluation requirements.",
#         ),
#         EvaluationQuery(
#             id=21,
#             query="How do medical-domain RAG benchmarks differ from general-purpose RAG benchmarks in their evaluation objectives?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4402670290",
#                 "https://openalex.org/W4393147129",
#             ],
#             note="Compare domain-specific and general-purpose evaluation requirements.",
#         ),

#         # ---------------------------------------------------------
#         # LLM evaluation and hallucinations
#         # ---------------------------------------------------------
#         EvaluationQuery(
#             id=22,
#             query="What capabilities and limitations of large language models are described in the LLM surveys?",
#             category=Categories.FACT,
#             difficulty=Difficulty.EASY,
#             relevant_paper=[
#                 "https://openalex.org/W4362515116",
#                 "https://openalex.org/W4411403346",
#                 "https://openalex.org/W4391766565",
#             ],
#             note="Summarize explicitly documented LLM capabilities and limitations.",
#         ),
#         EvaluationQuery(
#             id=23,
#             query="Why can language models produce plausible but factually incorrect answers?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4362515116",
#                 "https://openalex.org/W4391766565",
#                 "https://openalex.org/W4389519118",
#             ],
#             note="Explain limitations of learned knowledge and unsupported generation.",
#         ),
#         EvaluationQuery(
#             id=24,
#             query="How do evaluation methods for general-purpose LLMs differ from methods designed specifically for RAG systems?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4391136507",
#                 "https://openalex.org/W4406771321",
#                 "https://openalex.org/W4393147129",
#             ],
#             note="Compare general model capabilities with retrieval-specific and grounding metrics.",
#         ),
#         EvaluationQuery(
#             id=25,
#             query="What evaluation dimensions and benchmark categories are discussed in the survey on LLM evaluation?",
#             category=Categories.FACT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4391136507",
#             ],
#             note="Identify evaluation dimensions and benchmark groupings in the survey.",
#         ),
#         EvaluationQuery(
#             id=26,
#             query="Why is it difficult to create a single benchmark that comprehensively measures LLM capabilities?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4391136507",
#                 "https://openalex.org/W4362515116",
#             ],
#             note="Synthesize challenges involving task diversity, evaluation validity, and model behavior.",
#         ),
#         EvaluationQuery(
#             id=27,
#             query="How do capability-based LLM benchmarks differ from application-specific benchmarks?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4391136507",
#                 "https://openalex.org/W4411403346",
#             ],
#             note="Compare broad capability measurement with domain- or task-specific assessment.",
#         ),

#         # ---------------------------------------------------------
#         # Embeddings and semantic retrieval
#         # ---------------------------------------------------------
#         EvaluationQuery(
#             id=28,
#             query="What is the purpose of the Massive Text Embedding Benchmark (MTEB)?",
#             category=Categories.FACT,
#             difficulty=Difficulty.EASY,
#             relevant_paper=[
#                 "https://openalex.org/W4386576685",
#             ],
#             note="Retrieve the benchmark's stated purpose and scope.",
#         ),
#         EvaluationQuery(
#             id=29,
#             query="Why are text embeddings useful for semantic search and information retrieval?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.EASY,
#             relevant_paper=[
#                 "https://openalex.org/W4386576685",
#                 "https://openalex.org/W2971324494",
#             ],
#             note="Explain how vector representations support semantic similarity.",
#         ),
#         EvaluationQuery(
#             id=30,
#             query="How does spherical text embedding differ from conventional embedding representations?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W2971324494",
#             ],
#             note="Retrieve the paper's representation assumptions and comparison points.",
#         ),
#         EvaluationQuery(
#             id=31,
#             query="What kinds of information about source text can be revealed by text embeddings?",
#             category=Categories.FACT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4389520346",
#             ],
#             note="Identify information leakage findings and attack settings discussed in the paper.",
#         ),
#         EvaluationQuery(
#             id=32,
#             query="Why can text embeddings introduce privacy risks even when the original text is not directly stored?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4389520346",
#                 "https://openalex.org/W2971324494",
#             ],
#             note="Explain how embedding representations may preserve recoverable semantic or textual information.",
#         ),
#         EvaluationQuery(
#             id=33,
#             query="How does improving text embeddings with large language models differ from evaluating embeddings across a broad benchmark suite?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4402672004",
#                 "https://openalex.org/W4386576685",
#             ],
#             note="Compare embedding-improvement techniques with benchmark-based assessment.",
#         ),

#         # ---------------------------------------------------------
#         # Vector databases and retrieval infrastructure
#         # ---------------------------------------------------------
#         EvaluationQuery(
#             id=34,
#             query="What is a vector database, and what type of data does it store and retrieve?",
#             category=Categories.FACT,
#             difficulty=Difficulty.EASY,
#             relevant_paper=[
#                 "https://openalex.org/W4402548504",
#                 "https://openalex.org/W4400641571",
#             ],
#             note="Retrieve definitions, stored representations, and core operations.",
#         ),
#         EvaluationQuery(
#             id=35,
#             query="Why are specialized vector database systems useful for large-scale similarity search?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4402548504",
#                 "https://openalex.org/W4400641571",
#             ],
#             note="Explain the role of indexing and efficient nearest-neighbor retrieval.",
#         ),
#         EvaluationQuery(
#             id=36,
#             query="How do vector database management systems differ in their indexing, querying, and scalability approaches?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4400641571",
#                 "https://openalex.org/W4402548504",
#             ],
#             note="Synthesize system-level differences described in the database surveys.",
#         ),
#         EvaluationQuery(
#             id=37,
#             query="What information-theoretic concepts are applied to vector databases in the cited paper?",
#             category=Categories.FACT,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W7112369938",
#             ],
#             note="Retrieve the specific concepts, formulations, and applications discussed.",
#         ),
#         EvaluationQuery(
#             id=38,
#             query="Why can the choice of similarity metric and index structure affect retrieval performance?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4402548504",
#                 "https://openalex.org/W4400641571",
#                 "https://openalex.org/W2971324494",
#             ],
#             note="Connect vector geometry, similarity computation, and retrieval behavior.",
#         ),

#         # ---------------------------------------------------------
#         # Transformers and vision transformer architectures
#         # ---------------------------------------------------------
#         EvaluationQuery(
#             id=39,
#             query="What are the main architectural components of the transformer model?",
#             category=Categories.FACT,
#             difficulty=Difficulty.EASY,
#             relevant_paper=[
#                 "https://openalex.org/W3171649327",
#             ],
#             note="Identify the main transformer components described in the survey.",
#         ),
#         EvaluationQuery(
#             id=40,
#             query="Why is self-attention important for modeling relationships between tokens?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W3171649327",
#                 "https://openalex.org/W4362515116",
#             ],
#             note="Explain attention-based contextual representation.",
#         ),
#         EvaluationQuery(
#             id=41,
#             query="How does the Swin Transformer use shifted windows to construct hierarchical visual representations?",
#             category=Categories.FACT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W3138516171",
#             ],
#             note="Retrieve the shifted-window mechanism and hierarchical design.",
#         ),
#         EvaluationQuery(
#             id=42,
#             query="How does CSWin Transformer differ from Swin Transformer in its attention mechanism?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4313007769",
#                 "https://openalex.org/W3138516171",
#                 "https://openalex.org/W4387338457",
#             ],
#             note="Compare cross-shaped stripe attention with shifted-window attention.",
#         ),
#         EvaluationQuery(
#             id=43,
#             query="Why have vision transformer architectures explored hybrid combinations of convolutional neural networks and transformers?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4387338457",
#                 "https://openalex.org/W3171649327",
#             ],
#             note="Synthesize motivations involving local visual features and global context.",
#         ),

#         # ---------------------------------------------------------
#         # LLM agents, agent memory, and experiential learning
#         # ---------------------------------------------------------
#         EvaluationQuery(
#             id=44,
#             query="What is the central idea behind ExpeL and its approach to learning from agent experience?",
#             category=Categories.FACT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4393160747",
#             ],
#             note="Retrieve the agent learning approach and its main components.",
#         ),
#         EvaluationQuery(
#             id=45,
#             query="Why can accumulated experience help an LLM agent improve its future decisions?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4393160747",
#                 "https://openalex.org/W4412877164",
#             ],
#             note="Explain how experience can inform later planning and action selection.",
#         ),
#         EvaluationQuery(
#             id=46,
#             query="What major evaluation dimensions and benchmarking challenges are discussed for LLM agents?",
#             category=Categories.FACT,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4412877164",
#             ],
#             note="Identify agent evaluation dimensions and benchmark challenges.",
#         ),
#         EvaluationQuery(
#             id=47,
#             query="How does planning in LLM agents differ from direct single-step response generation?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.MEDIUM,
#             relevant_paper=[
#                 "https://openalex.org/W4391620956",
#                 "https://openalex.org/W4412877164",
#             ],
#             note="Compare multi-step planning with direct response generation.",
#         ),
#         EvaluationQuery(
#             id=48,
#             query="Why can persistent memory in LLM agents create privacy risks?",
#             category=Categories.CONCEPT,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4412889952",
#                 "https://openalex.org/W4391620956",
#             ],
#             note="Explain risks arising from retaining, retrieving, and exposing sensitive information.",
#         ),
#         EvaluationQuery(
#             id=49,
#             query="How does crowdsourcing compare with expert-based evaluation for assessing RAG systems?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4412377073",
#                 "https://openalex.org/W4406771321",
#             ],
#             note="Compare evaluator expertise, scalability, reliability, and potential biases.",
#         ),
#         EvaluationQuery(
#             id=50,
#             query="How can introspection tools help diagnose errors in RAG pipelines, and how does this differ from evaluating only final answers?",
#             category=Categories.COMPARE,
#             difficulty=Difficulty.HARD,
#             relevant_paper=[
#                 "https://openalex.org/W4396243791",
#                 "https://openalex.org/W4411120577",
#                 "https://openalex.org/W4406771321",
#             ],
#             note="Compare pipeline-level error analysis with end-to-end output evaluation.",
#         ),

#         ]



#     def load_queries(self) -> list[EvaluationQuery]: 
#         return self.queries 



# #### these are the generated evaluation queries above. 
# # make the tokenized chunks now for ease



# # class EvaluationQueries: 
# #     # no need to create class instance to use it, loaded only 1 time
# #     # this means it is same across diff instances
# #     # allows mutability across all instances

# #     '''    
# #     these papers were retrieved with 5 responses to the 2 following prompts: 
# #         "retrieval augmented generation",
# #         "large language models",
# #     "paper_id": "https://openalex.org/W4319662928",
# #     "paper_id": "https://openalex.org/W4323655724",
# #     "paper_id": "https://openalex.org/W4362515116",
# #     "paper_id": "https://openalex.org/W4362515116",
# #     "paper_id": "https://openalex.org/W4389519118",
# #     "paper_id": "https://openalex.org/W4389984066",
# #     "paper_id": "https://openalex.org/W4393147129",
# #     "paper_id": "https://openalex.org/W4402670290",
# #     "paper_id": "https://openalex.org/W4411630045",

# #     # bad papers: 



# #     these are paper-level for now 
# #         this will allow me to better compare the baseline chunker vs section aware chunker 
# #         these chunking methods give different chunks, so the goal of evaluation is based on guessing the right paper 
# #             rather than different chunks of different chunking mechanisms  
# #     '''

# #     @classmethod
# #     def load_queries(cls) ->  list[EvaluationQuery]:
# #         # cls allows to access class var itself 
# #         res = []
# #         for name, object in vars(cls).items(): 
# #             if isinstance(object, EvaluationQuery): 
# #                 res.append(object) 
# #         return res 

    
# #     eq26= EvaluationQuery(
# #         id= 26, 
# #         query = 'how does multihop QA differ in performance to ASQA?', 
# #         category=Categories.COMPARE, # can also use .factual 
# #         difficulty = Difficulty.HARD, 
# #         relevant_paper= ['https://openalex.org/W4389519118'],
# #     )

# #     eq25= EvaluationQuery(
# #         id= 25, 
# #         query = 'what is open domain summerization?', 
# #         category=Categories.FACT, # can also use .factual 
# #         difficulty = Difficulty.EASY, 
# #         relevant_paper= ['https://openalex.org/W4389519118'],
# #     )

# #     eq24= EvaluationQuery(
# #         id= 24, 
# #         query = 'how do humans differ from LMs when creating content?', 
# #         category=Categories.COMPARE, # can also use .factual 
# #         difficulty = Difficulty.MEDIUM, 
# #         relevant_paper= ['https://openalex.org/W4389519118'],
# #         note= 'use the same term LM, but reverse the sentence/paragraph structure '
# #     )
    
# #     eq23= EvaluationQuery(
# #         id= 23, 
# #         query = 'what is flare?', 
# #         category=Categories.FACT, # can also use .factual 
# #         difficulty = Difficulty.EASY, 
# #         relevant_paper= ['https://openalex.org/W4389519118'],
# #     )

# #     eq22= EvaluationQuery(
# #         id= 22, 
# #         query = 'how do you improve LLMs answering medical questions?', 
# #         category=Categories.CONCEPT, # can also use .factual 
# #         difficulty = Difficulty.MEDIUM, 
# #         relevant_paper= ['https://openalex.org/W4384071683'],
# #     )

# #     eq21= EvaluationQuery(
# #         id= 21, 
# #         query = 'what is self consitency?', 
# #         category=Categories.FACT, # can also use .factual 
# #         difficulty = Difficulty.HARD, 
# #         relevant_paper= ['https://openalex.org/W4384071683'],
# #         note= 'there is not an explicit definition in the text, so this information has to be pieced together and inferred'
# #     )

# #     eq20= EvaluationQuery(
# #         id= 20, 
# #         query = 'explain the difference between pubmedgpt and flan-palm on the medQA?', 
# #         category=Categories.COMPARE, # can also use .factual 
# #         difficulty = Difficulty.EASY, 
# #         relevant_paper= ['https://openalex.org/W4384071683'],
# #     )

# #     eq19= EvaluationQuery(
# #         id= 19, 
# #         query = 'what are general practices of industrial level LLMs?', 
# #         category=Categories.CONCEPT, # can also use .factual 
# #         difficulty = Difficulty.HARD, 
# #         relevant_paper= ['https://openalex.org/W4362515116'],
# #     )

# #     eq18= EvaluationQuery(
# #         id= 18, 
# #         query = 'what is an attention sink?', 
# #         category=Categories.FACT, # can also use .factual 
# #         difficulty = Difficulty.EASY, 
# #         relevant_paper= ['https://openalex.org/W4362515116'],
# #     )

# #     eq17= EvaluationQuery(
# #         id= 17, 
# #         query = 'what is the difference between sparse attention and attention grouping?', 
# #         category=Categories.CONCEPT, # can also use .factual 
# #         difficulty = Difficulty.HARD, 
# #         relevant_paper= ['https://openalex.org/W4362515116'],
# #     )

# #     eq16= EvaluationQuery(
# #         id= 16, 
# #         query = 'what are the data preprocessing steps?', 
# #         category=Categories.FACT, # can also use .factual 
# #         difficulty = Difficulty.MEDIUM, 
# #         relevant_paper= ['https://openalex.org/W4362515116'],
# #         note= 'targets 1 section entirely'
# #     )

# #     eq15= EvaluationQuery(
# #         id= 15, 
# #         query = 'how much does llama allocate its tokens to mathematical resoning?', 
# #         category=Categories.FACT, # can also use .factual 
# #         difficulty = Difficulty.EASY, 
# #         relevant_paper= ['https://openalex.org/W4362515116'],
# #     )

# #     eq14= EvaluationQuery(
# #         id= 14, 
# #         query = 'how do modern language models differ from older models?', 
# #         category=Categories.CONCEPT, # can also use .factual 
# #         difficulty = Difficulty.MEDIUM, 
# #         relevant_paper= ['https://openalex.org/W4362515116'],
# #     )

# #     eq13= EvaluationQuery(
# #         id= 13, 
# #         query = 'what is the difference between convolution neural nets and transfomers?', 
# #         category=Categories.COMPARE, # can also use .factual 
# #         difficulty = Difficulty.EASY, 
# #         relevant_paper= ['https://openalex.org/W4362515116'], 
# #     ) 

# #     # eq12= EvaluationQuery(
# #     #     id= 12, 
# #     #     query = 'what are the drawbacks to chatpgt usage?', 
# #     #     category=Categories.CONCEPT, # can also use .factual 
# #     #     difficulty = Difficulty.HARD, 
# #     #     relevant_paper= ['https://openalex.org/W4323655724'], 
# #     #     note= 'tests high concept understanding'
# #     # ) 

# #     # eq11= EvaluationQuery(
# #     #     id= 11, 
# #     #     query = 'which city banned large language models?', 
# #     #     category=Categories.FACT, # can also use .factual 
# #     #     difficulty = Difficulty.HARD, 
# #     #     relevant_paper= ['https://openalex.org/W4323655724'], 
# #     #     note= 'same as 10, but wht using differnt unused term - tests conceptual understanding  '
# #     # ) 


# #     # eq10= EvaluationQuery(
# #     #     id= 10, 
# #     #     query = 'which city banned chatgpt?', 
# #     #     category=Categories.FACT, # can also use .factual 
# #     #     difficulty = Difficulty.EASY, 
# #     #     relevant_paper= ['https://openalex.org/W4323655724'], 
# #     # ) 

# #     # eq9= EvaluationQuery(
# #     #     id= 9, 
# #     #     query = 'how do you deal with copyright issues?', 
# #     #     category=Categories.CONCEPT, # can also use .factual 
# #     #     difficulty = Difficulty.EASY, 
# #     #     relevant_paper= ['https://openalex.org/W4323655724'], 
# #     # ) 

# #     # eq8= EvaluationQuery(
# #     #     id= 7, 
# #     #     query = 'how does a learner use llms differently than teachers?', 
# #     #     category=Categories.COMPARE, # can also use .factual 
# #     #     difficulty = Difficulty.HARD, 
# #     #     relevant_paper= ['https://openalex.org/W4323655724'], 
# #     #     note= 'similar to 7, but uses term: llms, which isnt directly used in text ' 
# #     # ) 

# #     # eq7= EvaluationQuery(
# #     #     id= 7, 
# #     #     query = 'how does a learner use large language models differently than teachers?', 
# #     #     category=Categories.COMPARE, # can also use .factual 
# #     #     difficulty = Difficulty.MEDIUM, 
# #     #     relevant_paper= ['https://openalex.org/W4323655724'], 
# #     # ) 
    
# #     # eq6= EvaluationQuery(
# #     #     id= 6, 
# #     #     query = 'what can large language models be used for?', 
# #     #     category=Categories.CONCEPT, # can also use .factual 
# #     #     difficulty = Difficulty.EASY, 
# #     #     relevant_paper= ['https://openalex.org/W4323655724'], 
# #     # ) 
    
# #     # eq5= EvaluationQuery(
# #     #     id= 5, 
# #     #     query = 'which company made chatgpt?', 
# #     #     category=Categories.FACT, # can also use .factual 
# #     #     difficulty = Difficulty.MEDIUM, 
# #     #     relevant_paper= ['https://openalex.org/W4319662928'], 
# #     # ) 
    
# #     # eq4= EvaluationQuery(
# #     #     id= 4, 
# #     #     query = 'where was chatgpt made?', 
# #     #     category=Categories.FACT, # can also use .factual 
# #     #     difficulty = Difficulty.HARD, 
# #     #     relevant_paper= ['https://openalex.org/W4319662928'], 
# #     # )  
    
# #     # eq3= EvaluationQuery(
# #     #     id= 3, 
# #     #     query = 'how were questions formatted?', 
# #     #     category=Categories.FACT, # can also use .factual 
# #     #     difficulty = Difficulty.HARD, 
# #     #     relevant_paper= ['https://openalex.org/W4319662928'], 
# #     #     )  

# #     # eq2= EvaluationQuery(
# #     #     id= 2, 
# #     #     query = 'where can chatgpt be used?', 
# #     #     category=Categories.CONCEPT, # can also use .factual 
# #     #     difficulty = Difficulty.MEDIUM, 
# #     #     relevant_paper= ['https://openalex.org/W4319662928'], 
# #     # )   

# #     # eq1= EvaluationQuery(
# #     #     id= 1, 
# #     #     query = 'how does chatgpt compare with pubmedgpt?', 
# #     #     category=Categories.COMPARE, # can also use .factual 
# #     #     difficulty = Difficulty.EASY, 
# #     #     relevant_paper= ['https://openalex.org/W4319662928'], 
# #     #     # relevant_chunks=[] # have to incorporate baseline and section aware, check right paper id first 
# #     # )   