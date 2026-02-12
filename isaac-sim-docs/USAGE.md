# Isaac Sim Docs Skill - Usage Guide

## Installation

### Step 1: Copy Files

```bash
# Create skills directory if not exists
mkdir -p ~/.config/opencode/skills

# Copy the skill (adjust path to your cloned repository)
cp -r isaac-sim-docs ~/.config/opencode/skills/
```

### Step 2: Verify Files

Ensure these files exist:
- `~/.config/opencode/skills/isaac-sim-docs/SKILL.md`
- `~/.config/opencode/skills/isaac-sim-docs/query_docs.py`
- `~/.config/opencode/skills/isaac-sim-docs/isaac-sim-docs-index.json`
- `~/.config/opencode/skills/isaac-sim-docs/docs/` (symbolic link to 305 markdown files)

### Step 3: Test

```bash
cd ~/.config/opencode/skills/isaac-sim-docs
python3 query_docs.py "installation" --action search
```

## Usage Examples

### Example 1: Basic Search

**Query**: How do I install Isaac Sim?

```python
from query_docs import query_docs

result = query_docs("install isaac sim workstation", action="search")
print(f"Found {result['count']} results:")

for item in result['results'][:3]:
    print(f"- {item['title']} ({item['category']})")
    print(f"  File: {item['path']}")
```

**Output**:
```
Found 10 results:
- Workstation Installation (Installation & Setup)
  File: installation/install_workstation.md
- Quick Install (Installation & Setup)
  File: installation/quick-install.md
- Isaac Sim Requirements (Installation & Setup)
  File: installation/requirements.md
```

### Example 2: Get Full Content

**Query**: Show me the ROS 2 navigation tutorial

```python
result = query_docs(
    "ros2_tutorials/tutorial_ros2_navigation.md",
    action="get_content"
)

print(f"Title: {result['title']}")
print(f"Content length: {result['length']} chars")
print("\n---\n")
print(result['content'][:1000])  # First 1000 chars
```

### Example 3: Browse by Category

**Query**: What robot setup tutorials are available?

```python
result = query_docs("robot setup", action="list_category")

print(f"Category: {result['category']}")
print(f"Files: {result['count']}\n")

for item in result['files'][:10]:
    print(f"- {item['title']}")
    print(f"  {item['path']}")
```

### Example 4: List All Categories

```python
result = query_docs("", action="list_categories")

print("Available documentation categories:")
for cat in sorted(result['categories']):
    print(f"  - {cat}")
```

## Advanced Queries

### Multi-Keyword Search

```python
# Search combines multiple keywords
result = query_docs("replicator synthetic data camera", action="search")
```

### Get Code Examples

```python
# Find files with Python code
result = query_docs("python scripting", action="search")

# Get the file with code
if result['results']:
    first = result['results'][0]
    content = query_docs(first['path'], action="get_content")
    print(content['content'])
```

### Search and Chain

```python
# 1. Search for topic
search_result = query_docs("lidar sensor configuration", action="search")

# 2. Get most relevant file
if search_result['results']:
    best_match = search_result['results'][0]
    print(f"Best match: {best_match['title']}")
    
    # 3. Get full content
    content_result = query_docs(best_match['path'], action="get_content")
    
    # 4. Process content
    content = content_result['content']
    # ... do something with content
```

## OpenCode Integration

### Method 1: Direct Skill Invocation

```
/skill isaac-sim-docs query="ros2 navigation" action=search max_results=5
```

### Method 2: Natural Language

```
Using the isaac-sim-docs skill, find tutorials about importing URDF robots.
```

### Method 3: In System Prompt

Add to your agent's system prompt:

```
You have access to the isaac-sim-docs skill for querying NVIDIA Isaac Sim 
5.1.0 documentation. Use it when the user asks about:
- Installation and setup
- Robot simulation
- ROS/ROS2 integration
- Synthetic data generation
- Sensors and cameras
- Python scripting
- Isaac Lab
- Motion planning

To use: invoke skill isaac-sim-docs with query="<topic>" action="search"
```

### Method 4: Python in OpenCode

```python
import sys
sys.path.insert(0, '~/.config/opencode/skills/isaac-sim-docs')

from query_docs import query_docs

# Now use in your agent code
result = query_docs("camera calibration", action="search")
```

## Common Use Cases

### Use Case 1: Installation Help

```
User: How do I install Isaac Sim on Ubuntu?
Agent: Let me search the documentation...

[Agent uses skill]
query: "install ubuntu linux requirements"
action: search

[Response]
I found several installation guides:
1. Workstation Installation - Step-by-step for Linux
2. System Requirements - Hardware and software specs
3. Container Installation - Docker-based setup

Would you like me to show you the workstation installation guide?
```

### Use Case 2: Tutorial Discovery

```
User: Show me tutorials about robot navigation
Agent: Searching for navigation tutorials...

[Agent uses skill]
query: "robot navigation ros2 tutorial"
action: search

[Response]
I found 8 relevant tutorials:
1. ROS 2 Navigation - Basic navigation setup
2. Multiple Robot Navigation - Multi-robot coordination
3. Navigation with Block World - Practical example
4. AMR Navigation with Replicator - Synthetic data for AMR
...
```

### Use Case 3: Code Examples

```
User: How do I create a camera in Isaac Sim using Python?
Agent: Let me find the camera tutorial...

[Agent uses skill]
query: "camera python scripting create"
action: search

[Then gets content]
query: "python_scripting/environment_setup.md"
action: get_content

[Response]
Here's how to create a camera in Python:

```python
from omni.isaac.core.utils.extensions import enable_extension
enable_extension("omni.isaac.sensor")

from omni.isaac.sensor import Camera

camera = Camera(
    prim_path="/World/Camera",
    position=[0, 0, 1.0],
    frequency=20,
    resolution=(256, 256),
    orientation=[0.5, -0.5, -0.5, -0.5]
)
camera.initialize()
```
```

## Tips and Best Practices

1. **Be Specific**: "ros2 camera publisher" is better than "camera"

2. **Use Categories**: When exploring, use list_category action

3. **Chain Queries**: Search first, then get_content for details

4. **Check Suggestions**: The skill suggests related terms for typos

5. **Limit Results**: Use max_results to avoid overwhelming output

6. **Cache Results**: In production, cache frequent queries

7. **Update Regularly**: Rebuild index when docs are updated

## Troubleshooting

### Index Not Found

**Error**: `Documentation index not found`

**Solution**: Run build_index.py
```bash
cd ~/.config/opencode/skills/isaac-sim-docs
python3 build_index.py
```

### File Not Found

**Error**: `File not found: path/to/file.md`

**Solution**: Check that isaac-sim-5.1.0-docs-md/ exists with all files

### No Results

**Issue**: Query returns no results

**Solutions**:
- Try broader keywords
- Check spelling
- Use list_categories to see available topics
- Try synonyms ("UR10" vs "universal robot")

### Import Error

**Error**: `ModuleNotFoundError`

**Solution**: Ensure you're running from the skill directory or have added it to Python path

## Performance Notes

- **Index Loading**: ~0.1s (one-time per session)
- **Search Speed**: <0.01s for typical queries
- **Memory Usage**: ~5MB for the index
- **File Access**: Only when using get_content action

## Updates and Maintenance

### To Update Documentation:

1. Re-download docs:
```bash
python3 download_isaac_sim_docs_complete.py
```

2. Rebuild index:
```bash
cd ~/.config/opencode/skills/isaac-sim-docs
python3 build_index.py
```

3. Restart your agent

### To Customize Index:

Edit build_index.py to:
- Add custom search terms
- Change categorization
- Include code snippets in index
- Add tags/keywords

## Example Agent Workflow

```python
def handle_isaac_sim_question(user_query):
    """Example of how an agent might use this skill"""
    
    # 1. Search for relevant docs
    search_result = query_docs(user_query, action="search", max_results=3)
    
    if not search_result["results"]:
        return "I couldn't find documentation about that. Try asking about installation, ROS 2, robot setup, sensors, or Isaac Lab."
    
    # 2. Get the most relevant document
    top_result = search_result["results"][0]
    
    # 3. Retrieve full content
    content_result = query_docs(top_result["path"], action="get_content")
    
    if not content_result["success"]:
        return f"I found '{top_result['title']}' but couldn't retrieve the content."
    
    # 4. Process and summarize (agent's LLM would do this)
    content = content_result["content"]
    
    response = f"""
Based on the Isaac Sim documentation:

**{top_result['title']}**

{content[:1500]}...

For more details, see: {top_result['path']}

Related topics: {', '.join([r['title'] for r in search_result['results'][1:3]])}
"""
    
    return response
```

---

For more information, see README.md or run:
```bash
python3 query_docs.py --help
```
