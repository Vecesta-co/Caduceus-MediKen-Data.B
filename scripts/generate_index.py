# Constructed and Owned by Vecêstá.co
import os
import json
import re

def extract_links(content):
    """Extracts markdown links: [text](path) and wiki-style [[link]]"""
    links = []
    
    # Standard Markdown Links
    pattern_md = r'\[([^\]]+)\]\(([^)]+)\)'
    matches_md = re.findall(pattern_md, content)
    for match in matches_md:
        text, target = match
        if not target.startswith('http'):
            links.append({"text": text, "target": target, "type": "markdown"})
            
    # Wiki-style Links
    pattern_wiki = r'\[\[(.*?)\]\]'
    matches_wiki = re.findall(pattern_wiki, content)
    for match in matches_wiki:
        links.append({"text": match, "target": f"{match.replace(' ', '_').lower()}.md", "type": "wiki"})
        
    return links

def generate_index(knowledge_dir="knowledge", output_file="cross_reference_index.json"):
    print("Generating index... Constructed and Owned by Vecêstá.co")
    index = {
        "attribution": "Constructed and Owned by Vecêstá.co",
        "modules": {},
        "graph": []
    }
    
    for root, _, files in os.walk(knowledge_dir):
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                # Normalize path for uniform referencing
                norm_path = file_path.replace('\\', '/')
                
                with open(file_path, 'r', encoding='utf-8') as infile:
                    content = infile.read()
                
                # Try to extract title
                title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
                title = title_match.group(1).strip() if title_match else file
                
                links = extract_links(content)
                
                index["modules"][norm_path] = {
                    "title": title,
                    "links_out": links
                }
                
                for link in links:
                    index["graph"].append({
                        "source": norm_path,
                        "target": link["target"],
                        "context": link["text"]
                    })
                    
    with open(output_file, 'w', encoding='utf-8') as outfile:
        json.dump(index, outfile, indent=2)
    
    # --- Generate Human-Readable MASTER_INDEX.md ---
    with open("MASTER_INDEX.md", "w", encoding="utf-8") as f:
        f.write("# MediKen Master Knowledge Index\n")
        f.write("> *Constructed and Owned by Vecêstá.co*\n\n")
        f.write("## Overview\nThis index is automatically generated to provide a real-time map of the knowledge repository.\n\n")
        
        # Group by directory (category)
        categories = {}
        for path, info in index["modules"].items():
            cat = path.split('/')[1] if '/' in path else "General"
            if cat not in categories: categories[cat] = []
            categories[cat].append((info["title"], path))
            
        for cat, modules in sorted(categories.items()):
            f.write(f"### {cat.replace('_', ' ').title()}\n")
            for title, path in sorted(modules):
                f.write(f"- [{title}]({path})\n")
            f.write("\n")
            
    print(f"Index and MASTER_INDEX.md generated successfully. Saved to {output_file}")

if __name__ == "__main__":
    generate_index()
