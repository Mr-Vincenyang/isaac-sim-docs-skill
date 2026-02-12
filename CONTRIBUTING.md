# Contributing to Isaac Sim Documentation Skill

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## 🤝 Ways to Contribute

- **Report Bugs**: Submit issues for any bugs you encounter
- **Suggest Features**: Propose new features or improvements
- **Improve Documentation**: Help us improve README, docs, and comments
- **Submit Code**: Fix bugs or implement new features
- **Share Examples**: Add usage examples and tutorials
- **Review PRs**: Help review pull requests from other contributors

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- Git
- GitHub account

### Setup Development Environment

1. **Fork the Repository**
   ```bash
   # Click the "Fork" button on GitHub
   ```

2. **Clone Your Fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/isaac-sim-docs-skill.git
   cd isaac-sim-docs-skill
   ```

3. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/bug-description
   ```

4. **Test Your Setup**
   ```bash
   cd isaac-sim-docs
   python3 query_docs.py "test"
   ```

## 📝 Contribution Guidelines

### Reporting Bugs

When reporting bugs, please include:

- **Description**: Clear description of the bug
- **Steps to Reproduce**: Step-by-step instructions
- **Expected Behavior**: What you expected to happen
- **Actual Behavior**: What actually happened
- **Environment**: Python version, OS, etc.
- **Screenshots**: If applicable

Use the bug report template:
```markdown
**Bug Description**
A clear description of the bug

**To Reproduce**
Steps to reproduce:
1. Run '...'
2. Enter '...'
3. See error

**Expected Behavior**
What should happen

**Environment**
- Python version:
- OS:
- Skill version:

**Additional Context**
Any other context
```

### Suggesting Features

Feature requests should include:

- **Use Case**: Why is this feature needed?
- **Proposed Solution**: How should it work?
- **Alternatives**: Any alternative solutions considered?
- **Additional Context**: Screenshots, examples, etc.

### Code Contributions

#### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable names
- Add docstrings for functions
- Keep functions focused and small
- Comment complex logic

#### Commit Messages

Use conventional commits format:

```
feat: add vector search capability
fix: correct index loading error
docs: update README with examples
test: add unit tests for query_docs
refactor: optimize search algorithm
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Adding tests
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `chore`: Maintenance tasks

#### Pull Request Process

1. **Before Submitting**
   - [ ] Code follows style guidelines
   - [ ] All tests pass
   - [ ] Documentation updated
   - [ ] Commit messages are clear
   - [ ] Branch is up to date with main

2. **PR Description**
   ```markdown
   ## Description
   Brief description of changes

   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation
   - [ ] Refactoring

   ## Testing
   How was this tested?

   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Self-review completed
   - [ ] Documentation updated
   - [ ] No new warnings
   ```

3. **Review Process**
   - Maintainers will review within 48 hours
   - Address review comments
   - Once approved, maintainers will merge

## 🏗️ Project Structure

```
isaac-sim-docs-skill/
├── isaac-sim-docs/           # Main skill code
│   ├── query_docs.py         # Query interface
│   ├── build_index.py        # Index builder
│   ├── skill.yaml            # Skill definition
│   └── agent_example.py      # Example agent
├── isaac-sim-5.1.0-docs-md/  # Documentation
├── tests/                    # Test files
├── README.md
├── LICENSE
└── CONTRIBUTING.md          # This file
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python3 -m pytest tests/

# Run specific test
python3 -m pytest tests/test_query.py

# Run with coverage
python3 -m pytest tests/ --cov=isaac-sim-docs
```

### Writing Tests

```python
# tests/test_query.py
import unittest
from query_docs import query_docs

class TestQueryDocs(unittest.TestCase):
    def test_search(self):
        result = query_docs("installation", action="search")
        self.assertTrue(result["success"])
        self.assertGreater(len(result["results"]), 0)
    
    def test_get_content(self):
        result = query_docs("index.md", action="get_content")
        self.assertTrue(result["success"])
        self.assertIn("content", result)

if __name__ == "__main__":
    unittest.main()
```

## 📚 Documentation

### Code Documentation

- Add docstrings to all public functions
- Include parameter types and descriptions
- Provide usage examples

```python
def query_docs(query, action="search", max_results=10):
    """
    Query Isaac Sim documentation.
    
    Args:
        query (str): Search query or file path
        action (str): Action type (search, get_content, list_category, list_categories)
        max_results (int): Maximum number of results
    
    Returns:
        dict: Query results with success status
    
    Example:
        >>> result = query_docs("camera setup", action="search")
        >>> print(result["results"][0]["title"])
        'Camera Sensors'
    """
    # Implementation
```

### README Updates

When adding features:
- Update README.md with new capabilities
- Add usage examples
- Update API reference if needed

## 🎯 Areas for Contribution

### High Priority

- [ ] Add unit tests
- [ ] Improve search algorithm
- [ ] Add vector-based semantic search
- [ ] Support for Isaac Sim 4.2.0
- [ ] Performance optimizations

### Medium Priority

- [ ] Web interface
- [ ] VS Code extension
- [ ] Additional agent framework integrations
- [ ] Better code extraction
- [ ] CLI improvements

### Low Priority

- [ ] Documentation translations
- [ ] Video tutorials
- [ ] Blog posts
- [ ] Example projects

## 🐛 Debugging

### Common Issues

**Import Error**
```bash
# Ensure you're in the right directory
cd isaac-sim-docs
python3 query_docs.py "test"
```

**Index Not Found**
```bash
# Rebuild index
python3 build_index.py
```

**Test Failures**
```bash
# Run with verbose output
python3 -m pytest tests/ -v
```

## 💬 Communication

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: General questions and ideas
- **Pull Requests**: Code contributions

## 🏅 Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Credited in documentation

## 📋 Code of Conduct

### Our Standards

- Be respectful and inclusive
- Welcome newcomers
- Accept constructive criticism
- Focus on what's best for the community

### Unacceptable Behavior

- Harassment or discrimination
- Trolling or insulting comments
- Personal or political attacks
- Publishing others' private information

## 🎓 Learning Resources

### For New Contributors

- [GitHub Flow](https://guides.github.com/introduction/flow/)
- [How to Contribute to Open Source](https://opensource.guide/how-to-contribute/)
- [Python Code Style (PEP 8)](https://pep8.org/)

### Project-Specific

- Read the [README](README.md)
- Review [USAGE.md](isaac-sim-docs/USAGE.md)
- Study [agent_example.py](isaac-sim-docs/agent_example.py)

## ❓ Questions?

- Check existing [issues](https://github.com/yourusername/isaac-sim-docs-skill/issues)
- Start a [discussion](https://github.com/yourusername/isaac-sim-docs-skill/discussions)
- Read [documentation](https://docs.isaacsim.omniverse.nvidia.com/5.1.0/)

## 🎉 Thank You!

Every contribution helps make this project better for the robotics and AI community!

---

**Happy Contributing!** 🚀
