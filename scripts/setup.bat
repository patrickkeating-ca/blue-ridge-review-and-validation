@echo off
REM Blue Ridge Setup Script for Windows

echo ========================================
echo Blue Ridge Setup
echo ========================================
echo.

REM Check Python version
echo Checking Python version...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

python -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3.8 or higher is required
    echo Please upgrade Python from https://www.python.org/
    pause
    exit /b 1
)

echo Python version OK
echo.

REM Create virtual environment
echo Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo WARNING: Some dependencies failed to install
    echo Running fallback installation...
    python scripts\install_deps.py
)

REM Create necessary directories
echo.
echo Creating necessary directories...
if not exist "data\input" mkdir data\input
if not exist "data\output" mkdir data\output
if not exist "data\guides" mkdir data\guides
if not exist "reports" mkdir reports
if not exist "logs" mkdir logs

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo.
    echo Creating .env file from template...
    copy .env.example .env
    echo Please review and update .env with your settings
)

REM Create .gitkeep files
echo. > data\output\.gitkeep
echo. > reports\.gitkeep

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Review and update .env file with your settings
echo 2. Activate the virtual environment: venv\Scripts\activate.bat
echo 3. Review documentation in docs\ folder
echo 4. Try the web interface: open web\index.html in your browser
echo 5. Run a test validation: python src\main.py --help
echo.
echo For help, see docs\user-guide\getting-started.md
echo.
pause
