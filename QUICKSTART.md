# Blue Ridge - Quick Start Guide

Get up and running with Blue Ridge in 5 minutes!

## Step 1: Initial Setup (2 minutes)

### Windows
```cmd
cd C:\Users\patri\Projects\clear-the-decks\blue-ridge
.\scripts\setup.bat
```

### Linux/Mac
```bash
cd C:\Users\patri\Projects\clear-the-decks\blue-ridge
chmod +x scripts/setup.sh
./scripts/setup.sh
```

The setup script will:
- Check Python version (3.8+ required)
- Create a virtual environment
- Install all dependencies
- Create necessary directories
- Set up configuration files

## Step 2: Configure (1 minute)

1. **Review environment settings**
   ```bash
   # The setup created .env from .env.example
   # Edit if you need custom settings
   notepad .env  # Windows
   nano .env     # Linux/Mac
   ```

2. **Review validation rules** (optional)
   ```bash
   notepad config\rules.yaml  # Windows
   nano config/rules.yaml     # Linux/Mac
   ```

## Step 3: Try It Out! (2 minutes)

### Option A: Web Interface (Easiest)

1. **Open the web interface**
   - Navigate to `web/index.html`
   - Double-click to open in your browser
   - Or right-click → Open with → Your preferred browser

2. **Fill out the form**
   - Enter a title and your name
   - Fill in Summary, Details, and Justification
   - Click "Validate"

3. **Review results**
   - See validation status and score
   - Review any errors or warnings
   - Download the report

### Option B: Command Line

1. **Activate virtual environment**
   ```bash
   # Windows
   .\venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```

2. **Run validation on sample file**
   ```bash
   python src/main.py --input data/input/sample-form.html
   ```

3. **View the report**
   - Reports are saved in `reports/` directory
   - Open the most recent `.md` file

## What's Next?

### For Users
- Read the [User Guide](docs/user-guide/getting-started.md)
- Explore [Features](docs/product/FEATURES.md)
- Create your own writing guides from the template

### For Developers
- Review [Architecture](docs/technical/ARCHITECTURE.md)
- Read [Contributing Guide](docs/technical/CONTRIBUTING.md)
- Run tests: `pytest tests/`

### For Product Team
- Review [Roadmap](docs/product/ROADMAP.md)
- Explore [Features](docs/product/FEATURES.md)
- Check [Project Summary](PROJECT_SUMMARY.md)

## Common Commands

```bash
# Activate virtual environment
.\venv\Scripts\activate          # Windows
source venv/bin/activate         # Linux/Mac

# Run validation
python src/main.py --input <file> --output <dir>

# Run with auto-fix
python src/main.py --input <file> --auto-fix

# Run with git commit
python src/main.py --input <file> --auto-commit

# Run tests
pytest tests/

# Run specific test
pytest tests/unit/test_validator.py

# Run with coverage
pytest --cov=src tests/

# Format code
black src/

# Lint code
flake8 src/
```

## Troubleshooting

### "Python not found"
- Install Python 3.8+ from https://python.org
- Make sure it's in your PATH

### "Dependencies failed to install"
- The setup script will run a fallback installer
- Or install manually: `pip install -r requirements.txt`

### "Virtual environment activation failed"
- **Windows**: Use `.\venv\Scripts\activate.bat` (not .ps1)
- **Linux/Mac**: Use `source venv/bin/activate`

### "Tests are failing"
- Make sure you're in the virtual environment
- Run `pip install -r requirements.txt` again
- Check that all dependencies installed correctly

## Need Help?

1. Check [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
2. Review documentation in `docs/`
3. Look at sample files in `data/input/`
4. Open an issue on GitHub

---

**You're all set! Start validating!**

Open `web/index.html` in your browser to begin, or run `python src/main.py --help` to see command-line options.
