#!/usr/bin/env python3
"""
Fallback dependency installer for Blue Ridge

This script attempts to install dependencies with fallback options
if the primary installation fails.
"""

import subprocess
import sys


DEPENDENCIES = {
    # Core dependencies
    'pyyaml': {
        'package': 'pyyaml>=6.0',
        'fallback': 'pyyaml',
        'required': True
    },
    'python-dotenv': {
        'package': 'python-dotenv>=1.0.0',
        'fallback': 'python-dotenv',
        'required': True
    },
    # HTML processing
    'beautifulsoup4': {
        'package': 'beautifulsoup4>=4.12.0',
        'fallback': 'beautifulsoup4',
        'required': True
    },
    'lxml': {
        'package': 'lxml>=4.9.0',
        'fallback': 'lxml',
        'required': False  # Can use html5lib as alternative
    },
    'html5lib': {
        'package': 'html5lib>=1.1',
        'fallback': 'html5lib',
        'required': True
    },
    # Text processing
    'jinja2': {
        'package': 'jinja2>=3.1.0',
        'fallback': 'jinja2',
        'required': False
    },
    'markdown': {
        'package': 'markdown>=3.5.0',
        'fallback': 'markdown',
        'required': False
    },
    # Git automation
    'gitpython': {
        'package': 'gitpython>=3.1.40',
        'fallback': 'gitpython',
        'required': False
    },
    # CLI utilities
    'click': {
        'package': 'click>=8.1.0',
        'fallback': 'click',
        'required': False
    },
    'colorama': {
        'package': 'colorama>=0.4.6',
        'fallback': 'colorama',
        'required': False
    },
    'rich': {
        'package': 'rich>=13.7.0',
        'fallback': 'rich',
        'required': False
    },
}


def install_package(package_spec):
    """Attempt to install a package."""
    try:
        subprocess.check_call(
            [sys.executable, '-m', 'pip', 'install', package_spec],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return True
    except subprocess.CalledProcessError:
        return False


def main():
    print("Blue Ridge Dependency Installer")
    print("=" * 50)
    print()

    failed_required = []
    failed_optional = []

    for name, config in DEPENDENCIES.items():
        print(f"Installing {name}...", end=" ")

        # Try primary package
        if install_package(config['package']):
            print("✓")
            continue

        # Try fallback
        print("(trying fallback)...", end=" ")
        if install_package(config['fallback']):
            print("✓")
            continue

        # Failed
        print("✗")
        if config['required']:
            failed_required.append(name)
        else:
            failed_optional.append(name)

    print()
    print("=" * 50)
    print()

    if failed_required:
        print("ERROR: Required dependencies failed to install:")
        for pkg in failed_required:
            print(f"  - {pkg}")
        print()
        print("Please install these packages manually:")
        for pkg in failed_required:
            print(f"  pip install {DEPENDENCIES[pkg]['fallback']}")
        print()
        return 1

    if failed_optional:
        print("WARNING: Optional dependencies failed to install:")
        for pkg in failed_optional:
            print(f"  - {pkg}")
        print()
        print("Blue Ridge will work without these, but some features may be limited.")
        print()

    print("Dependency installation complete!")
    print()
    print("Note: If you encounter issues, try:")
    print("  1. Upgrading pip: python -m pip install --upgrade pip")
    print("  2. Installing dependencies one at a time")
    print("  3. Checking for system package dependencies")
    print()

    return 0


if __name__ == '__main__':
    sys.exit(main())
