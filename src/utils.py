"""
Utility functions for Blue Ridge

Common utilities for configuration, logging, and environment management.
"""

import logging
import os
import sys
from pathlib import Path
from typing import Dict, Any

import yaml
from dotenv import load_dotenv


def load_config(config_path: str = "config/config.yaml") -> Dict[str, Any]:
    """
    Load configuration from YAML file.

    Args:
        config_path: Path to configuration file

    Returns:
        Dictionary containing configuration
    """
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
        return config
    except FileNotFoundError:
        print(f"Warning: Config file not found at {config_path}")
        return {}
    except yaml.YAMLError as e:
        print(f"Error parsing config file: {e}")
        return {}


def setup_logging(config: Dict[str, Any], verbose: bool = False) -> logging.Logger:
    """
    Setup logging configuration.

    Args:
        config: Configuration dictionary
        verbose: Enable verbose/debug logging

    Returns:
        Configured logger instance
    """
    # Load environment variables
    load_dotenv()

    log_config = config.get("logging", {})
    log_level = os.getenv("LOG_LEVEL", log_config.get("level", "INFO"))

    if verbose:
        log_level = "DEBUG"

    log_format = log_config.get(
        "format",
        "[%(asctime)s] %(levelname)s - %(message)s"
    )

    # Create logs directory if needed
    log_file = log_config.get("file")
    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)

    # Configure logging
    logging.basicConfig(
        level=getattr(logging, log_level),
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(log_file) if log_file else logging.NullHandler()
        ]
    )

    logger = logging.getLogger("blue-ridge")
    return logger


def validate_environment() -> bool:
    """
    Validate that the environment is properly configured.

    Returns:
        True if environment is valid, False otherwise
    """
    # Check Python version
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required")
        return False

    # Check for required directories
    required_dirs = [
        "data/guides",
        "data/input",
        "data/output",
        "reports"
    ]

    for dir_path in required_dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)

    # Check for .env file
    if not Path(".env").exists():
        print("Warning: .env file not found. Using defaults.")
        print("Copy .env.example to .env and configure as needed.")

    return True


def ensure_directory(path: str) -> Path:
    """
    Ensure a directory exists, creating it if necessary.

    Args:
        path: Directory path

    Returns:
        Path object for the directory
    """
    dir_path = Path(path)
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path


def get_project_root() -> Path:
    """
    Get the project root directory.

    Returns:
        Path to project root
    """
    return Path(__file__).parent.parent


def load_guide(guide_path: str) -> str:
    """
    Load a writing guide file.

    Args:
        guide_path: Path to guide file

    Returns:
        Guide content as string
    """
    try:
        with open(guide_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"Guide file not found: {guide_path}")


def save_output(content: str, output_path: str) -> None:
    """
    Save content to output file.

    Args:
        content: Content to save
        output_path: Path to output file
    """
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)
