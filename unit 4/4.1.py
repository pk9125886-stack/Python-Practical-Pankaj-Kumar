# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
import datetime
import re


def generate_sample_log(filename: str = "server.log") -> None:
  logs = [
      "2026-12-01 09:00:01 INFO Server started successfully on port 8080",
      "2026-12-01 09:05:12 INFO User login succeeded user=pankaj",
      "2026-12-01 09:10:44 WARNING High memory usage detected 78%",
      "2026-12-01 09:15:20 INFO Request processed /api/v1/students",
      "2026-12-01 09:22:05 ERROR Database connection timeout retrying",
      "2026-12-01 09:22:10 INFO Database connection restored",
      "2026-12-01 09:30:00 INFO Cache refreshed successfully",
      "2026-12-01 09:35:15 WARNING Disk space running low on /var",
      "2026-12-01 09:40:28 ERROR Failed to send notification email",
      "2026-12-01 09:45:00 INFO Scheduled backup started",
      "2026-12-01 09:48:33 INFO Scheduled backup completed",
      "2026-12-01 09:50:19 INFO User logout user=pankaj",
      "2026-12-01 09:55:42 WARNING API response latency exceeded threshold",
      "2026-12-01 10:01:02 INFO Health check passed",
      "2026-12-01 10:05:11 ERROR Unhandled exception in payment service",
      "2026-12-01 10:10:00 INFO Worker thread restarted",
      "2026-12-01 10:15:29 INFO Request processed /api/v1/grades",
      "2026-12-01 10:20:45 WARNING Deprecated endpoint accessed",
      "2026-12-01 10:25:10 INFO Health check passed",
      "2026-12-01 10:30:00 INFO Server shutdown gracefully",
  ]
  with open(filename, "w", encoding="utf-8") as f:
    for line in logs:
      f.write(line + "\n")


def analyze_log(
    log_file: str = "server.log",
    report_file: str = "report.txt",
    audit_file: str = "audit.txt",
) -> None:
  with open(log_file, "r", encoding="utf-8") as f:
    content = f.read()
    lines = content.splitlines()

  words = re.findall(r"[a-zA-Z]+", content.lower())
  top_5 = Counter(words).most_common(5)

  levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
  for line in lines:
    for lvl in levels:
      if f" {lvl} " in line:
        levels[lvl] += 1

  report = [
      "=== Server Log Analysis Report ===",
      f"Total Lines      : {len(lines)}",
      f"Total Words      : {len(content.split())}",
      f"Total Characters : {len(content)}",
      f"Severity Counts  : {levels}",
      f"Top 5 Words      : {top_5}",
  ]
  report_text = "\n".join(report) + "\n"

  with open(report_file, "w", encoding="utf-8") as f:
    f.write(report_text)

  with open(audit_file, "a", encoding="utf-8") as f:
    f.write(
        f"[{datetime.datetime.now()}] Log analysis executed successfully.\n"
    )

  print(report_text)


if __name__ == "__main__":
  generate_sample_log()
  analyze_log()