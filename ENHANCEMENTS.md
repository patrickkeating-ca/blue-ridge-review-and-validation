# Blue Ridge - Enhancements Roadmap

This document tracks planned enhancements and future features for the Blue Ridge automated review tool.

## Status Legend
- **Planned** - Feature identified, not yet in development
- **In Progress** - Currently being implemented
- **Completed** - Feature implemented and merged

---

## User-Provided HTML File Validation

**Status**: Planned
**Priority**: High
**Target Release**: Phase 2

### Description

Allow users to point to their own HTML files for validation instead of only using the pre-built sample forms.

### Current State

Currently, the system validates a pre-built sample form located at:
- `data/input/sample-form.html`

This sample form intentionally contains standards violations to demonstrate the validation capabilities.

### Proposed Enhancement

Enable users to:
1. Specify a custom HTML file path via command-line argument
2. Specify a custom HTML file path via web interface (file upload)
3. Validate multiple HTML files in batch mode
4. Point to a directory and validate all HTML files within it

### Implementation Options

#### Option 1: Command-Line Interface
```bash
# Validate a specific file
python src/main.py --input path/to/user-form.html

# Validate multiple files
python src/main.py --input file1.html file2.html file3.html

# Validate all HTML files in a directory
python src/main.py --input-dir path/to/forms/
```

#### Option 2: Web Interface
- Add file upload button to web interface
- Allow drag-and-drop of HTML files
- Display validation results in browser
- Option to download correction reports

#### Option 3: Configuration File
```yaml
# config/validation-jobs.yaml
validation_jobs:
  - name: "Account Forms"
    input_files:
      - "forms/signup.html"
      - "forms/login.html"
    standards: "data/guides/form-standards.md"

  - name: "Dashboard Forms"
    input_dir: "forms/dashboard/"
    standards: "data/guides/form-standards.md"
```

### Technical Requirements

1. **File Path Validation**
   - Verify file exists before processing
   - Check file has `.html` or `.htm` extension
   - Validate file permissions (readable)
   - Handle invalid paths gracefully with clear error messages

2. **Security Considerations**
   - Sanitize file paths to prevent directory traversal attacks
   - Limit file size (e.g., max 5MB per file)
   - Validate HTML structure before processing
   - Consider sandboxing for untrusted files

3. **Error Handling**
   - Clear error messages for file not found
   - Handle malformed HTML gracefully
   - Timeout for large files
   - Provide helpful troubleshooting guidance

4. **Output Options**
   - Generate separate reports for each validated file
   - Option for combined summary report
   - Naming convention: `report-{filename}-{timestamp}.md`

### User Experience

**Before Enhancement**:
```bash
# Users must manually replace sample-form.html
# No way to validate their own files easily
```

**After Enhancement**:
```bash
# Simple one-liner to validate any file
python src/main.py --input my-signup-form.html

# Output:
# ✓ Validated: my-signup-form.html
# ✗ 5 errors found
# ⚠ 3 warnings found
# ℹ 2 suggestions
# 📄 Report: reports/report-my-signup-form-20250115.md
```

### Dependencies

- Update `src/main.py` to accept file path arguments
- Update `src/processors/html_processor.py` for flexible file loading
- Update `config/config.yaml` to support dynamic input paths
- Add input validation utilities
- Update documentation (README, user guide)

### Testing Requirements

- Unit tests for file path validation
- Integration tests with various HTML file structures
- Test with malformed HTML
- Test with non-existent files
- Test with directory traversal attempts
- Test with very large files

### Documentation Updates

- Update QUICKSTART.md with new usage examples
- Update docs/user-guide/getting-started.md
- Add CLI reference documentation
- Update README with new features

---

## Additional Planned Enhancements

### Custom Standards Files

**Status**: Planned
**Priority**: Medium

Allow users to specify custom standards files instead of only using the built-in ones.

```bash
python src/main.py --input form.html --standards my-custom-standards.md
```

### VS Code Integration

**Status**: Planned
**Priority**: Medium

Provide a VS Code extension that:
- Validates HTML on save
- Shows inline errors and warnings
- Suggests fixes with one-click application
- Integrates with GitHub Copilot

**Rationale**: Some users prefer VS Code with Copilot instead of Claude Code.

### Interactive Fix Mode

**Status**: Planned
**Priority**: Low

Instead of just reporting violations, offer to fix them interactively:

```bash
python src/main.py --input form.html --interactive

# Output:
# Error: Label "first name" should be "First Name" (Title Case)
# Fix automatically? [y/n/a/q] (y=yes, n=no, a=all, q=quit)
```

### Automated Testing Integration

**Status**: Planned
**Priority**: Medium

Integrate with CI/CD pipelines:
- GitHub Actions workflow template
- Pre-commit hooks
- Exit codes for automation (0 = pass, 1 = fail)

```yaml
# .github/workflows/validate-forms.yml
name: Validate Forms
on: [push, pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Blue Ridge Validation
        run: python src/main.py --input-dir forms/ --fail-on-error
```

### Web API

**Status**: Planned
**Priority**: Low

RESTful API for form validation:

```bash
curl -X POST https://api.blue-ridge.dev/validate \
  -F "file=@signup-form.html" \
  -F "standards=form-standards"
```

### Real-Time Validation Server

**Status**: Planned
**Priority**: Low

Live validation as users type in the web interface (similar to linters).

### Standards Library

**Status**: Planned
**Priority**: Medium

Pre-built standards for common use cases:
- `standards/fintech-forms.md`
- `standards/healthcare-hipaa-forms.md`
- `standards/government-508-forms.md`
- `standards/ecommerce-forms.md`

### Validation History & Analytics

**Status**: Planned
**Priority**: Low

Track validation history over time:
- Trends in error rates
- Most common violations
- Quality score improvements
- Team/project dashboards

---

## How to Contribute Enhancement Ideas

1. Create an issue on GitHub with the `enhancement` label
2. Provide use case and rationale
3. Include implementation ideas if you have them
4. Community discussion and prioritization

---

## Version History

| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 1.0 | 2025-01-15 | Initial enhancements document | Blue Ridge Team |
