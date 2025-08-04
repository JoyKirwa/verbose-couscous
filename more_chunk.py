import os
import pickle
from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter

# Load documents from 'data/' folder
documents = SimpleDirectoryReader("data").load_data()

# Initialize sentence splitter
splitter = SentenceSplitter(chunk_size=512, chunk_overlap=64)

# Generate nodes (chunks)
nodes = splitter.get_nodes_from_documents(documents)

# Save to disk
os.makedirs("chunks", exist_ok=True)
with open("chunks/nodes.pkl", "wb") as f:
    pickle.dump(nodes, f)

print(f"✅ Chunked {len(nodes)} nodes saved to chunks/nodes.pkl")
