from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.llama_cpp import LlamaCPP
from llama_index.core.settings import Settings

# Load TinyLlama LLM 
llm = LlamaCPP(
    model_path="models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf",
    temperature=0.3,
    max_new_tokens=512,
    context_window=2048,
    generate_kwargs={"top_p": 0.9, "top_k": 40, "repeat_penalty": 1.5},
    model_kwargs={"n_gpu_layers": 0},
    verbose=True
)

# Load Embedding Model 
embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Apply Settings Globally 
Settings.llm = llm
Settings.embed_model = embed_model

#  Load and Split Documents 
documents = SimpleDirectoryReader("data").load_data()
splitter = SentenceSplitter(chunk_size=512, chunk_overlap=50)
nodes = splitter.get_nodes_from_documents(documents)

#  Build and Save Index
index = VectorStoreIndex(nodes, show_progress=True)
index.storage_context.persist(persist_dir="storage")

print("✅ Index built and saved successfully.")