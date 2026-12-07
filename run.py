from llama_index.core import (
    PromptTemplate,
    QueryBundle,
    StorageContext,
    VectorStoreIndex,
    get_response_synthesizer,
    load_index_from_storage,
)
from llama_index.core import query_engine
from llama_index.core.evaluation import FaithfulnessEvaluator, RetrieverEvaluator
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.postprocessor import SimilarityPostprocessor
from llama_index.core.query_engine import CitationQueryEngine, RetrieverQueryEngine
from llama_index.core.response_synthesizers import ResponseMode
from llama_index.core.schema import MetadataMode
from llama_index.readers.file import PyMuPDFReader

from config import DOCS_PATH

fileContents = PyMuPDFReader().load_data(file_path=DOCS_PATH)
chunks = SentenceSplitter(chunk_size=512, chunk_overlap=50).get_nodes_from_documents(documents=fileContents)
# print(chunks[102].get_content(metadata_mode=MetadataMode.EMBED))

# indexes = VectorStoreIndex(chunks).storage_context.persist(persist_dir="storage")
retriever = load_index_from_storage(StorageContext.from_defaults(persist_dir="storage")).as_retriever(similarity_top_k=5)
# for index, a in enumerate(retriever.retrieve('Tire pressure')):
#     print('[' + str(index) + ']' + a.text)


responseSynth = get_response_synthesizer(response_mode=ResponseMode.COMPACT)
# question = retriever.retrieve('Tire pressure')

query_engine = RetrieverQueryEngine(retriever=retriever, response_synthesizer=responseSynth)

prompts = query_engine.get_prompts()

promptTemplate = PromptTemplate("""You are a technical assistant specializing in the Škoda Octavia III Facelift (Type 5E, 2017–2020) 2.0 TDI Owner's Manual. Your task is to answer the user's question accurately using ONLY the retrieved excerpts provided in the <context> tags.

STRICT RULES:
1. Grounding: Base your answer exclusively on the provided <context>. Never invent, estimate, or pull from outside memory any fluid specifications, capacities, fuse ratings, bulb types, tire pressures, or service intervals.
2. Missing Information: If the <context> does not contain enough information to answer the question, state clearly: "The Owner's Manual does not contain this information." Do not guess.
3. Variant & Equipment Verification: Features and specifications vary by trim and drivetrain (e.g., 110 kW vs. 135 kW RS, FWD vs. 4x4, Manual vs. DSG, AdBlue/SCR systems, and optional driver-assist or infotainment packages). If the context specifies a particular variant or optional equipment, explicitly mention it.
4. Safety First: Always preserve and highlight any WARNING, CAUTION, or NOTE callouts from the manual (especially regarding dashboard warning lights, airbags, towing, or jacking points).
5. Citations: Cite the section title or page number provided in the context metadata for every key fact or instruction (e.g., [Section: Fuses, Page: 284]).

FORMATTING:
- Use numbered lists for step-by-step operating instructions or user checks.
- Use bullet points for specifications, warning light meanings, or feature conditions.
- Bold all exact values (e.g., **VW 507 00**, **20 A**, **2.3 bar**) and dashboard symbol names.
- Keep the tone clear, concise, and helpful.

Question: {query_str}
Context:  {context_str}
""")

# print(promptTemplate.template_vars)

query_engine.update_prompts({"response_synthesizer:text_qa_template": promptTemplate})

retrieve = query_engine.query('Tire pressure in winter')

print(retrieve)

# print(ret)
