from llama_index.core import VectorStoreIndex, StorageContext, load_index_from_storage
from llama_index.llms.llama_cpp import LlamaCPP
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.settings import Settings
from llama_index.core.response_synthesizers import get_response_synthesizer

# === LLM ===
llm = LlamaCPP(
    model_path="models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf",
    temperature=0.7,
    max_new_tokens=512,
    context_window=2048,
    generate_kwargs={"top_p": 0.95, "top_k": 50, "repeat_penalty": 1.1},
    model_kwargs={"n_gpu_layers": 0},
    verbose=True
)

# === Embeddings ===
embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")

# === Settings ===
Settings.llm = llm
Settings.embed_model = embed_model

# === Load index from local storage ===
persist_dir = "./storage"
storage_context = StorageContext.from_defaults(persist_dir=persist_dir)
index = load_index_from_storage(storage_context=storage_context)

# === Query engine ===
retriever = index.as_retriever(similarity_top_k=2, similarity_cutoff=0.7)
response_synthesizer = get_response_synthesizer(response_mode="simple_summarize")

system_prompt = """\
You are a helpful assistant for KCB Bank.
Only use the information retrieved from documents to answer the question.
If the answer is not found or unclear, respond with: "I'm not sure. Please contact KCB Bank support."
Never make up information, numbers, locations, or procedures not present in the retrieved content.
Answer in a clear, professional and friendly tone.
"""

query_engine = RetrieverQueryEngine.from_args(
    retriever=retriever,
    response_synthesizer=response_synthesizer,
    llm=llm,
    system_prompt=system_prompt
)

def get_answer_from_query(query: str) -> str:
    response = query_engine.query(query)
    return response.response
