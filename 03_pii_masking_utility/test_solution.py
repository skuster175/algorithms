"""Tests for PII Masking Utility."""
import pytest
from solution import mask_pii, mask_email, mask_phone, mask_generic


def test_mask_email_basic():
    assert mask_pii("john@example.com", "email") == "j***@example.com"


def test_mask_email_single_char():
    assert mask_pii("j@test.com", "email") == "j@test.com"


def test_mask_email_long_local():
    assert mask_pii("alexander@corp.net", "email") == "a********@corp.net"


def test_mask_phone_us_format():
    assert mask_pii("555-123-4567", "phone") == "***-***-4567"


def test_mask_phone_digits_only():
    assert mask_pii("5551234567", "phone") == "******4567"


def test_mask_phone_international():
    assert mask_pii("+1-555-123-4567", "phone") == "+*-***-***-4567"


def test_mask_phone_short():
    assert mask_pii("123", "phone") == "***"


def test_mask_generic():
    assert mask_pii("John Doe", "other") == "********"


def test_mask_generic_ssn():
    assert mask_pii("123-45-6789", "other") == "***********"


def test_mask_generic_preserves_length():
    text = "sensitive data here"
    assert len(mask_pii(text, "other")) == len(text)


def test_invalid_email():
    with pytest.raises(ValueError):
        mask_email("not_an_email")
