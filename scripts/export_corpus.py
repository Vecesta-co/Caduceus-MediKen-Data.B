# Constructed and Owned by Vecêstá.co
import os
import json
import re

def strip_frontmatter(content):
    """Strips YAML frontmatter from markdown content."""
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            return parts[2].strip(), parts[1].strip()
    return content.strip(), ""

def extract_metadata(frontmatter, file_path):
    """Extracts metadata from frontmatter or file path."""
    metadata = {
        "file_path": file_path,
        "title": os.path.basename(file_path).replace('.md', '').replace('_', ' ').title(),
        "category": "Unknown",
        "attribution": "Constructed and Owned by Vecêstá.co"
    }
    
    for line in frontmatter.split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key in ['title', 'category']:
                metadata[key] = value
                
    return metadata

def chunk_content(content, max_chunk_words=400):
    """A semantic chunker that splits by headers and paragraphs instead of arbitrary words."""
    # Split by double newline to get natural paragraphs
    paragraphs = re.split(r'\n\s*\n', content)
    chunks = []
    current_chunk = []
    current_word_count = 0
    
    for para in paragraphs:
        para_words = len(para.split())
        
        # If adding this paragraph exceeds the limit (and we already have content)
        if current_word_count + para_words > max_chunk_words and current_chunk:
            chunks.append("\n\n".join(current_chunk))
            current_chunk = [para]
            current_word_count = para_words
        else:
            current_chunk.append(para)
            current_word_count += para_words
            
    # Add the last chunk
    if current_chunk:
        chunks.append("\n\n".join(current_chunk))
        
    return chunks

def export_corpus(knowledge_dir="knowledge", output_file="corpus.jsonl"):
    print("Exporting corpus... Constructed and Owned by Vecêstá.co")
    with open(output_file, 'w', encoding='utf-8') as outfile:
        for root, _, files in os.walk(knowledge_dir):
            for file in files:
                if file.endswith('.md'):
                    file_path = os.path.join(root, file)
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        content = infile.read()
                        
                    body, frontmatter = strip_frontmatter(content)
                    metadata = extract_metadata(frontmatter, file_path)
                    
                    chunks = chunk_content(body)
                    for i, chunk in enumerate(chunks):
                        chunk_data = {
                            "text": chunk,
                            "chunk_index": i,
                            **metadata
                        }
                        outfile.write(json.dumps(chunk_data) + '\n')
                        
    print(f"Export complete. Saved to {output_file}")

if __name__ == "__main__":
    export_corpus()
