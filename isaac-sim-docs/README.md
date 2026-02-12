# Isaac Sim 5.1.0 Documentation Skill

An OpenCode/Omnicode skill for querying NVIDIA Isaac Sim 5.1.0 documentation.

## Overview

This skill enables AI agents to search, browse, and retrieve content from the complete Isaac Sim 5.1.0 documentation (305 files, 9.5MB).

## What is Isaac Sim?

NVIDIA Isaac Sim is a robotics simulation platform built on Omniverse that enables:
- Robot simulation with realistic physics
- Synthetic data generation for AI training
- ROS/ROS2 integration
- Reinforcement learning with Isaac Lab
- Digital twin creation

## Installation

1. Copy this skill directory to your OpenCode skills folder:
```bash
cp -r skills/isaac-sim-docs ~/.config/opencode/skills/
```

2. Ensure you have the documentation files:
   - `isaac-sim-5.1.0-docs-md/` - Markdown documentation
   - `isaac-sim-docs-index.json` - Search index

3. The skill is ready to use!

## File Structure

```
isaac-sim-docs/
├── SKILL.md                     # OpenCode skill definition
├── mcp_server.py                 # MCP server for skill integration
├── query_docs.py                 # Main query interface
├── build_index.py                # Index builder
├── isaac-sim-docs-index.json     # Pre-built search index
├── README.md                     # This file
├── USAGE.md                      # Detailed usage guide
└── docs/                         # Documentation (symbolic link)
```

## Quick Start

### Command Line Usage

```bash
# Search for topics
python3 query_docs.py "ros2 navigation"

# Get specific file content
python3 query_docs.py "ros2_tutorials/tutorial_ros2_navigation.md" --action get_content

# List categories
python3 query_docs.py "" --action list_categories

# Browse by category
python3 query_docs.py "robot setup" --action list_category
```

### In OpenCode

The skill can be invoked through the standard skill interface:

```
/skill isaac-sim-docs query="ros2 navigation" action=search
```

Or referenced in prompts:

```
Using the isaac-sim-docs skill, find information about setting up cameras in Isaac Sim.
```

## Available Categories

The documentation covers 30 categories:

- **Installation & Setup** - Quick install, workstation, container, cloud deployment
- **Getting Started** - Basic tutorials and examples
- **Isaac Lab** - Reinforcement learning framework
- **ROS 2** - 35+ tutorials for ROS integration
- **Synthetic Data Generation** - Replicator for synthetic data
- **Robot Setup** - URDF import, configuration, tutorials
- **Robot Simulation** - Controllers, motion planning
- **Sensors** - Cameras, LiDAR, IMU, contact sensors
- **Python Scripting** - Core API, standalone scripts
- **Motion Planning** - RMPflow, cuRobo, trajectory generation
- **Digital Twin** - Warehouse logistics, Cortex
- **Development Tools** - VS Code, debugging, profiling
- **USD** - Universal Scene Description
- **Reference** - API docs, glossary, performance guide

## Documentation Statistics

- **Total Files**: 305 markdown documents
- **Categories**: 30
- **Indexed Terms**: 2,093
- **Size**: 9.5 MB (Markdown version)
- **Original HTML**: 45 MB

## Key Features

1. **Semantic Search**: Find relevant docs by keywords
2. **Category Browsing**: Explore by topic
3. **Full Content Retrieval**: Get complete document text
4. **Suggestion System**: "Did you mean?" for typos
5. **Fast Performance**: Pre-indexed for instant results

## Example Use Cases

### 1. Find ROS 2 Navigation Setup
```
Query: "ros2 navigation"
Result: 10+ tutorials including multi-robot nav, SLAM, etc.
```

### 2. Get Camera Configuration
```
Query: "camera sensor setup"
Result: Camera tutorials, sensor configuration guides
```

### 3. Learn Isaac Lab
```
Query: "isaac lab reinforcement learning"
Result: RL tutorials, policy deployment guides
```

### 4. Import URDF Robot
```
Query: "urdf import"
Result: URDF import tutorials and best practices
```

## Building the Index

If you need to rebuild the index:

```bash
python3 build_index.py
```

This creates `isaac-sim-docs-index.json` from the markdown files.

## Integration with Agents

### Python Import

```python
from query_docs import query_docs

# Search
result = query_docs("ros2 navigation", action="search")
for item in result["results"][:3]:
    print(f"{item['title']}: {item['path']}")

# Get content
content = query_docs("path/to/file.md", action="get_content")
print(content["content"])
```

### OpenCode Integration

Add to your OpenCode skills configuration:

```yaml
skills:
  - path: ~/.config/opencode/skills/isaac-sim-docs
    auto_load: true
```

## Tips for Best Results

1. Use specific keywords ("ros2 camera" vs just "camera")
2. Try category browsing for exploration
3. Check suggestions for typos
4. Combine with file retrieval for deep dives

## Documentation Source

- **Online**: https://docs.isaacsim.omniverse.nvidia.com/5.1.0/
- **Local HTML**: `isaac-sim-5.1.0-docs/`
- **Local Markdown**: `isaac-sim-5.1.0-docs-md/` (recommended)

## License

Documentation copyright NVIDIA Corporation.
This skill is provided for AI agent integration.

## Updates

To update documentation:
1. Re-run `download_isaac_sim_docs_complete.py`
2. Re-run `build_index.py`
3. Restart your agent

---

**Version**: 1.0.0  
**Created**: 2026-02-12  
**Compatible with**: OpenCode, Omnicode, and standard Python
