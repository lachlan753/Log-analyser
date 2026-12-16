# Log Analyser

A Python tool that scans SSH authentication logs for failed login attempts and flags IP addresses that may be carrying out brute-force attacks.

## Requirements

- Python 3
- No external libraries

## Usage

Place the log file in the same folder as the script, then run:

```
python analyser.py
```

The script reads `authenticator.log` by default. The alert threshold is set by `THRESHOLD` at the top of `analyser.py` (default: 3).

## Example output

```
[ALERT] Possible brute force from 198.51.100.7 (3 failed attempts)
```

## How it works

- Reads the log file line by line
- Selects lines containing `Failed password`
- Extracts the source IP address from each failed attempt
- Counts failures per IP using a dictionary
- Flags any IP whose failure count meets or exceeds the threshold

## Planned features

- Time-window detection (e.g. 5+ failures within 60 seconds)
- Detection of a successful login following repeated failures (possible compromise)
- Password-spraying detection (one IP trying many usernames)
- Command-line arguments for the log file and threshold
- Regex-based parsing to handle varied log formats
- MITRE ATT&CK technique mapping for each alert
