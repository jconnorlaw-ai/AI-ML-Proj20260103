# Contributing to AI/ML Production Pipeline

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Issues

If you find a bug or have a feature request:

1. **Search existing issues** to avoid duplicates
2. **Create a new issue** with:
   - Clear, descriptive title
   - Detailed description of the problem/feature
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Environment details (Python version, OS, etc.)
   - Code examples or screenshots if relevant

### Submitting Pull Requests

1. **Fork the repository** and create a branch from `main`
2. **Make your changes**:
   - Follow existing code style
   - Add comments for complex logic
   - Update documentation if needed
3. **Test your changes**:
   ```bash
   python scripts/test_pipeline.py
   ```
4. **Commit your changes**:
   - Use clear, descriptive commit messages
   - Reference related issues (e.g., "Fixes #123")
5. **Push to your fork** and submit a pull request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/AI-ML-Proj20260103.git
cd AI-ML-Proj20260103

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python scripts/test_pipeline.py
```

## Code Style Guidelines

### Python
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings for functions and classes
- Keep functions focused and small
- Use type hints where appropriate

Example:
```python
def clone_input_repo(self, repo_url: str, destination: str = "./input_data") -> bool:
    """
    Clone the input data repository
    
    Args:
        repo_url: GitHub repository URL
        destination: Local path to clone the repository
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Implementation
```

### Documentation
- Update README.md for user-facing changes
- Update SETUP_GUIDE.md for setup-related changes
- Add comments for non-obvious code
- Include examples in docstrings

## Testing

### Running Tests
```bash
# Run all tests
python scripts/test_pipeline.py

# Test specific functionality
python scripts/github_operations.py
```

### Adding Tests
When adding new features:
1. Add corresponding tests in `scripts/test_pipeline.py`
2. Ensure tests are independent and repeatable
3. Test both success and failure cases
4. Include edge cases

## Project Structure

```
AI-ML-Proj20260103/
├── colab_notebooks/          # Jupyter notebooks for Colab
├── scripts/                  # Python scripts
│   ├── __init__.py
│   ├── github_operations.py  # Core GitHub functionality
│   ├── run_pipeline.py       # Example usage
│   └── test_pipeline.py      # Test suite
├── config/                   # Configuration files
├── .github/workflows/        # GitHub Actions
├── docs/                     # Additional documentation
├── README.md                 # Main documentation
├── SETUP_GUIDE.md           # Setup instructions
└── requirements.txt          # Python dependencies
```

## Areas for Contribution

We welcome contributions in these areas:

### 🐛 Bug Fixes
- Fix reported issues
- Improve error handling
- Add validation checks

### ✨ Features
- Additional authentication methods (SSH, GitHub App)
- Support for other platforms (GitLab, Bitbucket)
- Advanced metadata tracking
- Visualization tools
- Notification integrations (Slack, email, etc.)
- Parallel processing capabilities
- Improved error recovery

### 📖 Documentation
- Improve existing documentation
- Add tutorials and examples
- Create video guides
- Translate documentation

### 🧪 Testing
- Add more test cases
- Improve test coverage
- Add integration tests
- Performance testing

### 🎨 Examples
- Real-world use cases
- Different ML frameworks (TensorFlow, PyTorch, etc.)
- Various data processing pipelines
- Integration with popular ML tools

## Review Process

1. **Automated checks** will run on your PR
2. **Maintainers will review** your code
3. **Address feedback** if requested
4. **Approval and merge** once ready

## Code of Conduct

### Our Standards

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Prioritize project goals over personal preferences

### Unacceptable Behavior

- Harassment or discriminatory language
- Trolling or insulting comments
- Public or private harassment
- Publishing others' private information

## Questions?

- Open an issue for questions
- Join discussions in pull requests
- Check existing documentation first

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing! 🎉
