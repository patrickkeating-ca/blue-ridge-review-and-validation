"""
Unit tests for utility functions
"""

import pytest
import sys
from pathlib import Path
import tempfile
import os

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from utils import (
    ensure_directory,
    get_project_root,
    save_output
)


class TestEnsureDirectory:
    """Tests for ensure_directory function"""

    def test_creates_new_directory(self):
        """Test that ensure_directory creates a new directory"""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_dir = Path(tmpdir) / 'test_subdir'
            result = ensure_directory(str(test_dir))

            assert result.exists()
            assert result.is_dir()

    def test_handles_existing_directory(self):
        """Test that ensure_directory handles existing directories"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Call twice - should not error
            result1 = ensure_directory(tmpdir)
            result2 = ensure_directory(tmpdir)

            assert result1.exists()
            assert result2.exists()

    def test_creates_nested_directories(self):
        """Test that ensure_directory creates nested paths"""
        with tempfile.TemporaryDirectory() as tmpdir:
            nested_path = Path(tmpdir) / 'level1' / 'level2' / 'level3'
            result = ensure_directory(str(nested_path))

            assert result.exists()
            assert result.is_dir()


class TestGetProjectRoot:
    """Tests for get_project_root function"""

    def test_returns_path_object(self):
        """Test that get_project_root returns a Path object"""
        result = get_project_root()
        assert isinstance(result, Path)

    def test_returns_valid_directory(self):
        """Test that returned path exists and is a directory"""
        result = get_project_root()
        assert result.exists()
        assert result.is_dir()


class TestSaveOutput:
    """Tests for save_output function"""

    def test_saves_content_to_file(self):
        """Test that save_output writes content correctly"""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = Path(tmpdir) / 'test_output.txt'
            content = "Test content"

            save_output(content, str(output_path))

            assert output_path.exists()
            assert output_path.read_text(encoding='utf-8') == content

    def test_creates_parent_directories(self):
        """Test that save_output creates parent directories"""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = Path(tmpdir) / 'subdir' / 'test_output.txt'
            content = "Test content"

            save_output(content, str(output_path))

            assert output_path.exists()
            assert output_path.read_text(encoding='utf-8') == content

    def test_overwrites_existing_file(self):
        """Test that save_output overwrites existing files"""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = Path(tmpdir) / 'test_output.txt'

            # Write initial content
            save_output("Initial", str(output_path))
            # Overwrite with new content
            save_output("Updated", str(output_path))

            assert output_path.read_text(encoding='utf-8') == "Updated"
