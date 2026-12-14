# QA Practice

![Tests](https://github.com/Jamesyao0818/qa-practice/actions/workflows/tests.yml/badge.svg)

Small practice project for software QA skills: log checking, exit codes, and automated tests.

## What's inside

| File | What it does |
|---|---|
| `check_log.sh` | Bash script: counts ERROR lines in a log, exits 0 (PASS), 1 (FAIL) or 2 (could not test) |
| `log_checker.py` | The same check in Python |
| `test_log_checker.py` | pytest tests, including boundary values and invalid input |

## How to run

    ./check_log.sh app.log 10
    python3 -m venv .venv && source .venv/bin/activate
    pip install pytest
    pytest -v

## Bugs found while testing

- **False PASS:** an invalid limit (`abc`) made the script report PASS. Fixed with input validation.
- **False FAIL:** an INFO line containing the word "ERROR" was counted as an error. Fixed by checking only the log level column.
