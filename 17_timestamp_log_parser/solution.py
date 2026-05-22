"""Timestamp Log Parser — multi-format datetime utilities."""
from datetime import datetime, timezone, timedelta
import re


FORMATS = [
    "%Y-%m-%dT%H:%M:%S%z",       # ISO 8601 with tz
    "%Y-%m-%dT%H:%M:%S",          # ISO 8601 without tz
    "%Y-%m-%d %H:%M:%S",          # Common datetime
    "%d/%b/%Y:%H:%M:%S %z",       # Common log format
]


def parse_timestamp(text: str) -> datetime:
    """Parse a timestamp string in various formats, returning UTC datetime.

    Args:
        text: Timestamp string.

    Returns:
        datetime object in UTC.

    Raises:
        ValueError: If no format matches.
    """
    text = text.strip()

    # Try Unix epoch (integer or float)
    try:
        epoch = float(text)
        return datetime.fromtimestamp(epoch, tz=timezone.utc)
    except ValueError:
        pass

    for fmt in FORMATS:
        try:
            dt = datetime.strptime(text, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc)
        except ValueError:
            continue

    raise ValueError(f"Unable to parse timestamp: {text}")


def time_diff_seconds(ts1: str, ts2: str) -> float:
    """Compute absolute time difference in seconds between two timestamp strings."""
    dt1 = parse_timestamp(ts1)
    dt2 = parse_timestamp(ts2)
    return abs((dt1 - dt2).total_seconds())


def extract_timestamp_from_log(log_line: str) -> datetime | None:
    """Extract and parse the first timestamp found in a log line."""
    patterns = [
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:?\d{2}",
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}",
        r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}",
        r"\d{2}/[A-Z][a-z]{2}/\d{4}:\d{2}:\d{2}:\d{2} [+-]\d{4}",
    ]
    for pattern in patterns:
        match = re.search(pattern, log_line)
        if match:
            try:
                return parse_timestamp(match.group())
            except ValueError:
                continue
    return None
