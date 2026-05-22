# PII Masking Utility

**Difficulty:** Easy-Medium

## Description
Implement a function that masks Personally Identifiable Information (PII) in strings per rules:
- **Emails:** Keep first letter and domain, mask the rest (e.g., `j****@example.com`)
- **Phone numbers:** Show only the last 4 digits (e.g., `***-***-1234`)
- **Other sensitive fields:** Redact entirely, preserving length with asterisk padding

## Purpose
PII masking is a core compliance requirement in finance, healthcare, and any regulated industry (GDPR, PCI-DSS, HIPAA). This problem tests **string manipulation**, **regex pattern matching**, and **rule-based processing**.

## Pseudocode
```
function mask_pii(text, pii_type):
    if pii_type == "email":
        local, domain = split(text, "@")
        masked_local = local[0] + "*" * (len(local) - 1)
        return masked_local + "@" + domain
    elif pii_type == "phone":
        digits = extract_digits(text)
        return "*" * (len(digits) - 4) + digits[-4:]
    else:
        return "*" * len(text)
```

## Complexity
- **Time:** O(n) per string
- **Space:** O(n) for output

## Key Concepts
- String manipulation and regex
- Rule-based processing
- Data privacy compliance patterns
