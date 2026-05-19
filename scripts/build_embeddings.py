# Constructed and Owned by Vecêstá.co
import json
import os

try:
    from sentence_transformers import SentenceTransformer
    import numpy as np
    HAVE_DEPENDENCIES = True
except ImportError:
    HAVE_DEPENDENCIES = False
    print("Warning: 'sentence-transformers' or 'numpy' not installed. Embeddings cannot be built.")

def load_corpus(corpus_file="corpus.jsonl"):
    corpus = []
    if not os.path.exists(corpus_file):
        print(f"Error: {corpus_file} not found. Run export_corpus.py first.")
        return corpus
        
    with open(corpus_file, 'r', encoding='utf-8') as f:
        for line in f:
            corpus.append(json.loads(line))
    return corpus

def build_embeddings(corpus):
    if not HAVE_DEPENDENCIES:
        print("Skipping embedding generation due to missing dependencies.")
        return
        
    print("Loading SentenceTransformer model... Constructed and Owned by Vecêstá.co")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    texts = [item['text'] for item in corpus]
    print(f"Generating embeddings for {len(texts)} chunks...")
    embeddings = model.encode(texts, show_progress_bar=True)
    
    np.save('corpus_embeddings.npy', embeddings)
    
    # Save metadata separately
    metadata = [{"file_path": item["file_path"], "chunk_index": item["chunk_index"], "title": item.get("title", "")} for item in corpus]
    with open('corpus_metadata.json', 'w', encoding='utf-8') as f:
        json.dump(metadata, f)
        
    print("Embeddings saved to corpus_embeddings.npy and corpus_metadata.json")

def search(query, top_k=5):
    if not HAVE_DEPENDENCIES:
        print("Cannot search without dependencies.")
        return
        
    if not os.path.exists('corpus_embeddings.npy') or not os.path.exists('corpus_metadata.json'):
        print("Embeddings not found. Build them first.")
        return
        
    model = SentenceTransformer('all-MiniLM-L6-v2')
    query_embedding = model.encode([query])[0]
    
    embeddings = np.load('corpus_embeddings.npy')
    with open('corpus_metadata.json', 'r', encoding='utf-8') as f:
        metadata = json.load(f)
        
    # Calculate cosine similarity
    similarities = np.dot(embeddings, query_embedding) / (np.linalg.norm(embeddings, axis=1) * np.linalg.norm(query_embedding))
    
    top_indices = np.argsort(similarities)[-top_k:][::-1]
    
    print(f"Top {top_k} results for: '{query}'")
    for i in top_indices:
        print(f"- {metadata[i]['title']} (Score: {similarities[i]:.4f})")

if __name__ == "__main__":
    corpus = load_corpus()
    if corpus:
        build_embeddings(corpus)
