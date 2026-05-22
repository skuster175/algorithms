"""PII Masking Utility."""
import re


def mask_email(email: str) -> str:
    """Mask an email address: keep first letter of local part and full domain."""
    if "@" not in email:
        raise ValueError(f"Invalid email: {email}")
    local, domain = email.split("@", 1)
    if not local:
        raise ValueError(f"Invalid email: {email}")
    masked_local = local[0] + "*" * (len(local) - 1)
    return f"{masked_local}@{domain}"


def mask_phone(phone: str) -> str:
    """Mask a phone number: show only last 4 digits."""
    digits = re.sub(r"\D", "", phone)
    if len(digits) < 4:
        return "*" * len(digits)
    masked_digits = "*" * (len(digits) - 4) + digits[-4:]
    result = []
    digit_idx = 0
    for ch in phone:
        if ch.isdigit():
            result.append(masked_digits[digit_idx])
            digit_idx += 1
        else:
            result.append(ch)
    return "".join(result)


def mask_generic(text: str) -> str:
    """Redact text entirely, preserving length with asterisks."""
    return "*" * len(text)


def mask_pii(text: str, pii_type: str) -> str:
    """Mask PII based on type.

    Args:
        text: The PII string to mask.
        pii_type: One of "email", "phone", or "other".

    Returns:
        Masked string.
    """
    if pii_type == "email":
        return mask_email(text)
    elif pii_type == "phone":
        return mask_phone(text)
    else:
        return mask_generic(text)
