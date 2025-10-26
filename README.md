# Blue Ridge

> Automated review and validation tool that replaces bureaucratic committee reviews with intelligent, consistent validation against predefined standards.

## Overview

Blue Ridge is an automated validation system designed to streamline approval processes by eliminating subjective committee reviews. It validates HTML form submissions against writing guides and standards, identifies deviations, suggests corrections, and automatically documents changes through git commits.

### Key Benefits

- **Consistency**: Eliminates interpretation variability across reviewers
- **Efficiency**: Reduces review cycles from weeks to minutes
- **Empowerment**: Provides workers with clear, actionable feedback
- **Cost-Effective**: Replaces the need for additional review staff
- **Transparency**: Auto-documents all changes and rationale

## Quick Start

### Prerequisites

- Python 3.8 or higher
- Git
- Web browser (for HTML form interface)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd blue-ridge
   ```

2. **Run the setup script**
   ```bash
   # Windows
   .\scripts\setup.bat

   # Linux/Mac
   ./scripts/setup.sh
   ```

3. **Activate the virtual environment**
   ```bash
   # Windows
   .\venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

### Usage

#### For End Users (Management)

1. Open the web interface: `web/index.html`
2. Fill out the form with your content
3. Click "Validate" to check against standards
4. Review suggested corrections
5. Accept/modify suggestions and submit

See [User Guide](docs/user-guide/getting-started.md) for detailed instructions.

#### For Developers

```bash
# Run validation on a single file
python src/main.py --input data/input/sample.html --guide data/guides/writing-standard.md

# Run with auto-commit
python src/main.py --input data/input/sample.html --auto-commit

# Run tests
pytest tests/

# Run linting
flake8 src/
```

## Project Structure

```
blue-ridge/
├── config/                 # Configuration files
│   ├── config.yaml        # Main configuration
│   └── rules.yaml         # Validation rules
├── data/                  # Data directory
│   ├── guides/           # Writing standards and guides (templates)
│   ├── input/            # Input forms to validate
│   └── output/           # Validation reports and corrected versions
├── docs/                  # Documentation
│   ├── product/          # Product specs, roadmaps, features
│   ├── technical/        # Architecture, APIs, development guides
│   └── user-guide/       # End-user documentation
├── scripts/               # Automation scripts
│   ├── setup.sh          # Environment setup
│   ├── install_deps.sh   # Dependency installation with fallbacks
│   └── run_validation.sh # Batch validation runner
├── src/                   # Source code
│   ├── main.py           # Entry point
│   ├── processors/       # HTML form processors
│   ├── validators/       # Validation engine
│   └── reporters/        # Report generation and git automation
├── tests/                 # Test suite
│   ├── unit/             # Unit tests
│   └── integration/      # Integration tests
├── web/                   # Web interface
│   ├── static/           # CSS, JS, images
│   └── templates/        # HTML templates
└── reports/               # Generated validation reports
```

## Key Components

### 1. Input Guides
Located in `data/guides/`, these define the writing standards and rules that submissions are validated against.

### 2. HTML Form Processor
Extracts content and metadata from HTML form submissions for validation.

### 3. Validation Engine
Compares submissions against guides, identifies deviations, and generates correction suggestions.

### 4. Deviation Reporting
Creates detailed reports showing what failed, why, and how to fix it.

### 5. Git Automation
Automatically commits validated changes with descriptive messages documenting the validation process.

## Documentation

- **Product Team**: See [docs/product/](docs/product/) for features, roadmap, and specifications
- **Development Team**: See [docs/technical/](docs/technical/) for architecture and contribution guidelines
- **UX Team**: See [docs/technical/ui-specs.md](docs/technical/ui-specs.md) for interface specifications
- **Management/Users**: See [docs/user-guide/](docs/user-guide/) for usage instructions

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
- Code style and standards
- Testing requirements
- Pull request process
- Development workflow

## Technology Stack

- **Frontend**: HTML, CSS, JavaScript (vanilla, no frameworks)
- **Backend**: Python 3.8+
- **Automation**: Bash/Batch scripts
- **Documentation**: Markdown
- **Version Control**: Git
- **Testing**: pytest

## Roadmap

- [x] Initial project structure
- [ ] Core validation engine
- [ ] HTML form processor
- [ ] Web interface
- [ ] Git automation
- [ ] Comprehensive test suite
- [ ] User documentation
- [ ] Deployment scripts

## License

[Specify License]

## Support

For issues, questions, or contributions, please see [CONTRIBUTING.md](CONTRIBUTING.md) or contact the development team.

---

**Built to eliminate bureaucracy and empower workers with better tools.**
