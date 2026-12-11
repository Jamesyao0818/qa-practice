"""log_checker.py - count ERROR lines in a log and judge PASS or FAIL."""
import sys


def count_errors(path):
    """Return how many lines in the log file contain ERROR."""
    count = 0
    with open(path) as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 3 and parts[2] == "ERROR":
                count += 1
    return count

def check_log(path, max_errors):
    """Return "PASS" if errors are within the limit, otherwise "FAIL"."""
    if max_errors < 0:
        raise ValueError("max_errors must be 0 or more")
    errors = count_errors(path)
    return "PASS" if errors <= max_errors else "FAIL"


if __name__ == "__main__":
    log_file = sys.argv[1] if len(sys.argv) > 1 else "app.log"
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    result = check_log(log_file, limit)
    print(result)
    sys.exit(0 if result == "PASS" else 1)
