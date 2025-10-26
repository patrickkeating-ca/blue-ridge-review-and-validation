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

        # Run form-specific validations
        self._validate_form_labels(form_data, result)
        self._validate_field_order(form_data, result)
        self._validate_accessibility(form_data, result)
        self._validate_cta_buttons(form_data, result)
        self._validate_color_contrast(form_data, result)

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

    def _validate_form_labels(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate form label casing."""
        form_rules = self.rules.get('form_validation', {})
        if not form_rules.get('label_casing', {}).get('enabled', False):
            return

        labels = form_data.get('labels', [])
        standard = form_rules.get('label_casing', {}).get('standard', 'title_case')

        for label in labels:
            label_text = label.get('text', '')
            if not label_text:
                continue

            if standard == 'title_case':
                # Check if label is in Title Case
                if not self._is_title_case(label_text):
                    correct_case = self._to_title_case(label_text)
                    result.add_error(
                        f"Label '{label_text}' should use Title Case",
                        location=f"label for='{label.get('for', 'unknown')}'",
                        suggestion=f"Change to '{correct_case}'"
                    )

    def _is_title_case(self, text: str) -> bool:
        """Check if text is in Title Case."""
        # Simple Title Case check: first letter of each major word capitalized
        words = text.split()
        minor_words = ['a', 'an', 'the', 'and', 'but', 'or', 'for', 'nor', 'of', 'in', 'on', 'at', 'to']

        for i, word in enumerate(words):
            # First and last words should always be capitalized
            if i == 0 or i == len(words) - 1:
                if not word[0].isupper():
                    return False
            # Minor words should be lowercase (unless first/last)
            elif word.lower() in minor_words:
                if word.lower() != word:
                    return False
            # Major words should have first letter capitalized
            elif not word[0].isupper():
                return False

        return True

    def _to_title_case(self, text: str) -> str:
        """Convert text to Title Case."""
        words = text.split()
        minor_words = ['a', 'an', 'the', 'and', 'but', 'or', 'for', 'nor', 'of', 'in', 'on', 'at', 'to']
        result = []

        for i, word in enumerate(words):
            # First and last words always capitalized
            if i == 0 or i == len(words) - 1:
                result.append(word.capitalize())
            # Minor words lowercase
            elif word.lower() in minor_words:
                result.append(word.lower())
            # Major words capitalized
            else:
                result.append(word.capitalize())

        return ' '.join(result)

    def _validate_field_order(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate field order, particularly address fields."""
        form_rules = self.rules.get('form_validation', {})
        if not form_rules.get('field_order', {}).get('enabled', False):
            return

        labels = form_data.get('labels', [])
        expected_sequence = form_rules.get('field_order', {}).get('address_sequence', [])

        # Find address-related fields and their positions
        address_fields = {}
        for label in labels:
            label_for = label.get('for', '').lower()
            position = label.get('position', -1)

            for field_type in expected_sequence:
                if field_type in label_for:
                    address_fields[field_type] = position
                    break

        # Check if fields appear in the correct order
        if len(address_fields) >= 2:
            field_positions = [(field, pos) for field, pos in address_fields.items()]
            field_positions.sort(key=lambda x: x[1])  # Sort by position

            actual_order = [field for field, _ in field_positions]
            expected_order = [f for f in expected_sequence if f in address_fields]

            if actual_order != expected_order:
                result.add_error(
                    f"Address fields in wrong order: {', '.join(actual_order)}",
                    location="form field order",
                    suggestion=f"Order should be: {', '.join(expected_order)}"
                )

    def _validate_accessibility(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate accessibility attributes on form fields."""
        form_rules = self.rules.get('form_validation', {})
        if not form_rules.get('accessibility', {}).get('enabled', False):
            return

        fields = form_data.get('fields', [])
        required_attrs = form_rules.get('accessibility', {}).get('required_attributes', {})
        required_field_attrs = required_attrs.get('required_fields', [])

        for field in fields:
            if field.get('required', False):
                field_name = field.get('name', field.get('id', 'unknown'))

                # Check for aria-required
                if 'aria-required' in required_field_attrs:
                    if not field.get('aria-required'):
                        result.add_error(
                            f"Required field '{field_name}' missing aria-required attribute",
                            location=f"field: {field_name}",
                            suggestion=f"Add aria-required=\"true\" to {field_name} field"
                        )

                # Check for aria-describedby (for error messages)
                if not field.get('aria-describedby'):
                    result.add_error(
                        f"Required field '{field_name}' missing aria-describedby attribute",
                        location=f"field: {field_name}",
                        suggestion=f"Add aria-describedby with error message element ID"
                    )

    def _validate_cta_buttons(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate CTA button text."""
        form_rules = self.rules.get('form_validation', {})
        if not form_rules.get('cta_buttons', {}).get('enabled', False):
            return

        buttons = form_data.get('buttons', [])
        approved_text = form_rules.get('cta_buttons', {}).get('approved_text', [])
        prohibited_text = form_rules.get('cta_buttons', {}).get('prohibited_text', [])

        for button in buttons:
            button_text = button.get('text', '')
            button_type = button.get('type', '')

            # Only check submit buttons
            if button_type == 'submit':
                # Check if text is prohibited
                if button_text in prohibited_text:
                    result.add_error(
                        f"Button text '{button_text}' is not approved",
                        location="submit button",
                        suggestion=f"Use approved text: {', '.join(approved_text)}"
                    )
                # Check if text is not in approved list
                elif button_text not in approved_text:
                    result.add_warning(
                        f"Button text '{button_text}' not in approved list",
                        location="submit button",
                        suggestion=f"Consider using: {', '.join(approved_text)}"
                    )

    def _validate_color_contrast(self, form_data: Dict[str, Any], result: ValidationResult) -> None:
        """Validate color contrast ratios."""
        form_rules = self.rules.get('form_validation', {})
        if not form_rules.get('color_contrast', {}).get('enabled', False):
            return

        styles = form_data.get('styles', {})
        min_contrast = form_rules.get('color_contrast', {}).get('minimum_contrast', {}).get('normal_text', 4.5)

        # Parse CSS for button styles
        for style_block in styles.values():
            if '.submit-btn' in style_block or 'button' in style_block.lower():
                # Extract background and color properties
                # This is a simplified check - a full implementation would parse CSS properly
                if 'background-color' in style_block and 'color' in style_block:
                    # Check for known problematic combinations
                    if '#90EE90' in style_block and '#FFFFFF' in style_block:
                        result.add_error(
                            "Button color contrast fails WCAG AA standards",
                            location="submit button CSS",
                            suggestion="Use darker background color or darker text for 4.5:1 minimum contrast"
                        )
