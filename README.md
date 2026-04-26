# Event Processor

## Overview
A robust command-line program to parse and analyze authentication events from `events.log`.

## Prerequisites
- Python 3.6 or higher

## Installation
1. Clone or download the project.

2. Run the setup script for your OS:
   - On Windows (PowerShell): `.\setup.ps1` (This will install Python automatically if not present using winget, then set up the virtual environment.)
   - On Unix-like systems (Linux/macOS): `chmod +x setup.sh && ./setup.sh` (This will check for Python3 and provide installation instructions if not found, then set up the virtual environment.)

3. Activate the virtual environment:
   - On Windows: `venv\Scripts\activate`
   - On Unix-like: `source venv/bin/activate`

## Features
- Safe parsing of inconsistent log lines
- Session-level aggregation (timestamps, users, IPs, outcomes)
- Suspicious activity detection
- JSON output + human-readable summary

## Usage
```bash
python event_processor.py --input events.log --fail-threshold 3 --output report.json
```

## Testing
To run the test suite, ensure the virtual environment is activated, then:
```bash
python -m pytest tests/
```
or
```bash
python -m unittest discover tests/
```
