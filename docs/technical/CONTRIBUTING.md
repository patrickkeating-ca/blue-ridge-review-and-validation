# Contributing to Blue Ridge

Thank you for your interest in contributing to Blue Ridge! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

Be respectful, inclusive, and professional in all interactions.

## Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- Text editor or IDE
- Basic understanding of HTML, Python, and validation concepts

### Development Setup

1. **Fork and clone the repository**
   ```bash
   git clone <your-fork-url>
   cd blue-ridge
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv

   # Windows
   .\venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install development dependencies**
   ```bash
   pip install pytest pytest-cov black flake8 mypy
   ```

5. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

6. **Run tests**
   ```bash
   pytest tests/
   ```

## Development Workflow

### 1. Create a Branch

Always create a feature branch from `main`:

```bash
git checkout main
git pull origin main
git checkout -b feature/your-feature-name
```

Branch naming conventions:
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test additions/updates

### 2. Make Changes

- Write clean, readable code
- Follow the code style guide (see below)
- Add tests for new functionality
- Update documentation as needed
- Commit frequently with clear messages

### 3. Test Your Changes

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/unit/test_validator.py

# Run linting
flake8 src/

# Run type checking
mypy src/

# Format code
black src/
```

### 4. Commit Changes

Follow conventional commit format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style/formatting
- `refactor`: Code refactoring
- `test`: Tests
- `chore`: Maintenance

Example:
```bash
git commit -m "feat(validator): add custom rule support

- Add CustomRuleValidator class
- Update configuration schema
- Add tests for custom rules

Closes #123"
```

### 5. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub.

## Code Style Guide

### Python Code

Follow PEP 8 with these specifics:

#### Formatting
- Use `black` for automatic formatting
- Line length: 88 characters (black default)
- Indentation: 4 spaces
- Use double quotes for strings

#### Naming Conventions
- Classes: `PascalCase`
- Functions/methods: `snake_case`
- Constants: `UPPER_SNAKE_CASE`
- Private methods: `_leading_underscore`

#### Documentation
Use Google-style docstrings:

```python
def validate_form(form_data: Dict[str, Any], rules: List[str]) -> ValidationResult:
    """
    Validate form data against specified rules.

    Args:
        form_data: Dictionary containing form field data
        rules: List of rule names to apply

    Returns:
        ValidationResult object with validation findings

    Raises:
        ValueError: If form_data is empty or invalid
        RuleNotFoundError: If specified rule doesn't exist

    Example:
        >>> result = validate_form({'name': 'John'}, ['required'])
        >>> result.is_valid()
        True
    """
    pass
```

#### Type Hints
Use type hints for all function signatures:

```python
from typing import Dict, List, Optional, Any

def process_data(
    data: Dict[str, Any],
    options: Optional[List[str]] = None
) -> List[str]:
    pass
```

### HTML/CSS

- Use semantic HTML5
- Indent with 2 spaces
- Use BEM naming for CSS classes
- Keep JavaScript separate from HTML

### YAML Configuration

- Use 2-space indentation
- Quote strings when ambiguous
- Comment complex sections
- Alphabetize keys where logical

## Project Structure

```
src/
├── __init__.py
├── main.py              # Entry point
├── utils.py             # Shared utilities
├── processors/          # HTML processing
│   ├── __init__.py
│   └── html_processor.py
├── validators/          # Validation logic
│   ├── __init__.py
│   └── validator_engine.py
└── reporters/           # Report generation
    ├── __init__.py
    ├── report_generator.py
    └── git_committer.py
```

## Testing Guidelines

### Test Organization

```
tests/
├── unit/               # Unit tests
│   ├── test_processor.py
│   ├── test_validator.py
│   └── test_reporter.py
└── integration/        # Integration tests
    └── test_workflow.py
```

### Writing Tests

Use pytest conventions:

```python
import pytest
from src.validators.validator_engine import ValidationEngine

class TestValidationEngine:
    """Tests for ValidationEngine class."""

    def test_valid_form_passes(self):
        """Test that valid form passes validation."""
        # Arrange
        config = {'validation': {'strict_mode': False}}
        engine = ValidationEngine(config)
        form_data = {'content': {'Summary': 'Valid content'}}

        # Act
        result = engine.validate(form_data)

        # Assert
        assert result.is_valid()
        assert result.score == 100

    def test_missing_section_fails(self):
        """Test that missing required section fails validation."""
        config = {
            'validation': {'strict_mode': True}
        }
        engine = ValidationEngine(config)
        form_data = {'content': {}}

        result = engine.validate(form_data)

        assert not result.is_valid()
        assert result.error_count > 0
```

### Test Coverage

- Aim for 80%+ code coverage
- Test happy paths and edge cases
- Test error conditions
- Mock external dependencies

## Documentation

### Code Documentation
- All public functions need docstrings
- Complex logic needs inline comments
- Update relevant docs when changing functionality

### User Documentation
Located in `docs/`:
- `product/` - Product specs, roadmap, features
- `technical/` - Architecture, API, development
- `user-guide/` - End-user documentation

Update relevant documentation with your changes.

## Pull Request Process

### Before Submitting

Checklist:
- [ ] Code follows style guidelines
- [ ] Tests written and passing
- [ ] Documentation updated
- [ ] Commits follow convention
- [ ] Branch is up to date with main

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe testing performed

## Checklist
- [ ] Tests pass
- [ ] Documentation updated
- [ ] Code formatted
- [ ] No new warnings
```

### Review Process

1. Automated checks run (tests, linting)
2. Code review by maintainer
3. Address feedback
4. Approval and merge

## Issue Guidelines

### Bug Reports

Include:
- Description of issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment (OS, Python version)
- Relevant logs/screenshots

### Feature Requests

Include:
- Use case description
- Proposed solution
- Alternative approaches considered
- Business value

## Communication

### Questions
- Check existing documentation
- Search closed issues
- Open new issue with question

### Discussions
- Use GitHub Discussions for:
  - Design decisions
  - Architecture questions
  - Feature proposals

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Acknowledged in documentation

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

---

Thank you for contributing to Blue Ridge!
