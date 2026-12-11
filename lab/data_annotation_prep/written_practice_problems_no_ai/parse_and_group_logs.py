def parse_and_group_logs(logs_str: str) -> str:
    if not logs_str:
        return ""

    wanted_severities = set(["WARN", "ERROR"])
    seen_services: set[str] = set()
    service_to_log_data_obj: dict[str, dict[tuple[str, str], str]] = {}

    all_log_lines_list: list[str] = logs_str.strip().split("\n")
    for this_line in all_log_lines_list:
        this_line_data_list = this_line.strip().split("|", 3)
        if len(this_line_data_list) != 4:
            continue

        log_severity = this_line_data_list[2].strip().upper()
        if log_severity not in wanted_severities:
            continue

        log_time = this_line_data_list[0].strip().upper()
        log_message = this_line_data_list[3].strip()
        
        this_log_severity_and_message_tuple: tuple[str, str] = (log_severity, log_message.capitalize())

        log_service = this_line_data_list[1].strip()
        seen_services.add(log_service)
        if log_service not in service_to_log_data_obj:
            service_to_log_data_obj[log_service] = {}

        if this_log_severity_and_message_tuple not in service_to_log_data_obj[log_service]:
            service_to_log_data_obj[log_service][this_log_severity_and_message_tuple] = log_time

        elif service_to_log_data_obj[log_service].get(this_log_severity_and_message_tuple, "") > log_time:
            service_to_log_data_obj[log_service][this_log_severity_and_message_tuple] = log_time          

    sanitized_logs = ""
    for service in seen_services:
        sanitized_logs += f"{service}\n"
        for severity_msg_tuple in service_to_log_data_obj[service]:
            sanitized_logs += f"  - [{severity_msg_tuple[0]}] {severity_msg_tuple[1]}\n"

        sanitized_logs += f"\n"

    return sanitized_logs

if __name__ == "__main__":

    examples_logs = """2026-12-08T01:00:00Z | auth-api | ERROR | Invalid token
    2026-12-08T01:01:00Z | billing  | INFO  | Invoice paid
    2026-12-08T01:02:00Z | auth-api | ERROR | Invalid token
    2026-12-08T01:03:00Z | auth-api | WARN  | Rate limit near
    2026-12-08T01:04:00Z | search   | ERROR | Timeout on query | extra=true"""
    parsed_logs = parse_and_group_logs(examples_logs)
    print(parsed_logs)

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

"""I failed! Gemini's response:


4 Bugs That Would Fail Automated Tests

1. set destroys service insertion order (seen_services):
	• In Python, set is unordered (hash-randomized per process), so for service in seen_services: will randomly output 
    search before auth-api, violating Requirement 3 ("Preserve the exact order in which each SERVICE first appears").
	• Fix: Drop seen_services completely and iterate directly over for service, 
    entries in service_to_log_data_obj.items():—standard Python 3.7+ dict keys already preserve exact first-seen insertion order!
2. Missing colon : after <service>:
	• Your code writes f"{service}\n" instead of f"{service}:\n", missing the required colon in auth-api:.
3. Trailing newlines at the end of the returned string:
	• Your loop adds sanitized_logs += "\n" after every service block (plus the \n on the last entry line), 
    leaving \n\n at the very end—violating Requirement 4 ("no trailing newline or trailing spaces at the very end").
	• Fix: Collect formatted service blocks into a list blocks = [] and return "\n\n".join(blocks).
4. .capitalize() alters message casing & deduplication:
	• Calling log_message.capitalize() lowercases every letter after the first character—so "Timeout on SQL query" 
    becomes "Timeout on sql query", and "API error" and "Api error" collide as duplicates even though the prompt never 
    asked to alter message casing. Use log_message as-is (trimmed).
	• (Minor note: parameter name in the prompt signature was raw_text, though logs_str works positionally—always match the exact 
    parameter name in case tests call parse_and_group_logs(raw_text=...).)
"""

# What fucked me up was the trick question about the times. since they don't appear in the log output, it does not matter