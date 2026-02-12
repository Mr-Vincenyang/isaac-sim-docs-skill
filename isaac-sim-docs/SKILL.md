---
name: isaac-sim-docs
description: Query NVIDIA Isaac Sim 5.1.0 documentation including installation guides, ROS 2 integration, sensor setup, robot configuration, and Python API references for robotics simulation development
license: MIT
compatibility: opencode
metadata:
  audience: robotics-developers
  workflow: documentation
  topic: isaac-sim nvidia robotics simulation
---

# Isaac Sim Documentation Skill

## What I do

I provide instant access to NVIDIA Isaac Sim 5.1.0 documentation through semantic search and content retrieval. I can help you:
- Find relevant documentation for your robotics simulation tasks
- Retrieve complete tutorial content and code examples
- Browse documentation by category (installation, ROS 2, sensors, robots, etc.)
- Get code snippets and configuration examples

## When to use me

Use this skill when users ask about:
- Installing or setting up Isaac Sim (workstation, container, cloud)
- ROS 2 integration and navigation tutorials
- Robot configuration and URDF import
- Sensor setup (camera, lidar, IMU)
- Python scripting and core APIs
- Synthetic data generation with Replicator
- Isaac Lab reinforcement learning
- Motion planning (RMPflow, cuRobo)
- Digital twin applications
- Troubleshooting Isaac Sim issues

## How to use me

### Search for documentation
```
/skill isaac-sim-docs query="ros2 navigation" action=search
```

### Get full document content
```
/skill isaac-sim-docs query="installation/quick-install.md" action=get_content
```

### List all categories
```
/skill isaac-sim-docs query="" action=list_categories
```

### Browse specific category
```
/skill isaac-sim-docs query="Sensors" action=list_category
```

## Available categories

- **Installation & Setup** (20 docs) - Installation guides for all platforms
- **ROS 2** (33 docs) - Complete ROS 2 integration tutorials
- **Isaac Lab** (8 docs) - Reinforcement learning framework
- **Sensors** (20 docs) - Camera, lidar, IMU sensors
- **Robot Setup** (25 docs) - URDF import and configuration
- **Robot Simulation** (15 docs) - Controllers and motion planning
- **Synthetic Data Generation** (22 docs) - Replicator tutorials
- **Python Scripting** (10 docs) - Core APIs and examples
- **Motion Planning** (15 docs) - RMPflow, cuRobo, trajectory
- **Digital Twin** (10 docs) - Warehouse logistics, Cortex
- **+ 20 more categories** - Full documentation coverage

## Examples

### Example 1: Find ROS 2 Navigation Tutorial
```
User: How do I set up ROS 2 navigation in Isaac Sim?

Assistant: Let me search for ROS 2 navigation documentation...

/skill isaac-sim-docs query="ros2 navigation tutorial" action=search

I found relevant documentation:
1. ROS 2 Navigation - Main tutorial for Nav2 integration
2. Multiple Robot ROS 2 Navigation - Multi-robot coordination
3. Navigation with Block World - Practical example

Would you like me to show the full ROS 2 Navigation tutorial?
```

### Example 2: Get Camera Setup Guide
```
User: I need information about setting up cameras in Isaac Sim

/skill isaac-sim-docs query="camera sensor python" action=search

Found 5 relevant documents:
1. Camera Sensors - RTX camera setup and configuration
2. ROS 2 Cameras - ROS 2 camera bridge
3. Depth Sensors - RGB-D camera setup

Which topic would you like to explore in detail?
```

### Example 3: Installation Help
```
User: How do I install Isaac Sim on Linux?

/skill isaac-sim-docs query="install ubuntu workstation" action=search

I found several installation guides:
1. Workstation Installation - Complete Linux installation
2. Quick Install - Fast setup for demos
3. System Requirements - Hardware specifications

The Workstation Installation guide covers:
- Prerequisites and dependencies
- Step-by-step installation process
- Post-installation setup
```

## Parameters

### query
The search query or file path to look up.

### action (optional)
Action to perform:
- `search` - Find relevant documents (default)
- `get_content` - Retrieve full document
- `list_category` - List files in a category
- `list_categories` - List all categories

### max_results (optional)
Maximum number of results to return (default: 10)

## Tips for best results

1. **Be specific**: "ros2 camera publisher" works better than "camera"
2. **Use keywords**: Include relevant terms like "tutorial", "API", "configuration"
3. **Browse categories**: Use list_categories to see all available topics
4. **Check suggestions**: The skill provides similar terms for typos

## Integration with agents

This skill can be used programmatically:

```python
from query_docs import query_docs

# Search
result = query_docs("URDF import robot", action="search")
for item in result["results"][:5]:
    print(f"{item['title']}: {item['path']}")

# Get content
doc = query_docs("robot_setup/assemble_robots.md", action="get_content")
print(doc["content"][:500])
```

## Documentation source

This skill provides access to NVIDIA Isaac Sim 5.1.0 official documentation:
- Online: https://docs.isaacsim.omniverse.nvidia.com/5.1.0/
- Local: 305 indexed markdown documents
- Categories: 30 topics
- Coverage: Complete API references, tutorials, and guides
