"""
Git Committer

Automates git commits for validated changes.
"""

from pathlib import Path
from typing import Dict, Any, Optional
import subprocess


class GitCommitter:
    """Handles automated git commits."""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize git committer.

        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.git_config = config.get('git', {})

    def commit_validation(self, file_path: str, validation_result) -> bool:
        """
        Commit validated changes to git.

        Args:
            file_path: Path to the file that was validated
            validation_result: ValidationResult object

        Returns:
            True if commit successful, False otherwise
        """
        if not self.git_config.get('auto_commit', False):
            return False

        try:
            # Check if we're in a git repository
            if not self._is_git_repo():
                print("Warning: Not a git repository. Skipping commit.")
                return False

            # Stage the file
            subprocess.run(['git', 'add', file_path], check=True)

            # Generate commit message
            message = self._generate_commit_message(file_path, validation_result)

            # Configure git author if specified
            author_name = self.git_config.get('author', {}).get('name')
            author_email = self.git_config.get('author', {}).get('email')

            commit_cmd = ['git', 'commit', '-m', message]

            if author_name and author_email:
                commit_cmd.extend([
                    '--author',
                    f"{author_name} <{author_email}>"
                ])

            # Commit
            subprocess.run(commit_cmd, check=True)

            print(f"Changes committed successfully: {Path(file_path).name}")
            return True

        except subprocess.CalledProcessError as e:
            print(f"Git commit failed: {e}")
            return False

    def _is_git_repo(self) -> bool:
        """Check if current directory is a git repository."""
        try:
            subprocess.run(
                ['git', 'rev-parse', '--git-dir'],
                check=True,
                capture_output=True
            )
            return True
        except subprocess.CalledProcessError:
            return False

    def _generate_commit_message(self, file_path: str, result) -> str:
        """
        Generate commit message based on validation results.

        Args:
            file_path: Path to validated file
            result: ValidationResult object

        Returns:
            Formatted commit message
        """
        prefix = self.git_config.get('commit_prefix', '[blue-ridge]')
        filename = Path(file_path).name

        # Get template or use default
        template = self.git_config.get('commit_template', '')

        if template:
            message = template.format(
                prefix=prefix,
                filename=filename,
                deviation_count=result.error_count + result.warning_count,
                fix_count=len(result.get_fixes()) if result.has_fixable_issues() else 0,
                score=result.score
            )
        else:
            # Default message
            status = "validated" if result.is_valid() else "validated with issues"
            message = f"{prefix} {status}: {filename}\n\n"
            message += f"- Errors: {result.error_count}\n"
            message += f"- Warnings: {result.warning_count}\n"
            message += f"- Score: {result.score}/100"

        return message

    def get_git_status(self) -> Optional[str]:
        """
        Get current git status.

        Returns:
            Git status output or None if not a git repo
        """
        try:
            result = subprocess.run(
                ['git', 'status', '--short'],
                check=True,
                capture_output=True,
                text=True
            )
            return result.stdout
        except subprocess.CalledProcessError:
            return None
