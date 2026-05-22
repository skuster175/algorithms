# Timestamp Log Parser

**Difficulty:** Easy

## Description
Implement utilities to parse timestamps from log entries in multiple formats, convert between timezones, and compute time differences. Support ISO 8601, Unix epoch, and common log formats.

## Purpose
Date/time parsing is a ubiquitous requirement in data engineering, log analysis, and compliance. This problem tests **string parsing**, **datetime library usage**, and handling **timezone conversions** — all essential for processing financial transaction timestamps.

## Pseudocode
```
function parse_timestamp(log_line):
    patterns = [ISO_8601, UNIX_EPOCH, COMMON_LOG]
    for pattern in patterns:
        match = try_parse(log_line, pattern)
        if match:
            return normalize_to_utc(match)
    raise ParseError

function time_diff(ts1, ts2):
    return abs(ts1 - ts2) in seconds
```

## Complexity
- **Time:** O(n) per line for parsing
- **Space:** O(1)

## Key Concepts
- Multiple datetime format parsing
- Timezone handling
- String pattern matching
