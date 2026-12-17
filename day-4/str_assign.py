raw_logs = """
  [INFO] 2026-12-17 10:01:12 | Asha.K@Example.com | /api/login | 200  
[ERROR] 2026-12-17 10:02:45 | ravi_dev@EXAMPLE.com | /api/orders | 500
  [WARN] 2026-12-17 10:04:10 | meena99@example.com | /api/profile | 404
[INFO] 2026-12-17 10:05:33 | asha.k@example.com | /api/orders | 201  
[ERROR] 2026-12-17 10:07:01 | kiran.m@example.com | /api/payment | 502
   
[INFO] 2026-12-17 10:09:18 | RAVI_DEV@example.com | /api/logout | 200
[ERROR] 2026-12-17 10:11:50 | asha.k@example.com | /api/payment | 500
"""

# --- YOUR TASKS ---

# TODO 1 (String Splitting & Cleaning):
# Split `raw_logs` into individual lines using `.splitlines()`.
# Remove leading/trailing whitespace from each line, and ignore completely blank lines.
# Store the non-empty cleaned lines in `clean_lines`.

clean_lines = []
raw_lines= raw_logs.splitlines()
for line in raw_lines:
    cleaned_line=line.strip()
    if cleaned_line:
        clean_lines.append(cleaned_line)




# TODO 2 (String Parsing into Tuples):
# Loop through `clean_lines` and parse each line into a tuple:
#   (level, username, endpoint, status_code)
# Rules:
# - `level`: remove the square brackets "[" and "]" (e.g., "[INFO]" -> "INFO")
# - `username`: extract ONLY the part before "@" from the email, in lowercase (e.g., "asha.k")
# - `endpoint`: clean path string (e.g., "/api/login")
# - `status_code`: convert from string to an integer (e.g., 200)
# Append each tuple to `parsed_logs`.
parsed_logs = []
affected_users = set()
level_counts = {}

for line in clean_lines:
    line_list=line.split()
    line_list.remove('|')
    line_list.remove('|')
    line_list.remove('|')
  
    level=line_list[0].removeprefix('[').removesuffix(']')
    username=line_list[3].lower().removesuffix('@example.com')
    endpoint=line_list[4].strip()
    status_code=int(line_list[5])
   
    if level == "ERROR" and status_code>=500:
        affected_users.add(username)
    level_counts[level]=level_counts.get(level,0)+1


     


# TODO 3 (Set & Filtering):
# Extract a set of unique usernames who experienced a server error (status_code >= 500).




# TODO 4 (Dictionary Counting):
# Count how many times each log level ("INFO", "WARN", "ERROR") occurred.
# Example: {"INFO": 3, "ERROR": 3, "WARN": 1}


# TODO 5 (F-String Report Formatting):
# Loop through `parsed_logs` and print a formatted alert ONLY for ERROR logs:
# Format: "ALERT: User '<username>' hit <status_code> on <endpoint>"
print("--- ERROR ALERTS ---")
for line in clean_lines:
    line_list=line.split()
    line_list.remove('|')
    line_list.remove('|')
    line_list.remove('|')
    level=line_list[0].removeprefix('[').removesuffix(']')
    username=line_list[3].lower().removesuffix('@example.com')
    endpoint=line_list[4].strip()
    
    status_code=int(line_list[5])
    if level=="ERROR":
        print(f"ALERT: User {username} hit {status_code} on <{endpoint}>")


# --- VERIFICATION OUTPUT ---
print("\n1. Total Clean Lines:", len(clean_lines))
print("2. First Parsed Tuple:", parsed_logs[0] if parsed_logs else None)
print("3. Users Affected by 5xx Errors:", affected_users)
print("4. Log Level Summary:", level_counts)
