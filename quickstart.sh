#!/bin/bash

echo "=========================================="
echo "Isaac Sim Docs Skill - Quick Start"
echo "=========================================="
echo ""

python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $python_version"

if [ ! -f "isaac_sim_docs/query_docs.py" ]; then
    echo "✗ Error: Please run this script from the project root directory"
    exit 1
fi

echo "✓ Found skill files"

echo ""
echo "Testing skill..."
python3 -c "from isaac_sim_docs import query_docs; print('✓ Import successful')"

echo ""
echo "Running test query..."
python3 isaac_sim_docs/query_docs.py "installation"

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "  1. Try: python3 isaac_sim_docs/query_docs.py 'ros2 navigation'"
echo "  2. Read: cat README.md"
echo "  3. Install: cp -r isaac-sim-docs ~/.config/opencode/skills/"
echo ""
echo "For OpenCode integration, see README.md"
