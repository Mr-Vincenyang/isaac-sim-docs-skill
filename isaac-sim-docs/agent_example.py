#!/usr/bin/env python3
"""
Isaac Sim Agent Integration Example
Shows how to integrate the documentation skill with an AI agent
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from query_docs import query_docs

class IsaacSimAssistant:
    """Example AI agent assistant for Isaac Sim"""
    
    def __init__(self):
        self.context = []
    
    def ask(self, user_question):
        """Process user question using documentation skill"""
        
        print(f"\n🤔 User: {user_question}\n")
        
        # Step 1: Search relevant documentation
        search_result = query_docs(user_question, action="search", max_results=5)
        
        if not search_result.get("results"):
            suggestions = search_result.get("suggestions", [])
            if suggestions:
                return f"I didn't find exact matches. Did you mean: {', '.join(suggestions[:3])}?"
            return "I couldn't find documentation about that. Try asking about installation, ROS 2, robot setup, sensors, Isaac Lab, or motion planning."
        
        # Step 2: Get top results
        results = search_result["results"]
        
        print(f"📚 Found {len(results)} relevant documents:\n")
        for i, doc in enumerate(results[:3], 1):
            print(f"  {i}. {doc['title']} ({doc['category']})")
        
        # Step 3: Get detailed content from best match
        best_doc = results[0]
        content_result = query_docs(best_doc["path"], action="get_content")
        
        if not content_result.get("success"):
            return f"Found '{best_doc['title']}' but couldn't retrieve details."
        
        # Step 4: Generate response (in real agent, LLM would do this)
        content = content_result["content"]
        title = content_result["title"]
        
        # Extract relevant section (simple approach)
        sections = self._extract_relevant_sections(content, user_question)
        
        response = self._format_response(title, sections, results[1:3])
        
        return response
    
    def _extract_relevant_sections(self, content, query):
        """Extract sections relevant to the query"""
        lines = content.split('\n')
        sections = []
        current_section = []
        
        query_words = set(query.lower().split())
        
        for line in lines:
            if line.startswith('#'):
                if current_section:
                    section_text = '\n'.join(current_section)
                    # Score based on keyword matches
                    score = sum(1 for word in query_words if word in section_text.lower())
                    if score > 0:
                        sections.append((score, section_text))
                    current_section = []
            
            current_section.append(line)
        
        # Sort by relevance score
        sections.sort(reverse=True)
        
        # Return top 2 sections
        return [s[1] for s in sections[:2]]
    
    def _format_response(self, title, sections, related_docs):
        """Format the final response"""
        response = f"🤖 **{title}**\n\n"
        
        if sections:
            response += sections[0][:1000] + "\n"
            if len(sections) > 1:
                response += "\n" + sections[1][:500] + "\n"
        else:
            response += "[Content available in documentation]\n"
        
        if related_docs:
            response += "\n📖 **Related topics:**\n"
            for doc in related_docs:
                response += f"  • {doc['title']}\n"
        
        return response
    
    def explore_category(self, category):
        """Explore all documents in a category"""
        result = query_docs(category, action="list_category")
        
        if not result.get("files"):
            return f"No documents found in category '{category}'"
        
        files = result["files"]
        response = f"📂 **{result['category']}** ({len(files)} documents)\n\n"
        
        for i, doc in enumerate(files[:15], 1):
            response += f"{i}. {doc['title']}\n"
            response += f"   📄 {doc['path']}\n\n"
        
        if len(files) > 15:
            response += f"... and {len(files) - 15} more documents\n"
        
        return response


def demo():
    """Demonstrate the assistant"""
    
    print("=" * 70)
    print("Isaac Sim Documentation Agent Demo")
    print("=" * 70)
    print()
    
    assistant = IsaacSimAssistant()
    
    # Demo questions
    questions = [
        "How do I install Isaac Sim on Linux?",
        "ROS 2 camera tutorial",
        "robot setup URDF import",
    ]
    
    for question in questions:
        response = assistant.ask(question)
        print(response)
        print("\n" + "-" * 70 + "\n")
    
    # Demo category exploration
    print("📂 Category Exploration Demo\n")
    print(assistant.explore_category("ROS 2"))


def interactive():
    """Interactive mode"""
    
    print("=" * 70)
    print("Isaac Sim Documentation Assistant")
    print("Type your question or 'quit' to exit")
    print("Commands:")
    print("  /category <name>  - List documents in category")
    print("  /categories       - List all categories")
    print("  /quit             - Exit")
    print("=" * 70)
    print()
    
    assistant = IsaacSimAssistant()
    
    while True:
        try:
            user_input = input("> ").strip()
            
            if user_input.lower() in ['/quit', 'quit', 'exit']:
                print("Goodbye!")
                break
            
            if user_input.startswith('/category '):
                category = user_input[10:]
                print(assistant.explore_category(category))
            
            elif user_input == '/categories':
                result = query_docs("", action="list_categories")
                print("\n📂 Available categories:")
                for cat in sorted(result["categories"]):
                    print(f"  • {cat}")
                print()
            
            elif user_input:
                response = assistant.ask(user_input)
                print(response)
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Isaac Sim Documentation Assistant")
    parser.add_argument("--demo", action="store_true", help="Run demo mode")
    parser.add_argument("--interactive", "-i", action="store_true", help="Interactive mode")
    
    args = parser.parse_args()
    
    if args.demo:
        demo()
    elif args.interactive:
        interactive()
    else:
        # Default: run demo
        demo()
