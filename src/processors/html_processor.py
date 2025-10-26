"""
HTML Form Processor

Extracts content and metadata from HTML form submissions.
"""

from pathlib import Path
from typing import Dict, Any, List
from bs4 import BeautifulSoup


class HTMLFormProcessor:
    """Processes HTML forms and extracts validation data."""

    def __init__(self, html_path: str):
        """
        Initialize processor with HTML file path.

        Args:
            html_path: Path to HTML form file
        """
        self.html_path = Path(html_path)
        self.soup = None
        self.form_data = {}

        if not self.html_path.exists():
            raise FileNotFoundError(f"HTML file not found: {html_path}")

        self._load_html()

    def _load_html(self) -> None:
        """Load and parse HTML file."""
        with open(self.html_path, 'r', encoding='utf-8') as f:
            self.soup = BeautifulSoup(f.read(), 'html.parser')

    def extract(self) -> Dict[str, Any]:
        """
        Extract all relevant data from the HTML form.

        Returns:
            Dictionary containing form data
        """
        self.form_data = {
            'metadata': self._extract_metadata(),
            'fields': self._extract_fields(),
            'content': self._extract_content(),
            'structure': self._analyze_structure()
        }

        return self.form_data

    def _extract_metadata(self) -> Dict[str, str]:
        """Extract metadata from HTML (title, meta tags, etc.)."""
        metadata = {}

        # Extract title
        title = self.soup.find('title')
        metadata['title'] = title.text.strip() if title else ''

        # Extract meta tags
        for meta in self.soup.find_all('meta'):
            name = meta.get('name') or meta.get('property', '')
            content = meta.get('content', '')
            if name:
                metadata[name] = content

        return metadata

    def _extract_fields(self) -> List[Dict[str, Any]]:
        """Extract form fields and their values."""
        fields = []

        # Find all form elements
        for form in self.soup.find_all('form'):
            # Text inputs
            for input_elem in form.find_all('input'):
                input_type = input_elem.get('type', 'text')
                if input_type in ['text', 'email', 'tel', 'url', 'number']:
                    fields.append({
                        'type': input_type,
                        'name': input_elem.get('name', ''),
                        'id': input_elem.get('id', ''),
                        'value': input_elem.get('value', ''),
                        'required': input_elem.has_attr('required')
                    })

            # Textareas
            for textarea in form.find_all('textarea'):
                fields.append({
                    'type': 'textarea',
                    'name': textarea.get('name', ''),
                    'id': textarea.get('id', ''),
                    'value': textarea.text.strip(),
                    'required': textarea.has_attr('required')
                })

            # Select dropdowns
            for select in form.find_all('select'):
                selected_option = select.find('option', selected=True)
                fields.append({
                    'type': 'select',
                    'name': select.get('name', ''),
                    'id': select.get('id', ''),
                    'value': selected_option.get('value', '') if selected_option else '',
                    'required': select.has_attr('required')
                })

        return fields

    def _extract_content(self) -> Dict[str, str]:
        """Extract text content from various sections."""
        content = {}

        # Extract headings and their content
        for heading in self.soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            heading_text = heading.text.strip()
            # Get content until next heading
            content_parts = []
            for sibling in heading.find_next_siblings():
                if sibling.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                    break
                content_parts.append(sibling.get_text(strip=True))

            content[heading_text] = ' '.join(content_parts)

        # Extract any standalone paragraphs
        paragraphs = [p.text.strip() for p in self.soup.find_all('p')]
        if paragraphs:
            content['_paragraphs'] = paragraphs

        return content

    def _analyze_structure(self) -> Dict[str, Any]:
        """Analyze document structure."""
        structure = {
            'headings': [],
            'sections': 0,
            'paragraphs': len(self.soup.find_all('p')),
            'lists': len(self.soup.find_all(['ul', 'ol'])),
            'forms': len(self.soup.find_all('form'))
        }

        # Analyze heading hierarchy
        for heading in self.soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            level = int(heading.name[1])
            structure['headings'].append({
                'level': level,
                'text': heading.text.strip()
            })

        structure['sections'] = len([h for h in structure['headings'] if h['level'] <= 2])

        return structure

    def apply_fixes(self, fixes: List[Dict[str, Any]]) -> None:
        """
        Apply suggested fixes to the HTML.

        Args:
            fixes: List of fix dictionaries
        """
        # This will be implemented to modify the HTML based on validation results
        # For now, this is a placeholder
        pass

    def save(self, output_path: str) -> None:
        """
        Save processed/modified HTML to file.

        Args:
            output_path: Path to save the HTML
        """
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(str(self.soup.prettify()))
