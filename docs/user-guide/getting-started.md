# Getting Started with Blue Ridge

Welcome to Blue Ridge! This guide will help you get up and running with automated validation in minutes.

## What is Blue Ridge?

Blue Ridge is an automated review and validation tool that checks your submissions against organizational writing standards and provides immediate, actionable feedback. Think of it as having an expert reviewer available 24/7, providing consistent feedback in seconds instead of days.

## Quick Start (5 Minutes)

### Step 1: Access the Web Interface

1. Open your web browser
2. Navigate to the Blue Ridge interface (typically `web/index.html`)
3. You should see the submission form

### Step 2: Submit Your Content

1. Fill out the form with your content
2. Make sure to complete all required fields
3. Click the "Validate" button

### Step 3: Review Results

You'll see a validation report showing:
- **Status**: Whether your submission passed or needs work
- **Score**: Quality score out of 100
- **Issues**: Any errors or warnings found
- **Suggestions**: Recommended fixes

### Step 4: Make Corrections

For each issue:
1. Review the suggestion
2. Click "Accept" to apply the fix automatically, or
3. Make manual corrections in the form
4. Re-validate to confirm

### Step 5: Submit

Once your submission passes validation:
1. Review the final version
2. Click "Submit" to save
3. Your validated submission is ready!

## Understanding Validation Results

### Status Indicators

- **PASSED**: No errors found, ready to submit
- **FAILED**: Errors found, corrections needed

### Severity Levels

- **Error** (Red): Must be fixed before submission
- **Warning** (Yellow): Should be addressed for quality
- **Info** (Blue): Optional improvements

### Quality Score

- **90-100**: Excellent, publication ready
- **70-89**: Good, minor improvements needed
- **50-69**: Fair, several issues to address
- **Below 50**: Needs significant revision

## Common Validation Issues

### Missing Required Sections

**Problem**: Your submission is missing a required section like "Summary" or "Justification"

**Fix**: Add the missing section with appropriate content

**Example**:
```
Error: Missing required section: Summary
Suggestion: Add a 'Summary' section to the document
```

### Sentence Too Long

**Problem**: Sentences exceed the maximum word count (typically 25 words)

**Fix**: Break long sentences into shorter, clearer ones

**Example**:
```
Warning: Sentence exceeds maximum length (32 > 25 words)
Location: Details, sentence 2
Suggestion: Break into shorter sentences for clarity
```

### Prohibited Terms

**Problem**: Your content contains terms that shouldn't be in final submissions (like "TBD", "TODO")

**Fix**: Replace placeholder text with actual content

**Example**:
```
Error: Prohibited term found: 'TBD'
Location: Justification
Suggestion: Remove or replace 'TBD' before submission
```

### Character Limit Exceeded

**Problem**: A section exceeds its character limit

**Fix**: Condense the content or remove unnecessary details

**Example**:
```
Error: 'Summary' exceeds character limit (742 > 500)
Suggestion: Reduce 'Summary' to 500 characters or less
```

## Tips for Success

### 1. Start Early
Don't wait until the last minute. Give yourself time to address validation issues.

### 2. Review Writing Guidelines
Familiarize yourself with your organization's writing standards before starting.

### 3. Use Suggestions
The auto-suggestions are based on approved standards. Accept them when applicable.

### 4. Validate Often
Run validation multiple times as you write, not just at the end.

### 5. Learn from Patterns
If you see the same issues repeatedly, adjust your writing style accordingly.

## FAQs

### Can I override validation errors?

No. Errors must be fixed before submission. This ensures consistency and quality across all submissions.

### Why did my submission fail when it looks fine to me?

Validation checks against specific organizational standards that may differ from general writing practices. Review the specific errors to understand what's required.

### Can I save my work and come back later?

Yes! Use the "Save Draft" button to save your progress. You can return anytime to continue.

### What if I disagree with a suggestion?

Errors are non-negotiable, but warnings are suggestions for improvement. You can choose not to apply warning fixes, though it may affect your quality score.

### How long does validation take?

Typically just a few seconds, even for long documents.

### Can I validate multiple documents at once?

Currently, the web interface validates one document at a time. For batch validation, use the command-line tool (see Advanced Usage).

## Getting Help

### In-App Help
Click the "?" icon next to any field for context-specific help.

### Documentation
- [Writing Guidelines](../guides/writing-guide.md)
- [Validation Rules](../technical/validation-rules.md)
- [Advanced Features](advanced-usage.md)

### Support
If you encounter issues:
1. Check this guide and FAQs
2. Review the error message carefully
3. Contact your team administrator
4. Submit a bug report if technical issues persist

## Next Steps

Now that you know the basics:

1. **Practice**: Try validating a test document
2. **Explore**: Review the writing guidelines
3. **Learn**: Check out [Advanced Usage](advanced-usage.md) for power features
4. **Optimize**: Review [Best Practices](best-practices.md)

---

**Ready to get started? Open the web interface and submit your first validation!**
