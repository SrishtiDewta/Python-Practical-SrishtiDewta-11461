import re
from collections import Counter
from datetime import datetime

# STEP 1: Generate sample server log file
log_entries = [
    "2026-12-19 09:00:01 INFO Server started successfully",
    "2026-12-19 09:01:12 INFO User login successful",
    "2026-12-19 09:02:30 WARNING High memory usage detected",
    "2026-12-19 09:03:15 ERROR Database connection failed",
    "2026-12-19 09:04:20 INFO Database connection restored",
    "2026-12-19 09:05:10 INFO User logout successful",
    "2026-12-19 09:06:45 WARNING Disk space is running low",
    "2026-12-19 09:07:30 INFO Backup process started",
    "2026-12-19 09:08:15 INFO Backup completed successfully",
    "2026-12-19 09:09:40 ERROR File not found",
    "2026-12-19 09:10:25 INFO New user registered",
    "2026-12-19 09:11:50 WARNING Multiple login attempts detected",
    "2026-12-19 09:12:35 INFO Request processed successfully",
    "2026-12-19 09:13:10 ERROR Server response timeout",
    "2026-12-19 09:14:45 INFO Server health check passed",
    "2026-12-19 09:15:20 INFO User login successful",
    "2026-12-19 09:16:30 WARNING CPU usage is high",
    "2026-12-19 09:17:15 ERROR Database query failed",
    "2026-12-19 09:18:40 INFO Database connection restored",
    "2026-12-19 09:19:25 INFO System update completed",
    "2026-12-19 09:20:10 WARNING Network connection unstable",
    "2026-12-19 09:21:35 INFO User logout successful",
    "2026-12-19 09:22:50 ERROR Invalid user request",
    "2026-12-19 09:23:15 INFO Server running normally",
    "2026-12-19 09:24:30 INFO Log analysis completed"
]

# Writing the log file using write mode
with open("server.log", "w") as file:
    for entry in log_entries:
        file.write(entry + "\n")

print("Server log file created successfully!")


# STEP 2: Read and analyze the log file
with open("server.log", "r") as file:
    content = file.read()

# Count total lines, words and characters
lines = content.splitlines()
total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# STEP 3: Count severity levels
severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for severity in severity_count:
        if re.search(r"\b" + severity + r"\b", line):
            severity_count[severity] += 1

# STEP 4: Extract the top 5 most frequent words
message_words = []

for line in lines:
    # Remove timestamp and severity to analyze only messages
    parts = line.split(" ", 3)

    if len(parts) == 4:
        message = parts[3]
        words = re.findall(r"\b[a-zA-Z]+\b", message.lower())
        message_words.extend(words)

word_frequency = Counter(message_words)
top_words = word_frequency.most_common(5)


# STEP 5: Generate formatted report using write mode
with open("report.txt", "w") as report:
    report.write("========== SERVER LOG ANALYSIS REPORT ==========\n")
    report.write(f"Report Generated: {datetime.now()}\n\n")

    report.write("GENERAL STATISTICS\n")
    report.write("-----------------------------------------------\n")
    report.write(f"Total Lines      : {total_lines}\n")
    report.write(f"Total Words      : {total_words}\n")
    report.write(f"Total Characters : {total_characters}\n\n")

    report.write("SEVERITY LEVEL COUNT\n")
    report.write("-----------------------------------------------\n")

    for severity, count in severity_count.items():
        report.write(f"{severity:<10}: {count}\n")

    report.write("\nTOP 5 MOST FREQUENT WORDS\n")
    report.write("-----------------------------------------------\n")

    for word, count in top_words:
        report.write(f"{word:<15}: {count}\n")

    report.write("\n===============================================\n")
    report.write("             END OF REPORT\n")
    report.write("===============================================\n")

print("Report generated successfully in report.txt!")


# STEP 6: Append execution timestamp using append mode
with open("audit.txt", "a") as audit:
    audit.write(
        f"Program executed at: {datetime.now()}\n"
    )

print("Execution timestamp added to audit.txt!")
print("Log analysis completed successfully.")