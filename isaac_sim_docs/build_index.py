#!/usr/bin/env python3
"""
Isaac Sim 5.1.0 Documentation Index Builder
Builds an index of all documentation files for fast searching
"""

import os
import json
import re
from pathlib import Path
from collections import defaultdict

DOCS_DIR = "isaac-sim-5.1.0-docs-md"
INDEX_FILE = "isaac-sim-docs-index.json"

def extract_title(content):
    """Extract title from markdown content"""
    lines = content.split('\n')
    for line in lines[:10]:  # Check first 10 lines
        if line.startswith('# '):
            return line[2:].strip()
        elif line.startswith('## '):
            return line[3:].strip()
    return "Untitled"

def extract_headings(content):
    """Extract all headings from markdown"""
    headings = []
    for match in re.finditer(r'^#+\s+(.+)$', content, re.MULTILINE):
        level = match.group(0).count('#')
        text = match.group(1).strip()
        headings.append({"level": level, "text": text})
    return headings

def extract_code_blocks(content):
    """Extract code blocks with their languages"""
    code_blocks = []
    pattern = r'```(\w+)?\n(.*?)```'
    for match in re.finditer(pattern, content, re.DOTALL):
        lang = match.group(1) or "text"
        code = match.group(2).strip()
        if len(code) > 50:  # Only include substantial code blocks
            code_blocks.append({"lang": lang, "preview": code[:200]})
    return code_blocks

def categorize_file(filepath):
    """Categorize file based on path"""
    parts = filepath.split('/')
    if len(parts) > 1:
        category = parts[0]
    else:
        category = "root"
    
    categories = {
        "installation": "Installation & Setup",
        "introduction": "Getting Started",
        "isaac_lab_tutorials": "Isaac Lab",
        "ros2_tutorials": "ROS 2",
        "replicator_tutorials": "Synthetic Data Generation",
        "robot_setup": "Robot Setup",
        "robot_setup_tutorials": "Robot Setup Tutorials",
        "robot_simulation": "Robot Simulation",
        "sensors": "Sensors",
        "python_scripting": "Python Scripting",
        "core_api_tutorials": "Core API",
        "manipulators": "Motion Planning",
        "digital_twin": "Digital Twin",
        "utilities": "Utilities",
        "reference_material": "Reference",
        "omniverse_usd": "USD",
        "physics": "Physics",
        "gui": "GUI",
        "omnigraph": "OmniGraph",
        "importer_exporter": "Import/Export",
        "action_and_event_data_generation": "Action & Event Data",
        "synthetic_data_generation": "Synthetic Data",
        "cortex_tutorials": "Cortex",
        "development_tools": "Development Tools",
        "assets": "Assets",
        "nvidia_isaac_ros": "Isaac ROS",
        "overview": "Overview",
        "common": "Common"
    }
    
    return categories.get(category, category)

def build_index():
    """Build complete documentation index"""
    print("Building Isaac Sim documentation index...")
    
    index = {
        "version": "5.1.0",
        "total_files": 0,
        "categories": defaultdict(list),
        "files": {},
        "search_terms": defaultdict(list)
    }
    
    docs_path = Path(DOCS_DIR)
    
    if not docs_path.exists():
        print(f"Error: {DOCS_DIR} not found!")
        return None
    
    md_files = list(docs_path.rglob("*.md"))
    print(f"Found {len(md_files)} markdown files")
    
    for i, md_file in enumerate(md_files, 1):
        rel_path = str(md_file.relative_to(docs_path))
        
        try:
            content = md_file.read_text(encoding='utf-8')
            
            # Basic info
            title = extract_title(content)
            category = categorize_file(rel_path)
            headings = extract_headings(content)
            code_blocks = extract_code_blocks(content)
            
            file_info = {
                "path": rel_path,
                "title": title,
                "category": category,
                "headings": [h["text"] for h in headings[:10]],  # Top 10 headings
                "has_code": len(code_blocks) > 0,
                "code_languages": list(set(cb["lang"] for cb in code_blocks)),
                "size": len(content)
            }
            
            index["files"][rel_path] = file_info
            index["categories"][category].append(rel_path)
            
            search_text = f"{title} {' '.join(h['text'] for h in headings)}"
            words = re.findall(r'\b\w+\b', search_text.lower())
            for word in words:
                if len(word) > 2:
                    index["search_terms"][word].append(rel_path)
            
            if i % 50 == 0:
                print(f"  Processed {i}/{len(md_files)} files...")
                
        except Exception as e:
            print(f"  Error processing {rel_path}: {e}")
    
    index["total_files"] = len(index["files"])
    index["categories"] = dict(index["categories"])
    index["search_terms"] = dict(index["search_terms"])
    
    # Save index
    with open(INDEX_FILE, 'w', encoding='utf-8') as f:
        json.dump(index, f, indent=2, ensure_ascii=False)
    
    print(f"\nIndex built successfully!")
    print(f"  Total files: {index['total_files']}")
    print(f"  Categories: {len(index['categories'])}")
    print(f"  Search terms: {len(index['search_terms'])}")
    print(f"  Index saved to: {INDEX_FILE}")
    
    return index

if __name__ == "__main__":
    build_index()
