# Form Standards Guide

This guide defines the standards for HTML form submissions in fintech applications. All forms will be validated against these requirements.

**Version**: 1.0
**Effective Date**: 2025-01-15
**Last Updated**: 2025-01-15

## Field Label Standards

### Casing Requirements

All form field labels MUST use **Title Case**.

**Title Case Rules**:
- Capitalize the first and last words
- Capitalize all major words (nouns, verbs, adjectives, adverbs)
- Lowercase articles (a, an, the), coordinating conjunctions (and, but, or), and prepositions (of, in, on) unless they are the first or last word

**Correct Examples**:
- "First Name"
- "Last Name"
- "Email Address"
- "Date Of Birth"
- "Street Address"
- "Zip Code"
- "Account Type"

**Incorrect Examples**:
- "first name" (lowercase)
- "Last name" (sentence case)
- "Date of birth" (sentence case)
- "account type" (lowercase)

## Field Order Standards

### Address Field Sequence

Address-related fields MUST appear in the following order:
1. Street Address
2. City
3. **State** (must come before Zip Code)
4. **Zip Code** (must come after State)

**Rationale**: This follows the standard US mailing address format and user expectations.

**Violation Example**:
```html
<!-- WRONG ORDER -->
<input name="city">
<input name="zip">    <!-- Zip before State -->
<input name="state">
```

**Correct Example**:
```html
<!-- CORRECT ORDER -->
<input name="city">
<input name="state">  <!-- State before Zip -->
<input name="zip">
```

## Required Field Standards

### Accessibility Requirements

All required fields MUST include:
1. `aria-required="true"` attribute
2. Visual indication (asterisk or "required" text)
3. Error state styling and messaging
4. `required` HTML5 attribute

**Example - Email Field (Required)**:
```html
<div class="form-group">
    <label for="email">
        Email Address <span class="required">*</span>
    </label>
    <input
        type="email"
        id="email"
        name="email"
        required
        aria-required="true"
        aria-describedby="email-error"
    >
    <span id="email-error" class="error-message" role="alert"></span>
</div>
```

### Common Required Fields

The following fields are typically required for account signup:
- Email Address
- Password (if applicable)
- First Name
- Last Name
- Date of Birth (for age verification)

## Call-to-Action (CTA) Standards

### Button Text

Submit buttons MUST use standard, clear text.

**Approved CTA Text**:
- "Submit"
- "Create Account"
- "Sign Up"
- "Register"

**Prohibited CTA Text**:
- "Let's go" (too casual)
- "Go" (too vague)
- "Click here" (not descriptive)
- "OK" (not specific)

**Standard**: Use "Submit" for generic form submissions.

### Button Styling

CTA buttons MUST meet WCAG AA accessibility standards:

**Color Contrast Requirements**:
- Text-to-background contrast ratio: **minimum 4.5:1** for normal text
- For large text (18pt+ or 14pt+ bold): minimum 3:1

**Incorrect Example** (Fails WCAG AA):
```css
.submit-btn {
    background-color: #90EE90; /* Light green */
    color: #FFFFFF;            /* White */
    /* Contrast ratio: 2.1:1 - FAILS */
}
```

**Correct Example** (Passes WCAG AA):
```css
.submit-btn {
    background-color: #0066CC; /* Blue */
    color: #FFFFFF;            /* White */
    /* Contrast ratio: 7.7:1 - PASSES */
}
```

## Privacy and Security Standards

### Prohibited Personal Information

Do NOT collect the following sensitive information without explicit business need and security measures:
- Social Security Numbers (SSN)
- Phone numbers (unless required for 2FA)
- Driver's license numbers
- Passport numbers
- Credit card numbers (unless part of payment flow)

### Data Minimization

Only collect information that is:
- Necessary for account creation
- Required by regulation (e.g., age verification)
- Essential for the stated purpose

## Validation Rules

This guide enforces the following validation rules:

### Errors (Must Fix)
- Field labels not in Title Case
- Required fields missing `aria-required` attribute
- Required fields missing error state elements
- Field order violations (State/Zip Code)
- CTA button text not approved
- CTA button failing WCAG AA contrast requirements
- Collection of prohibited PII without justification

### Warnings (Should Fix)
- Missing `required` HTML5 attribute on required fields
- Missing visual required indicator (asterisk)
- Inconsistent input styling
- Missing form validation

### Info (Best Practices)
- Consider adding autocomplete attributes
- Consider progressive disclosure for complex forms
- Consider inline validation for better UX
- Consider accessibility testing with screen readers

## Examples

### Good Example: Complete Required Field

```html
<div class="form-group">
    <label for="email">
        Email Address <span class="required" aria-label="required">*</span>
    </label>
    <input
        type="email"
        id="email"
        name="email"
        autocomplete="email"
        required
        aria-required="true"
        aria-describedby="email-error email-hint"
    >
    <span id="email-hint" class="hint">We'll never share your email</span>
    <span id="email-error" class="error-message" role="alert" aria-live="polite"></span>
</div>
```

**Why it works**:
- Title Case label ("Email Address")
- Required indicator (asterisk)
- `aria-required="true"`
- `required` HTML5 attribute
- Error state element with ARIA
- Helpful hint text
- Autocomplete attribute

### Bad Example: Non-Compliant Field

```html
<div class="form-group">
    <label for="email">email address</label>
    <input type="email" id="email" name="email">
</div>
```

**Problems**:
- Lowercase label (should be "Email Address")
- Missing required attributes
- No error state
- No required indicator
- No accessibility attributes

## Compliance Checklist

All forms must pass the following checklist:

- [ ] All field labels use Title Case
- [ ] Address fields in correct order (Address → City → State → Zip)
- [ ] Required fields have `aria-required="true"`
- [ ] Required fields have error state elements
- [ ] CTA button uses approved text ("Submit")
- [ ] CTA button meets WCAG AA contrast (4.5:1 minimum)
- [ ] No prohibited PII collected without justification
- [ ] All interactive elements keyboard accessible
- [ ] Form has proper semantic HTML structure

## Version History

| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 1.0 | 2025-01-15 | Initial form standards | Blue Ridge Team |

---

**These standards ensure consistency, accessibility, and compliance across all form implementations.**
