# Isaac Sim 5.1.0 Agent Skill - Complete Package

## 📦 Package Contents

This directory contains a complete AI agent skill for querying NVIDIA Isaac Sim 5.1.0 documentation.

### Files

1. **skill.yaml** - OpenCode/Omnicode skill definition
2. **query_docs.py** - Main query interface (search, retrieve, browse)
3. **build_index.py** - Index builder for documentation
4. **isaac-sim-docs-index.json** - Pre-built search index (1.7MB)
5. **agent_example.py** - Example agent implementation
6. **README.md** - General overview and installation
7. **USAGE.md** - Detailed usage examples
8. **isaac-sim-5.1.0-docs-md/** - Symlink to markdown documentation

## 🚀 Quick Start

### Option 1: Command Line

```bash
# Search documentation
python3 query_docs.py "ros2 navigation"

# Get specific file
python3 query_docs.py "ros2_tutorials/tutorial_ros2_navigation.md" --action get_content

# List categories
python3 query_docs.py "" --action list_categories

# Browse category
python3 query_docs.py "ROS 2" --action list_category
```

### Option 2: Python Import

```python
from query_docs import query_docs

# Search
result = query_docs("camera sensor", action="search")
for item in result["results"][:3]:
    print(f"{item['title']}: {item['path']}")

# Get content
doc = query_docs("sensors/isaacsim_sensors_camera.md", action="get_content")
print(doc["content"])
```

### Option 3: Agent Demo

```bash
python3 agent_example.py --demo

# Or interactive mode
python3 agent_example.py --interactive
```

## 📊 Documentation Coverage

- **305 Markdown files** covering all Isaac Sim 5.1.0 topics
- **30 categories** organized by functionality
- **2,093 indexed search terms** for fast retrieval
- **Categories include**:
  - Installation & Setup
  - ROS 2 Integration (33 tutorials)
  - Isaac Lab (RL framework)
  - Synthetic Data Generation
  - Robot Setup & Configuration
  - Sensors (Camera, LiDAR, IMU)
  - Python Scripting & API
  - Motion Planning
  - Digital Twin
  - Development Tools
  - And more...

## 🔧 Installation for OpenCode

### Step 1: Copy to Skills Directory

```bash
mkdir -p ~/.config/opencode/skills
cp -r isaac-sim-docs ~/.config/opencode/skills/
```

### Step 2: Verify Structure

```bash
cd ~/.config/opencode/skills/isaac-sim-docs
ls -la
# Should see: SKILL.md, query_docs.py, isaac-sim-docs-index.json, docs/, etc.
```

### Step 3: Test

```bash
python3 query_docs.py "installation"
```

### Step 4: Configure OpenCode

Add to your OpenCode configuration to load the skill:

```yaml
# ~/.config/opencode/opencode.yaml
skills:
  - path: ~/.config/opencode/skills/isaac-sim-docs
    auto_load: true
```

Or use inline:

```
/skill isaac-sim-docs query="ros2 camera" action=search
```

## 💡 Usage in Agents

### System Prompt Integration

Add to your agent's system prompt:

```
You have access to the isaac-sim-docs skill which provides access to 
NVIDIA Isaac Sim 5.1.0 documentation (305 files, 30 categories).

When users ask about:
- Installing or setting up Isaac Sim
- ROS/ROS2 integration
- Robot simulation and setup
- Sensors and cameras
- Synthetic data generation
- Isaac Lab (reinforcement learning)
- Python scripting
- Motion planning
- Digital twins

Use the isaac-sim-docs skill to find relevant documentation:
- Action: "search" - Find relevant documents
- Action: "get_content" - Retrieve full document
- Action: "list_category" - Browse by topic
- Action: "list_categories" - See all available topics

Example:
/skill isaac-sim-docs query="URDF import" action=search
```

### Agent Code Example

```python
import sys
sys.path.insert(0, '~/.config/opencode/skills/isaac-sim-docs')

from query_docs import query_docs

class MyAgent:
    def handle_query(self, user_input):
        # Search for relevant docs
        result = query_docs(user_input, action="search", max_results=3)
        
        if result.get("results"):
            # Get most relevant document
            best_doc = result["results"][0]
            content_result = query_docs(best_doc["path"], action="get_content")
            
            # Use content to answer user
            return self.generate_response(user_input, content_result["content"])
        else:
            return "I couldn't find documentation about that topic."
```

## 🔍 Search Features

### Semantic Search

The skill uses multiple strategies:
1. **Keyword matching** - Matches search terms in titles and headings
2. **Category filtering** - Groups results by topic
3. **Relevance scoring** - Ranks by match quality
4. **Suggestion system** - Corrects typos and suggests alternatives

### Example Searches

```python
# Find installation guides
query_docs("install ubuntu workstation")

# Find ROS tutorials
query_docs("ros2 navigation slam")

# Find sensor info
query_docs("camera lidar sensor configuration")

# Find robot setup
query_docs("URDF import robot configuration")

# Find Isaac Lab
query_docs("reinforcement learning isaac lab policy")

# Find synthetic data
query_docs("replicator synthetic data generation")
```

## 📈 Performance

- **Index Load Time**: <0.1 seconds
- **Search Time**: <0.01 seconds
- **Memory Usage**: ~5MB for index
- **File Access**: On-demand when retrieving content

## 🔄 Updating Documentation

If Isaac Sim releases new documentation:

1. Re-download:
```bash
python3 download_isaac_sim_docs_complete.py
```

2. Rebuild index:
```bash
cd ~/.config/opencode/skills/isaac-sim-docs
python3 build_index.py
```

3. Restart your agent

## 📝 Skill Definition (skill.yaml)

```yaml
name: isaac-sim-docs
version: 1.0.0
description: Query NVIDIA Isaac Sim 5.1.0 documentation
parameters:
  - name: query
    type: string
    required: true
  - name: action
    type: string
    default: search
    enum: [search, get_content, list_category, list_categories]
  - name: max_results
    type: integer
    default: 10
```

## 🎯 Common Use Cases

### 1. Installation Help
```
User: How do I install Isaac Sim?
→ query_docs("install workstation requirements", action="search")
```

### 2. Tutorial Discovery
```
User: Show me ROS 2 tutorials
→ query_docs("ros2 tutorial navigation camera", action="search")
```

### 3. Code Examples
```
User: How to create a camera in Python?
→ query_docs("camera python scripting", action="search")
→ query_docs("python_scripting/environment_setup.md", action="get_content")
```

### 4. Troubleshooting
```
User: My URDF import isn't working
→ query_docs("URDF import troubleshooting", action="search")
```

### 5. Feature Exploration
```
User: What sensors are supported?
→ query_docs("sensor camera lidar imu", action="search")
→ query_docs("sensors", action="list_category")
```

## 🔗 File Structure

```
isaac-sim-docs/
├── skill.yaml                    # Skill definition
├── query_docs.py                 # Query interface
├── build_index.py                # Index builder
├── isaac-sim-docs-index.json     # Search index
├── isaac-sim-5.1.0-docs-md/      # Documentation symlink
│   ├── index.md
│   ├── installation/
│   ├── ros2_tutorials/
│   ├── sensors/
│   └── ... (300+ files)
├── agent_example.py              # Example agent
├── README.md                     # Overview
├── USAGE.md                      # Detailed guide
└── SUMMARY.md                    # This file
```

## 🎓 Learning Resources

1. **README.md** - Start here for overview
2. **USAGE.md** - Detailed examples and workflows
3. **agent_example.py** - Working agent implementation
4. **skill.yaml** - OpenCode integration spec

## 🤝 Integration Examples

### OpenCode Agent
```
[User] How do I set up a camera in Isaac Sim?

[Agent] I'll search the Isaac Sim documentation for you.

/skill isaac-sim-docs query="camera setup python" action=search

[Skill] Found:
1. Camera Sensors
2. ROS 2 Cameras
3. Python Scripting - Environment Setup

[Agent] Let me get the camera sensor documentation:

/skill isaac-sim-docs query="sensors/isaacsim_sensors_camera.md" action=get_content

[Agent] Based on the documentation, here's how to set up a camera...
```

### Standalone Script
```python
#!/usr/bin/env python3
from skills.isaac_sim_docs.query_docs import query_docs

def answer_question(question):
    results = query_docs(question, action="search")
    # Process and return answer...

if __name__ == "__main__":
    while True:
        q = input("Ask about Isaac Sim: ")
        print(answer_question(q))
```

## ⚠️ Requirements

- Python 3.7+
- Standard library only (json, re, os, pathlib, difflib)
- Documentation files (isaac-sim-5.1.0-docs-md/)
- Index file (isaac-sim-docs-index.json)

## 📄 License

Documentation: © NVIDIA Corporation
Skill: Created for AI agent integration

## 🆘 Troubleshooting

**"Index not found"**
- Ensure isaac-sim-docs-index.json exists
- Run build_index.py if needed

**"File not found"**
- Check isaac-sim-5.1.0-docs-md/ symlink points to correct location
- Verify documentation files exist

**"No results"**
- Try different keywords
- Use list_categories to see available topics
- Check spelling

**"Import error"**
- Ensure running from skill directory
- Add to PYTHONPATH if importing from elsewhere

## ✨ Summary

This skill provides:
- ✅ Fast semantic search across 305 documents
- ✅ Full content retrieval
- ✅ Category browsing
- ✅ Suggestion/correction system
- ✅ Easy OpenCode integration
- ✅ Python API for custom agents
- ✅ Example implementations
- ✅ Comprehensive documentation

**Ready to use!** Just copy to your skills directory and start querying.

---

**Created**: 2026-02-12
**Version**: 1.0.0
**Status**: Production Ready
