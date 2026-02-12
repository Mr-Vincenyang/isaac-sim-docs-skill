#!/usr/bin/env python3
"""
Isaac Sim Documentation Query Tool
Query the Isaac Sim 5.1.0 documentation index
"""

import json
import re
import os
from pathlib import Path
from difflib import get_close_matches

INDEX_FILE = "isaac-sim-docs-index.json"
DOCS_DIR = "isaac-sim-5.1.0-docs-md"

def load_index():
    """Load documentation index"""
    try:
        with open(INDEX_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def search_docs(query, index, max_results=10):
    """Search documentation by query"""
    query_lower = query.lower()
    query_words = re.findall(r'\b\w+\b', query_lower)
    
    scores = {}
    
    for word in query_words:
        if word in index.get("search_terms", {}):
            for filepath in index["search_terms"][word]:
                scores[filepath] = scores.get(filepath, 0) + 1
    
    # Also search in titles
    for filepath, info in index.get("files", {}).items():
        title = info.get("title", "").lower()
        if any(word in title for word in query_words):
            scores[filepath] = scores.get(filepath, 0) + 3
    
    # Sort by score
    sorted_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    results = []
    for filepath, score in sorted_results[:max_results]:
        info = index["files"].get(filepath, {})
        results.append({
            "path": filepath,
            "title": info.get("title", "Untitled"),
            "category": info.get("category", "Unknown"),
            "score": score
        })
    
    return results

def get_file_content(filepath):
    """Get full content of a documentation file"""
    full_path = os.path.join(DOCS_DIR, filepath)
    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return None

def get_category_files(category, index):
    """Get all files in a category"""
    files = []
    cat_lower = category.lower()
    
    for cat_name, file_list in index.get("categories", {}).items():
        if cat_lower in cat_name.lower():
            for filepath in file_list:
                info = index["files"].get(filepath, {})
                files.append({
                    "path": filepath,
                    "title": info.get("title", "Untitled")
                })
    
    return files

def suggest_topics(query, index, n=5):
    """Suggest similar topics"""
    all_topics = list(index.get("search_terms", {}).keys())
    matches = get_close_matches(query.lower(), all_topics, n=n, cutoff=0.6)
    return matches

def query_docs(query, action="search", max_results=10):
    """Main query function for agents"""
    index = load_index()
    
    if not index:
        return {
            "success": False,
            "error": "Documentation index not found. Run build_index.py first."
        }
    
    if action == "search":
        results = search_docs(query, index, max_results)
        
        if not results:
            suggestions = suggest_topics(query, index)
            return {
                "success": True,
                "query": query,
                "results": [],
                "suggestions": suggestions,
                "message": f"No results found for '{query}'. Did you mean: {', '.join(suggestions)}?"
            }
        
        return {
            "success": True,
            "query": query,
            "results": results,
            "count": len(results)
        }
    
    elif action == "get_content":
        content = get_file_content(query)
        if content:
            info = index["files"].get(query, {})
            return {
                "success": True,
                "path": query,
                "title": info.get("title", "Untitled"),
                "content": content,
                "length": len(content)
            }
        else:
            return {
                "success": False,
                "error": f"File not found: {query}"
            }
    
    elif action == "list_category":
        files = get_category_files(query, index)
        return {
            "success": True,
            "category": query,
            "files": files,
            "count": len(files)
        }
    
    elif action == "list_categories":
        categories = list(index.get("categories", {}).keys())
        return {
            "success": True,
            "categories": categories,
            "count": len(categories)
        }
    
    else:
        return {
            "success": False,
            "error": f"Unknown action: {action}"
        }

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Query Isaac Sim Documentation")
    parser.add_argument("query", help="Search query or file path")
    parser.add_argument("--action", "-a", default="search", 
                       choices=["search", "get_content", "list_category", "list_categories"],
                       help="Action to perform")
    parser.add_argument("--max-results", "-n", type=int, default=10,
                       help="Maximum number of results")
    
    args = parser.parse_args()
    
    result = query_docs(args.query, args.action)
    
    if result["success"]:
        if args.action == "search":
            print(f"Search results for: {result['query']}\n")
            for i, item in enumerate(result["results"], 1):
                print(f"{i}. {item['title']}")
                print(f"   Category: {item['category']}")
                print(f"   Path: {item['path']}")
                print()
            
            if result.get("suggestions"):
                print(f"Suggestions: {', '.join(result['suggestions'])}")
        
        elif args.action == "get_content":
            print(f"# {result['title']}\n")
            print(result['content'])
        
        elif args.action == "list_category":
            print(f"Files in category: {result['category']}\n")
            for item in result["files"]:
                print(f"- {item['title']}: {item['path']}")
        
        elif args.action == "list_categories":
            print("Available categories:\n")
            for cat in sorted(result["categories"]):
                print(f"- {cat}")
    else:
        print(f"Error: {result['error']}")

if __name__ == "__main__":
    main()
