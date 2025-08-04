import os
import re
import mmap
from typing import List

# Configuration
INPUT_FOLDER = "data"
OUTPUT_FOLDER = "chunked"
CHUNK_SIZE = 512  # Target chunk size in characters
CHUNK_OVERLAP = 50  # Overlap between chunks
USE_MMAP = True  # Set False for small files (<100MB)

# Regex pattern (optimized for speed)
SPLIT_PATTERNS = re.compile(r'''
    (?<=\n\n)       # Split after double newlines (paragraphs)
    |(?<=\n)        # OR after single newlines
    |(?<=[.!?]\s)   # OR after sentence endings
''', re.VERBOSE)

def chunk_text(text: str) -> List[str]:
    """Split text using optimized regex with overlap."""
    chunks = []
    last_split = 0
    
    for match in SPLIT_PATTERNS.finditer(text):
        if match.start() - last_split >= CHUNK_SIZE:
            chunk = text[last_split:match.start()]
            chunks.append(chunk.strip())
            last_split = max(last_split, match.start() - CHUNK_OVERLAP)
    
    # Add remaining text
    if last_split < len(text):
        chunks.append(text[last_split:].strip())
    
    return chunks

def process_file(file_path: str):
    """Read file using mmap or standard I/O based on size."""
    if USE_MMAP:
        with open(file_path, 'r+', encoding='utf-8') as f:
            with mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
                text = mm.read().decode('utf-8')
    else:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
    
    return chunk_text(text)

# Process all files
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
for filename in os.listdir(INPUT_FOLDER):
    if not filename.endswith('.txt'):
        continue
    
    file_path = os.path.join(INPUT_FOLDER, filename)
    print(f"Processing {filename}...")
    
    try:
        chunks = process_file(file_path)
        for i, chunk in enumerate(chunks):
            output_path = os.path.join(OUTPUT_FOLDER, f"{filename[:-4]}_chunk{i}.txt")
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(chunk)
    except Exception as e:
        print(f"Failed on {filename}: {str(e)}")

print(f"Chunks saved to {OUTPUT_FOLDER}")