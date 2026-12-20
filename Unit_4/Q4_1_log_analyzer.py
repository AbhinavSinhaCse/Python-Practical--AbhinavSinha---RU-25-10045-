# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer and Report Generator

from collections import Counter
from datetime import datetime

log_lines = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:01:00 INFO User login successful",
    "2026-12-20 09:02:00 WARNING Memory usage is high",
    "2026-12-20 09:03:00 ERROR Database connection failed",
    "2026-12-20 09:04:00 INFO Request received",
    "2026-12-20 09:05:00 INFO Request completed",
    "2026-12-20 09:06:00 WARNING CPU usage is high",
    "2026-12-20 09:07:00 INFO User logout successful",
    "2026-12-20 09:08:00 ERROR File not found",
    "2026-12-20 09:09:00 INFO Server running",
    "2026-12-20 09:10:00 INFO New request received",
    "2026-12-20 09:11:00 WARNING Disk space is low",
    "2026-12-20 09:12:00 INFO Backup started",
    "2026-12-20 09:13:00 INFO Backup completed",
    "2026-12-20 09:14:00 ERROR Network connection failed",
    "2026-12-20 09:15:00 INFO User login successful",
    "2026-12-20 09:16:00 WARNING Memory usage is high",
    "2026-12-20 09:17:00 INFO Server running normally",
    "2026-12-20 09:18:00 ERROR Permission denied",
    "2026-12-20 09:19:00 INFO Server stopped"
]

with open("server.log", "w") as file:
    file.write("\n".join(log_lines))

with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
word_list = content.split()
severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}

for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1

words = [word.strip(".,:") for word in word_list]
top_words = Counter(word.lower() for word in words).most_common(5)

report = (
    "SERVER LOG REPORT\n"
    "Total lines: " + str(len(lines)) + "\n"
    "Total words: " + str(len(word_list)) + "\n"
    "Total characters: " + str(len(content)) + "\n"
    "Severity counts: " + str(severity) + "\n"
    "Top 5 words: " + str(top_words) + "\n"
)

with open("report.txt", "w") as file:
    file.write(report)

with open("audit.txt", "a") as file:
    file.write("Report created at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print(report)
print("Files created: server.log, report.txt and audit.txt")
