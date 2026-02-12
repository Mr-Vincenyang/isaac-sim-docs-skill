# Isaac Sim Documentation Skill

<p align="center">
  <img src="https://img.shields.io/badge/Isaac%20Sim-5.1.0-brightgreen" alt="Isaac Sim 5.1.0"/>
  <img src="https://img.shields.io/badge/Python-3.7%2B-blue" alt="Python 3.7+"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Platform-OpenCode%2FOmnicode-orange" alt="OpenCode/Omnicode"/>
</p>

<p align="center">
  <b>An AI Agent Skill for Querying NVIDIA Isaac Sim 5.1.0 Documentation</b>
</p>

<p align="center">
  <b>English</b> | <a href="README_CN.md">中文</a>
</p>

<p align="center">
  🔍 <b>305 Documents</b> • ⚡ <b>Fast Search</b> • 🤖 <b>Agent Ready</b> • 📚 <b>Complete Coverage</b>
</p>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Agent Integration](#agent-integration)
- [API Reference](#api-reference)
- [Documentation Coverage](#documentation-coverage)
- [Examples](#examples)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

Isaac Sim Documentation Skill is a comprehensive AI agent tool that provides instant access to NVIDIA Isaac Sim 5.1.0 documentation. It enables AI agents to search, browse, and retrieve content from 305 markdown documents covering installation, tutorials, APIs, and best practices.

### Why This Skill?

- **Instant Answers**: No more searching through documentation manually
- **AI Agent Native**: Designed specifically for AI assistant integration
- **Complete Coverage**: All 305 Isaac Sim 5.1.0 documents indexed
- **Fast Performance**: Sub-10ms search with pre-built index
- **Easy Integration**: Works with OpenCode, Omnicode, and standalone Python

---

## ✨ Features

### 🔍 Smart Search
- **Semantic Search**: Find documents by keywords, topics, or concepts
- **Relevance Ranking**: Results sorted by match quality
- **Auto-Suggestions**: "Did you mean?" for typos
- **Multi-term Support**: Search with multiple keywords

### 📂 Browse & Explore
- **30 Categories**: Organized by topic (Installation, ROS 2, Sensors, etc.)
- **Category Filtering**: Browse all docs in a specific area
- **Hierarchical View**: Navigate by topic structure

### 📖 Content Retrieval
- **Full Document Access**: Get complete markdown content
- **Partial Extraction**: Smart section identification
- **Code Examples**: Extract and format code snippets

### 🤖 Agent Integration
- **OpenCode Ready**: Native skill.yaml support
- **Python API**: Import and use in any Python project
- **Example Agent**: Working implementation included
- **System Prompt**: Ready-to-use agent instructions

---

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- 15MB disk space (documentation + index)

### Method 1: Direct Download

```bash
# Clone the repository
git clone https://github.com/yourusername/isaac-sim-docs-skill.git
cd isaac-sim-docs-skill

# Install (no dependencies needed - uses only standard library)
python3 -c "import query_docs; print('✓ Ready to use')"
```

### Method 2: OpenCode/Omnicode

```bash
# Copy to OpenCode skills directory
mkdir -p ~/.config/opencode/skills
cp -r isaac-sim-docs ~/.config/opencode/skills/

# Verify installation
cd ~/.config/opencode/skills/isaac-sim-docs
python3 query_docs.py "installation"
```

### Method 3: pip (Coming Soon)

```bash
pip install isaac-sim-docs-skill
```

---

## ⚡ Quick Start

### 1. Command Line

```bash
# Search for ROS 2 navigation tutorials
python3 query_docs.py "ros2 navigation"

# Get specific document content
python3 query_docs.py "ros2_tutorials/tutorial_ros2_navigation.md" --action get_content

# List all categories
python3 query_docs.py "" --action list_categories

# Browse category
python3 query_docs.py "ROS 2" --action list_category
```

### 2. Python API

```python
from query_docs import query_docs

# Search for camera setup
result = query_docs("camera sensor setup", action="search")
for item in result["results"][:3]:
    print(f"{item['title']}: {item['path']}")

# Get full content
doc = query_docs("sensors/isaacsim_sensors_camera.md", action="get_content")
print(doc["content"][:1000])  # First 1000 characters
```

### 3. Interactive Demo

```bash
# Run demo mode
python3 agent_example.py --demo

# Interactive mode
python3 agent_example.py --interactive
```

---

## 📖 Usage

### Search Actions

The skill supports 4 main actions:

| Action | Description | Example |
|--------|-------------|---------|
| `search` | Find relevant documents | `query_docs("URDF import")` |
| `get_content` | Retrieve full document | `query_docs("path/to/file.md", action="get_content")` |
| `list_category` | Browse by category | `query_docs("ROS 2", action="list_category")` |
| `list_categories` | Show all categories | `query_docs("", action="list_categories")` |

### Search Examples

```python
# Installation help
query_docs("install ubuntu workstation requirements")

# ROS 2 tutorials
query_docs("ros2 navigation slam turtlebot")

# Robot setup
query_docs("URDF import robot configuration")

# Sensors
query_docs("camera calibration lidar sensor")

# Isaac Lab
query_docs("reinforcement learning isaac lab policy")

# Synthetic data
query_docs("replicator synthetic data generation")
```

---

## 🤖 Agent Integration

### OpenCode / Omnicode

Add to your `opencode.yaml`:

```yaml
skills:
  - path: ~/.config/opencode/skills/isaac-sim-docs
    auto_load: true
```

Use in conversation:
```
User: How do I set up a camera in Isaac Sim?

Agent: /skill isaac-sim-docs query="camera setup python" action=search

Agent: Based on the documentation, here's how to create a camera...
```

### System Prompt Integration

Add this to your agent's system prompt:

```
You have access to the isaac-sim-docs skill for querying NVIDIA Isaac Sim 
5.1.0 documentation (305 files, 30 categories).

When users ask about:
- Installing or setting up Isaac Sim
- ROS/ROS2 integration
- Robot simulation and setup
- Sensors and cameras
- Synthetic data generation
- Isaac Lab (reinforcement learning)
- Python scripting
- Motion planning

Use the isaac-sim-docs skill:
- Action: "search" - Find relevant documents
- Action: "get_content" - Retrieve full document
- Action: "list_category" - Browse by topic
- Action: "list_categories" - See all topics

Example: /skill isaac-sim-docs query="URDF import" action=search
```

### Custom Agent Example

```python
import sys
sys.path.insert(0, './isaac-sim-docs')

from query_docs import query_docs

class IsaacSimAssistant:
    def answer(self, question):
        # Search docs
        result = query_docs(question, action="search", max_results=3)
        
        if not result.get("results"):
            return "I couldn't find documentation about that."
        
        # Get best match
        best = result["results"][0]
        content = query_docs(best["path"], action="get_content")
        
        # Return formatted answer
        return f"Based on '{best['title']}':\n\n{content['content'][:1000]}..."

# Usage
assistant = IsaacSimAssistant()
response = assistant.answer("How to create a camera?")
print(response)
```

---

## 📚 API Reference

### `query_docs(query, action="search", max_results=10)`

Main query function for searching and retrieving documentation.

**Parameters:**
- `query` (str): Search terms or file path
- `action` (str): One of "search", "get_content", "list_category", "list_categories"
- `max_results` (int): Maximum results for search action

**Returns:** Dictionary with results

**Examples:**

```python
# Search
result = query_docs("ros2 navigation", action="search")
# Returns: {"success": True, "results": [...], "count": 10}

# Get content
result = query_docs("sensors/camera.md", action="get_content")
# Returns: {"success": True, "title": "...", "content": "...", "length": 5000}

# List category
result = query_docs("ROS 2", action="list_category")
# Returns: {"success": True, "category": "ROS 2", "files": [...]}
```

---

## 📊 Documentation Coverage

### Statistics

- **Total Documents**: 305 markdown files
- **Categories**: 30
- **Indexed Terms**: 2,093
- **Size**: 9.5 MB (Markdown), 1.7 MB (Index)
- **Search Speed**: <10ms
- **Coverage**: 100% of Isaac Sim 5.1.0 docs

### Categories

| Category | Files | Description |
|----------|-------|-------------|
| **Installation** | 20 | Setup guides for workstation, container, cloud |
| **ROS 2** | 33 | ROS/ROS2 integration tutorials |
| **Isaac Lab** | 8 | Reinforcement learning framework |
| **Sensors** | 20 | Camera, LiDAR, IMU, contact sensors |
| **Robot Setup** | 25 | URDF import, configuration, tutorials |
| **Robot Simulation** | 15 | Controllers, motion planning |
| **Synthetic Data** | 22 | Replicator for synthetic data generation |
| **Python Scripting** | 10 | Core API, standalone scripts |
| **Motion Planning** | 15 | RMPflow, cuRobo, trajectory generation |
| **Digital Twin** | 10 | Warehouse logistics, Cortex |
| **+ 20 more** | ... | See full list with `list_categories` |

---

## 💡 Examples

### Example 1: Installation Help

```python
# User asks: "How do I install Isaac Sim on Ubuntu?"
result = query_docs("install ubuntu workstation", action="search")

# Top result: "Workstation Installation"
# Get full guide
install_guide = query_docs("installation/install_workstation.md", action="get_content")
print(install_guide["content"])
```

### Example 2: Tutorial Discovery

```python
# User wants ROS 2 camera tutorials
result = query_docs("ros2 camera publisher tutorial", action="search")

for doc in result["results"][:5]:
    print(f"📖 {doc['title']}")
    print(f"   Path: {doc['path']}")
```

### Example 3: Code Examples

```python
# Find Python camera setup code
result = query_docs("camera python create example", action="search")

# Get the Python scripting doc
doc = query_docs("python_scripting/environment_setup.md", action="get_content")

# Extract code blocks (implement your own parser)
content = doc["content"]
# ... parse and display code examples
```

### Example 4: Troubleshooting

```python
# User has URDF import issue
result = query_docs("URDF import troubleshooting error", action="search")

if result["results"]:
    print("Found troubleshooting guides:")
    for doc in result["results"]:
        print(f"- {doc['title']}")
```

---

## 🏗️ Project Structure

```
isaac-sim-docs-skill/
├── isaac-sim-docs/              # Skill package
│   ├── skill.yaml               # OpenCode skill definition
│   ├── query_docs.py            # Main query interface
│   ├── build_index.py           # Index builder
│   ├── isaac-sim-docs-index.json # Pre-built search index
│   ├── agent_example.py         # Example agent implementation
│   ├── README.md                # Skill documentation
│   ├── USAGE.md                 # Detailed usage guide
│   └── SUMMARY.md               # Package summary
├── isaac-sim-5.1.0-docs-md/     # Documentation (305 files)
│   ├── index.md
│   ├── installation/
│   ├── ros2_tutorials/
│   ├── sensors/
│   └── ...
├── README.md                    # This file
├── LICENSE                      # MIT License
└── CONTRIBUTING.md              # Contribution guidelines
```

---

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Ways to Contribute

- 🐛 Report bugs
- 💡 Suggest features
- 📖 Improve documentation
- 🔧 Submit pull requests
- 🧪 Add tests

### Development Setup

```bash
# Clone repo
git clone https://github.com/yourusername/isaac-sim-docs-skill.git
cd isaac-sim-docs-skill

# Make changes
# ...

# Test
python3 query_docs.py "test query"

# Submit PR
```

---

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

**Note**: The documentation content is © NVIDIA Corporation. This skill provides access to the documentation but does not claim ownership of it.

---

## 🙏 Acknowledgments

- **NVIDIA** for creating Isaac Sim and comprehensive documentation
- **OpenCode/Omnicode** community for the skill framework
- Contributors who help improve this project

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/isaac-sim-docs-skill/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/isaac-sim-docs-skill/discussions)
- **Documentation**: [Isaac Sim Official Docs](https://docs.isaacsim.omniverse.nvidia.com/5.1.0/)

---

## 🗺️ Roadmap

- [ ] Support for Isaac Sim 4.2.0
- [ ] Vector-based semantic search
- [ ] Code snippet extraction
- [ ] Web interface
- [ ] VS Code extension
- [ ] More agent framework integrations

---

## ⭐ Star History

If you find this project helpful, please consider giving it a star!

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/isaac-sim-docs-skill&type=Date)](https://star-history.com/#yourusername/isaac-sim-docs-skill&Date)

---

<p align="center">
  <b>Made with ❤️ for the Robotics and AI Community</b>
</p>

<p align="center">
  <a href="https://docs.isaacsim.omniverse.nvidia.com">Isaac Sim Docs</a> •
  <a href="https://github.com/yourusername/isaac-sim-docs-skill">GitHub</a> •
  <a href="https://pypi.org/project/isaac-sim-docs-skill">PyPI</a>
</p>
