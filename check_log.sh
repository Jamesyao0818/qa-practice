#!/bin/bash
# check_log.sh - fail if the log has too many errors

LOG_FILE="${1:-app.log}"
MAX_ERRORS="${2:-30}"

if ! [[ "$MAX_ERRORS" =~ ^[0-9]+$ ]]; then
  echo "ERROR: limit must be a whole number, got '$MAX_ERRORS'"
  exit 2
fi

if [ ! -f "$LOG_FILE" ]; then
  echo "FAIL: $LOG_FILE not found"
  exit 2
fi

error_count=$(awk '$3 == "ERROR" {n++} END {print n+0}' "$LOG_FILE")
echo "Errors found: $error_count (limit: $MAX_ERRORS)"

if [ "$error_count" -gt "$MAX_ERRORS" ]; then
  echo "FAIL"
  exit 1
else
  echo "PASS"
  exit 0
fi
