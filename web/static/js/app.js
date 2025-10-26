// Blue Ridge Web Application

// Character counters
document.addEventListener('DOMContentLoaded', function() {
    const fields = ['summary', 'details', 'justification'];

    fields.forEach(field => {
        const textarea = document.getElementById(field);
        const counter = document.getElementById(`${field}-count`);

        if (textarea && counter) {
            textarea.addEventListener('input', function() {
                counter.textContent = this.value.length;
            });
        }
    });

    // Form submission handler
    const form = document.getElementById('validation-form');
    if (form) {
        form.addEventListener('submit', handleValidation);
    }

    // Save draft handler
    const saveDraftBtn = document.getElementById('save-draft');
    if (saveDraftBtn) {
        saveDraftBtn.addEventListener('click', saveDraft);
    }

    // New validation handler
    const newValidationBtn = document.getElementById('new-validation');
    if (newValidationBtn) {
        newValidationBtn.addEventListener('click', resetForm);
    }

    // Apply fixes handler
    const applyFixesBtn = document.getElementById('apply-fixes');
    if (applyFixesBtn) {
        applyFixesBtn.addEventListener('click', applyFixes);
    }

    // Download report handler
    const downloadReportBtn = document.getElementById('download-report');
    if (downloadReportBtn) {
        downloadReportBtn.addEventListener('click', downloadReport);
    }

    // Load draft if exists
    loadDraft();
});

// Handle form validation
function handleValidation(event) {
    event.preventDefault();

    const formData = getFormData();
    const validateBtn = document.getElementById('validate-btn');

    // Show loading state
    validateBtn.classList.add('loading');
    validateBtn.disabled = true;
    validateBtn.textContent = 'Validating...';

    // Simulate validation (in production, this would call the Python backend)
    setTimeout(() => {
        const results = validateForm(formData);
        displayResults(results);

        // Reset button
        validateBtn.classList.remove('loading');
        validateBtn.disabled = false;
        validateBtn.textContent = 'Validate';
    }, 1500);
}

// Get form data
function getFormData() {
    return {
        title: document.getElementById('document-title').value,
        author: document.getElementById('author').value,
        summary: document.getElementById('summary').value,
        details: document.getElementById('details').value,
        justification: document.getElementById('justification').value
    };
}

// Validate form (client-side simulation)
// In production, this would call the Python backend
function validateForm(formData) {
    const issues = [];
    let score = 100;

    // Check for prohibited terms
    const prohibitedTerms = ['TBD', 'TODO', 'FIXME'];
    Object.entries(formData).forEach(([field, value]) => {
        prohibitedTerms.forEach(term => {
            if (value.toUpperCase().includes(term)) {
                issues.push({
                    severity: 'error',
                    message: `Prohibited term found: '${term}'`,
                    location: field,
                    suggestion: `Remove or replace '${term}' before submission`
                });
                score -= 10;
            }
        });
    });

    // Check character limits
    const limits = {
        summary: { min: 250, max: 500 },
        details: { min: 500, max: 2000 },
        justification: { min: 250, max: 1000 }
    };

    Object.entries(limits).forEach(([field, limit]) => {
        const length = formData[field].length;
        if (length < limit.min) {
            issues.push({
                severity: 'error',
                message: `'${field}' is too short (${length} < ${limit.min} characters)`,
                location: field,
                suggestion: `Expand '${field}' to at least ${limit.min} characters`
            });
            score -= 10;
        } else if (length > limit.max) {
            issues.push({
                severity: 'error',
                message: `'${field}' exceeds character limit (${length} > ${limit.max})`,
                location: field,
                suggestion: `Reduce '${field}' to ${limit.max} characters or less`
            });
            score -= 10;
        }
    });

    // Check sentence length
    Object.entries(formData).forEach(([field, value]) => {
        const sentences = value.split(/[.!?]+/).filter(s => s.trim());
        sentences.forEach((sentence, index) => {
            const wordCount = sentence.trim().split(/\s+/).length;
            if (wordCount > 25) {
                issues.push({
                    severity: 'warning',
                    message: `Sentence exceeds maximum length (${wordCount} > 25 words)`,
                    location: `${field}, sentence ${index + 1}`,
                    suggestion: 'Break into shorter sentences for clarity'
                });
                score -= 5;
            }
        });
    });

    // Ensure score doesn't go below 0
    score = Math.max(0, score);

    return {
        isValid: issues.filter(i => i.severity === 'error').length === 0,
        score: score,
        issues: issues,
        errorCount: issues.filter(i => i.severity === 'error').length,
        warningCount: issues.filter(i => i.severity === 'warning').length,
        infoCount: issues.filter(i => i.severity === 'info').length
    };
}

// Display validation results
function displayResults(results) {
    const resultsSection = document.getElementById('results-section');
    const resultsSummary = document.getElementById('results-summary');
    const resultsDetails = document.getElementById('results-details');

    // Show results section
    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth' });

    // Display summary
    resultsSummary.className = `results-summary ${results.isValid ? 'passed' : 'failed'}`;
    resultsSummary.innerHTML = `
        <div class="summary-header">
            ${results.isValid ? '✓ PASSED' : '✗ FAILED'}
        </div>
        <p>Your submission has been validated against writing standards.</p>
        <div class="summary-stats">
            <div class="stat-item">
                <div class="stat-value">${results.score}</div>
                <div class="stat-label">Score</div>
            </div>
            <div class="stat-item">
                <div class="stat-value" style="color: var(--error-color)">${results.errorCount}</div>
                <div class="stat-label">Errors</div>
            </div>
            <div class="stat-item">
                <div class="stat-value" style="color: var(--warning-color)">${results.warningCount}</div>
                <div class="stat-label">Warnings</div>
            </div>
            <div class="stat-item">
                <div class="stat-value" style="color: var(--info-color)">${results.infoCount}</div>
                <div class="stat-label">Info</div>
            </div>
        </div>
    `;

    // Display detailed issues
    if (results.issues.length > 0) {
        const issuesHTML = results.issues.map(issue => `
            <div class="issue-card ${issue.severity}">
                <div class="issue-header">
                    <span class="issue-severity">${issue.severity}</span>
                </div>
                <div class="issue-message">${issue.message}</div>
                ${issue.location ? `<div class="issue-location">Location: ${issue.location}</div>` : ''}
                ${issue.suggestion ? `
                    <div class="issue-suggestion">
                        <span class="suggestion-label">Suggestion:</span> ${issue.suggestion}
                    </div>
                ` : ''}
            </div>
        `).join('');

        resultsDetails.innerHTML = `
            <h3>Issues Found</h3>
            <div class="issue-list">
                ${issuesHTML}
            </div>
        `;
    } else {
        resultsDetails.innerHTML = '<p>No issues found! Your submission meets all requirements.</p>';
    }

    // Show/hide apply fixes button
    const applyFixesBtn = document.getElementById('apply-fixes');
    if (results.issues.some(i => i.suggestion)) {
        applyFixesBtn.style.display = 'inline-block';
    } else {
        applyFixesBtn.style.display = 'none';
    }

    // Store results for later use
    window.currentResults = results;
}

// Save draft to local storage
function saveDraft() {
    const formData = getFormData();
    localStorage.setItem('blueRidgeDraft', JSON.stringify(formData));
    alert('Draft saved successfully!');
}

// Load draft from local storage
function loadDraft() {
    const draft = localStorage.getItem('blueRidgeDraft');
    if (draft) {
        const formData = JSON.parse(draft);
        Object.entries(formData).forEach(([key, value]) => {
            let fieldId = key;
            if (key === 'title') fieldId = 'document-title';

            const field = document.getElementById(fieldId);
            if (field) {
                field.value = value;
                // Trigger input event to update character counters
                field.dispatchEvent(new Event('input'));
            }
        });
    }
}

// Reset form
function resetForm() {
    document.getElementById('validation-form').reset();
    document.getElementById('results-section').style.display = 'none';
    localStorage.removeItem('blueRidgeDraft');

    // Reset character counters
    ['summary', 'details', 'justification'].forEach(field => {
        const counter = document.getElementById(`${field}-count`);
        if (counter) counter.textContent = '0';
    });

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Apply suggested fixes (placeholder)
function applyFixes() {
    alert('Auto-fix feature coming soon! For now, please manually apply the suggested corrections.');
}

// Download report
function downloadReport() {
    if (!window.currentResults) {
        alert('No results to download');
        return;
    }

    const formData = getFormData();
    const results = window.currentResults;

    // Generate markdown report
    const report = generateMarkdownReport(formData, results);

    // Create blob and download
    const blob = new Blob([report], { type: 'text/markdown' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `validation_report_${Date.now()}.md`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// Generate markdown report
function generateMarkdownReport(formData, results) {
    const timestamp = new Date().toLocaleString();

    let report = `# Blue Ridge Validation Report\n\n`;
    report += `**Generated:** ${timestamp}\n\n`;
    report += `## Document Information\n\n`;
    report += `- **Title:** ${formData.title}\n`;
    report += `- **Author:** ${formData.author}\n\n`;
    report += `## Summary\n\n`;
    report += `- **Status:** ${results.isValid ? 'PASSED' : 'FAILED'}\n`;
    report += `- **Score:** ${results.score}/100\n`;
    report += `- **Errors:** ${results.errorCount}\n`;
    report += `- **Warnings:** ${results.warningCount}\n`;
    report += `- **Info:** ${results.infoCount}\n\n`;

    if (results.issues.length > 0) {
        report += `## Issues\n\n`;
        results.issues.forEach((issue, index) => {
            report += `### ${issue.severity.toUpperCase()} ${index + 1}\n\n`;
            report += `**Message:** ${issue.message}\n\n`;
            if (issue.location) {
                report += `**Location:** ${issue.location}\n\n`;
            }
            if (issue.suggestion) {
                report += `**Suggestion:** ${issue.suggestion}\n\n`;
            }
        });
    }

    report += `---\n\n`;
    report += `*Generated by Blue Ridge - Automated Review and Validation Tool*\n`;

    return report;
}
