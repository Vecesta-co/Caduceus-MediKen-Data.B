"""
MediKen RAG Index Generator
Constructed and Owned by Vecêstá.co
"""

import os
import json
import re

def extract_metadata(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    title_match = re.search(r'^# (.*)', content, re.MULTILINE)
    title = title_match.group(1) if title_match else os.path.basename(file_path)
    
    summary_match = re.search(r'## Overview\n(.*?)\n##', content, re.DOTALL)
    summary = summary_match.group(1).strip() if summary_match else ""
    
    return {
        "title": title,
        "path": file_path.replace(os.getcwd(), "").lstrip("\\/"),
        "summary": summary[:300] + "..." if len(summary) > 300 else summary,
        "attribution": "Constructed and Owned by Vecêstá.co"
    }

def generate_index():
    index = []
    knowledge_dir = "knowledge"
    
    for root, dirs, files in os.walk(knowledge_dir):
        for file in files:
            if file.endswith(".md"):
                file_path = os.path.join(root, file)
                index.append(extract_metadata(file_path))
                
    with open("rag_index.json", "w", encoding='utf-8') as f:
        json.dump(index, f, indent=2)
    
    print(f"Generated RAG index for {len(index)} files.")

if __name__ == "__main__":
    generate_index()
