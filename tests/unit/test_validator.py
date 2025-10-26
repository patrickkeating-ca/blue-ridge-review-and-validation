"""
Unit tests for validation engine
"""

import pytest
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from validators.validator_engine import ValidationEngine, ValidationResult


class TestValidationResult:
    """Tests for ValidationResult class"""

    def test_initialization(self):
        """Test that ValidationResult initializes correctly"""
        result = ValidationResult()

        assert result.errors == []
        assert result.warnings == []
        assert result.info == []
        assert result.score == 100

    def test_add_error(self):
        """Test adding an error"""
        result = ValidationResult()
        result.add_error("Test error", "location", "suggestion")

        assert result.error_count == 1
        assert result.score == 90
        assert result.errors[0]['severity'] == 'error'
        assert result.errors[0]['message'] == "Test error"

    def test_add_warning(self):
        """Test adding a warning"""
        result = ValidationResult()
        result.add_warning("Test warning", "location", "suggestion")

        assert result.warning_count == 1
        assert result.score == 95
        assert result.warnings[0]['severity'] == 'warning'

    def test_is_valid_with_no_errors(self):
        """Test is_valid returns True when no errors"""
        result = ValidationResult()
        result.add_warning("Warning")

        assert result.is_valid() is True

    def test_is_valid_with_errors(self):
        """Test is_valid returns False when errors exist"""
        result = ValidationResult()
        result.add_error("Error")

        assert result.is_valid() is False

    def test_score_never_negative(self):
        """Test that score never goes below 0"""
        result = ValidationResult()

        for _ in range(20):
            result.add_error("Error")

        assert result.score >= 0


class TestValidationEngine:
    """Tests for ValidationEngine class"""

    def test_initialization(self):
        """Test that ValidationEngine initializes correctly"""
        config = {'validation': {'strict_mode': False}}
        engine = ValidationEngine(config)

        assert engine.config == config

    def test_validate_valid_form(self):
        """Test validation of a valid form"""
        config = {'validation': {'strict_mode': False}}
        engine = ValidationEngine(config)

        form_data = {
            'content': {
                'Summary': 'A valid summary section with adequate content.',
                'Details': 'Detailed information section with sufficient content.',
                'Justification': 'Justification section explaining the rationale.'
            },
            'structure': {
                'headings': [
                    {'level': 1, 'text': 'Title'},
                    {'level': 2, 'text': 'Summary'}
                ]
            }
        }

        result = engine.validate(form_data)

        # Result should have minimal issues for valid form
        assert isinstance(result, ValidationResult)

    def test_validate_missing_section(self):
        """Test validation catches missing required sections"""
        config = {
            'validation': {'strict_mode': True}
        }
        engine = ValidationEngine(config)

        # Missing required sections
        form_data = {
            'content': {},
            'structure': {'headings': []}
        }

        result = engine.validate(form_data)

        # Should have errors for missing sections
        assert result.error_count > 0
        assert not result.is_valid()

    def test_validate_prohibited_terms(self):
        """Test validation catches prohibited terms"""
        config = {'validation': {'strict_mode': True}}
        engine = ValidationEngine(config)

        form_data = {
            'content': {
                'Summary': 'This is TBD and needs work.',
                'Details': 'More details here.',
                'Justification': 'TODO: add justification'
            },
            'structure': {'headings': []}
        }

        result = engine.validate(form_data)

        # Should catch prohibited terms
        assert result.error_count >= 2  # TBD and TODO
        assert not result.is_valid()

    def test_validate_sentence_length(self):
        """Test validation checks sentence length"""
        config = {'validation': {'strict_mode': False}}
        engine = ValidationEngine(config)

        # Create a very long sentence (> 25 words)
        long_sentence = ' '.join(['word'] * 30) + '.'

        form_data = {
            'content': {
                'Summary': long_sentence
            },
            'structure': {'headings': []}
        }

        result = engine.validate(form_data)

        # Should have warning for long sentence
        assert result.warning_count > 0


class TestValidationWorkflow:
    """Integration tests for validation workflow"""

    def test_end_to_end_validation(self):
        """Test complete validation workflow"""
        config = {
            'validation': {
                'strict_mode': False,
                'enable_suggestions': True
            }
        }

        engine = ValidationEngine(config)

        # Form with various issues
        form_data = {
            'content': {
                'Summary': 'Short summary.',
                'Details': 'TODO: add details here.',
                'Justification': 'This is a justification that is way too long and exceeds the recommended maximum sentence length for clarity and readability purposes.'
            },
            'structure': {
                'headings': [
                    {'level': 1, 'text': 'Title'},
                    {'level': 3, 'text': 'Skipped Level'}  # Skips H2
                ]
            }
        }

        result = engine.validate(form_data)

        # Should catch multiple issues
        assert result.error_count > 0  # TODO term, missing sections
        assert result.warning_count > 0  # Long sentence, heading skip
        assert result.score < 100
        assert not result.is_valid()
