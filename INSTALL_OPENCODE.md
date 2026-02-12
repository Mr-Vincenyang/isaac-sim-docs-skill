# Isaac Sim Documentation Skill - Installation Guide

## OpenCode Skill Installation

This skill follows the OpenCode SKILL.md format for reusable agent behaviors.

### Quick Install

#### For OpenCode Global Installation

```bash
# 1. Create skill directory
mkdir -p ~/.config/opencode/skills/isaac-sim-docs

# 2. Copy skill files
cp -r isaac-sim-docs/* ~/.config/opencode/skills/isaac-sim-docs/

# 3. Create documentation symlink
cd ~/.config/opencode/skills/isaac-sim-docs
ln -s /path/to/isaac-sim-5.1.0-docs-md docs

# 4. Restart OpenCode completely (Cmd+Q)
```

#### For Project-Level Installation

```bash
# Create in your project
mkdir -p .opencode/skills/isaac-sim-docs
cp isaac-sim-docs/* .opencode/skills/isaac-sim-docs/
ln -s /path/to/isaac-sim-5.1.0-docs-md .opencode/skills/isaac-sim-docs/docs
```

### Skill Format

This skill uses the correct OpenCode format with SKILL.md:

```markdown
---
name: isaac-sim-docs
description: Query NVIDIA Isaac Sim 5.1.0 documentation...
license: MIT
compatibility: opencode
metadata:
  topic: isaac-sim robotics simulation
---

# Isaac Sim Documentation Skill

## What I do
Provide access to Isaac Sim 5.1.0 documentation...

## How to use me
/skill isaac-sim-docs query="ros2 navigation" action=search
```

### Required Files

```
~/.config/opencode/skills/isaac-sim-docs/
├── SKILL.md                    # ✅ REQUIRED - Skill definition
├── query_docs.py               # ✅ REQUIRED - Query interface
├── isaac-sim-docs-index.json  # ✅ REQUIRED - Search index
├── build_index.py              # OPTIONAL - Index builder
└── docs -> /path/to/docs      # ✅ REQUIRED - Documentation symlink
```

### Usage in OpenCode

```bash
# Search documentation
/skill isaac-sim-docs query="ros2 navigation" action=search

# Get document content
/skill isaac-sim-docs query="installation/quick-install.md" action=get_content

# List categories
/skill isaac-sim-docs query="" action=list_categories

# Browse category
/skill isaac-sim-docs query="Sensors" action=list_category
```

### Troubleshooting

#### Skill Not Showing
1. Verify SKILL.md exists in the correct location
2. Check file permissions: `chmod -R 755 ~/.config/opencode/skills/`
3. Completely restart OpenCode (Cmd+Q)

#### Documentation Not Found
1. Check docs symlink: `ls -la ~/.config/opencode/skills/isaac-sim-docs/docs`
2. Recreate symlink if broken

#### Old Config Active
1. Completely quit OpenCode (Cmd+Q)
2. Wait 10 seconds
3. Restart OpenCode

### Documentation Coverage

- **305 documents** across **30 categories**
- Topics: Installation, ROS 2, Isaac Lab, Sensors, Robots, Python APIs, etc.
- Search speed: <10ms
- No external dependencies (standard library only)

### Support

- GitHub: [isaac-sim-docs-skill](https://github.com/yourusername/isaac-sim-docs-skill)
- Isaac Sim Docs: https://docs.isaacsim.omniverse.nvidia.com/5.1.0/
