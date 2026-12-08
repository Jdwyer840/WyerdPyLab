
def parse_and_group_logs(logs_str: str) -> str:
    # Will need to split the str formats. attempt to safely anyway
    print("")
    if not logs_str:
        return ""

    # probably want to split on \n to get a list of lines 
    log_lines_list: list[str] = logs_str.split("\n")
    for line in log_lines_list:
        print(line)

    

    # If invalid, we will return an empty str.
    return ""

if __name__ == "__main__":

    pass

"""
Write a Python function parse_and_group_logs(raw_text) that takes a multi-line string of raw event logs and returns a formatted summary string.

Input Format

Each non-empty line in raw_text is formatted as:
TIMESTAMP | SERVICE | LEVEL | MESSAGE

Example input:

2026-12-08T01:00:00Z | auth-api | ERROR | Invalid token
2026-12-08T01:01:00Z | billing  | INFO  | Invoice paid
2026-12-08T01:02:00Z | auth-api | ERROR | Invalid token
2026-12-08T01:03:00Z | auth-api | WARN  | Rate limit near
2026-12-08T01:04:00Z | search   | ERROR | Timeout on query | extra=true


Strict Requirements

1. Filter by level: Include only ERROR and WARN entries (case-insensitive, e.g., error counts, INFO is ignored).
2. Preserve pipe characters inside messages: A message itself may contain | (like Timeout on query | extra=true), so only split on the first 3 pipes.
3. Deduplicate while preserving first-seen order:
	• Group unique messages under each SERVICE (trimmed of leading/trailing whitespace).
	• Preserve the exact order in which each SERVICE first appears in the logs, and preserve the exact order in which each unique (LEVEL, MESSAGE) pair first appears for that service.
	• Format each entry as [LEVEL_UPPER] MESSAGE (both trimmed of leading/trailing whitespace).
4. Output format:
	• For each service that has at least one matching ERROR or WARN entry, output
<service>:
  - [<LEVEL>] <message>

	• (Note: exactly 2 spaces before -, 1 space after -.)
	• Separate service blocks with a single blank line (no trailing newline or trailing spaces at the very end of the returned string).
	• If no valid ERROR/WARN entries exist (or raw_text is empty/whitespace), return an empty string "".

5. Expected output from the example above:

auth-api:
  - [ERROR] Invalid token
  - [WARN] Rate limit near

search:
  - [ERROR] Timeout on query | extra=true   
"""