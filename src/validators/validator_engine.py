"""
Validation Engine

Core validation logic that compares submissions against guides and standards.
"""

from pathlib import Path
from typing import Dict, Any, List, Optional
import yaml


class ValidationResult:
    """Container for validation results."""

    def __init__(self):
        self.errors = []
        self.warnings = []
        self.info = []
        self.suggestions = []
        self.score = 100

    @property
    def error_count(self) -> int:
        """Get number of errors."""
        return len(self.errors)

    @property
    def warning_count(self) -> int:
        """Get number of warnings."""
        return len(self.warnings)

    def add_error(self, message: str, location: str = "", suggestion: str = "") -> None:
        """Add an error."""
        self.errors.append({
            'severity': 'error',
            'message': message,
            'location': location,
            'suggestion': suggestion
        })
        self.score = max(0, self.score - 10)

    def add_warning(self, message: str, location: str = "", suggestion: str = "") -> None:
        """Add a warning."""
        self.warnings.append({
            'severity': 'warning',
            'message': message,
            'location': location,
            'suggestion': suggestion
        })
        self.score = max(0, self.score - 5)

    def add_info(self, message: str, location: str = "") -> None:
        """Add informational note."""
        self.info.append({
            'severity': 'info',
            'message': message,
            'location': location
        })

    def is_valid(self) -> bool:
        """Check if validation passed (no errors)."""
        return len(self.errors) == 0

    def has_fixable_issues(self) -> bool:
        """Check if there are issues that can be auto-fixed."""
        return any(item.get('suggestion') for item in self.errors + self.warnings)

    def get_fixes(self) -> List[Dict[str, Any]]:
        """Get all suggested fixes."""
        fixes = []
        for item in self.errors + self.warnings:
            if item.get('suggestion'):
                fixes.append(item)
        return fixes

    def get_all_issues(self) -> List[Dict[str, Any]]:
        """Get all issues sorted by severity."""
        return self.errors + self.warnings + self.info


class ValidationEngine:
    """Main validation engine."""

    def __init__(self, config: Dict[str, Any], guide_path: Optional[str] = None):
        """
        Initialize validation engine.

        Args:
            config: Configuration dictionary
            guide_path: Path to writing guide file
        """
        self.config = config
        self.guide_path = guide_path
        self.rules = self._load_rules()

    def _load_rules(self) -> Dict[str, Any]:
        """Load validation rules from configuration."""
        rules_file = Path("config/rules.yaml")
        if rules_file.exists():
            with open(rules_file, 'r') as f:
                return yaml.safe_load(f)
        return {}

    def validate(self, form_data: Dict[str, Any]) -> ValidationResult:
        """
        Run validation on form data.

        Args:
            form_data: Extracted form data from processor

        Returns:
            ValidationResult object with findings
        """
        result = ValidationResult()

        # Run different validation checks
        self._validate_structure(form_data, result)
        self._validate_grammar(form_data, result)
        self._validate_style(form_data, result)
        self._validate_compliance(form_data, result)

        return result

    def _validate_structure(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate document structure."""
        structure = form_data.get('structure', {})

        # Check for required sections
        content = form_data.get('content', {})
        required_sections = self.rules.get('compliance', {}).get('required_sections', [])

        for section in required_sections:
            if section not in content:
                result.add_error(
                    f"Missing required section: {section}",
                    location="document structure",
                    suggestion=f"Add a '{section}' section to the document"
                )

        # Check heading hierarchy
        headings = structure.get('headings', [])
        if headings:
            if headings[0].get('level') != 1:
                result.add_warning(
                    "Document should start with an H1 heading",
                    location="heading structure"
                )

            # Check for skipped levels
            for i in range(1, len(headings)):
                prev_level = headings[i-1]['level']
                curr_level = headings[i]['level']
                if curr_level > prev_level + 1:
                    result.add_warning(
                        f"Heading hierarchy skips levels (from H{prev_level} to H{curr_level})",
                        location=f"heading: {headings[i]['text']}"
                    )

    def _validate_grammar(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate grammar and writing quality."""
        if not self.rules.get('grammar', {}).get('enabled', True):
            return

        content = form_data.get('content', {})
        thresholds = self.rules.get('grammar', {}).get('thresholds', {})

        # Check sentence length in all content
        for section, text in content.items():
            if isinstance(text, str):
                sentences = text.split('.')
                max_length = thresholds.get('max_sentence_length', 25)

                for i, sentence in enumerate(sentences):
                    word_count = len(sentence.split())
                    if word_count > max_length:
                        result.add_warning(
                            f"Sentence exceeds maximum length ({word_count} > {max_length} words)",
                            location=f"{section}, sentence {i+1}",
                            suggestion="Break into shorter sentences for clarity"
                        )

    def _validate_style(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate writing style."""
        if not self.rules.get('style', {}).get('enabled', True):
            return

        content = form_data.get('content', {})

        # Check for jargon if configured
        if self.rules.get('style', {}).get('settings', {}).get('avoid_jargon'):
            # This is a placeholder - in production, this would check against a jargon list
            result.add_info("Style check: Review for unnecessary jargon")

    def _validate_compliance(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate compliance with organizational standards."""
        if not self.rules.get('compliance', {}).get('enabled', True):
            return

        # Check for prohibited terms
        prohibited_terms = self.rules.get('compliance', {}).get('prohibited_terms', [])
        content = form_data.get('content', {})

        for section, text in content.items():
            if isinstance(text, str):
                for term in prohibited_terms:
                    if term.lower() in text.lower():
                        result.add_error(
                            f"Prohibited term found: '{term}'",
                            location=section,
                            suggestion=f"Remove or replace '{term}' before submission"
                        )

        # Check character limits
        limits = self.rules.get('compliance', {}).get('character_limits', {})
        for field, limit in limits.items():
            field_content = content.get(field, '')
            if isinstance(field_content, str) and len(field_content) > limit:
                result.add_error(
                    f"'{field}' exceeds character limit ({len(field_content)} > {limit})",
                    location=field,
                    suggestion=f"Reduce '{field}' to {limit} characters or less"
                )
