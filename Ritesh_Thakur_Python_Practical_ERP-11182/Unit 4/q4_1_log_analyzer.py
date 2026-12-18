"""Unit 4 - Analyze a server log and write a summary report."""
from collections import Counter
from datetime import datetime
from pathlib import Path
import re

LOG_FILE = Path(__file__).with_name("server.log")
REPORT_FILE = Path(__file__).with_name("report.txt")
AUDIT_FILE = Path(__file__).with_name("audit.txt")

SAMPLE_LOG = """2026-12-18 09:00:00 INFO Server started successfully
2026-12-18 09:02:14 WARNING Disk space is getting low
2026-12-18 09:04:20 ERROR Database connection failed
2026-12-18 09:05:10 INFO Retrying database connection
2026-12-18 09:06:30 INFO Database connection restored
2026-12-18 09:10:00 ERROR Request timeout
"""

def main():
    LOG_FILE.write_text(SAMPLE_LOG, encoding="utf-8")
    content = LOG_FILE.read_text(encoding="utf-8")
    lines = content.splitlines()
    words = re.findall(r"\b[\w'-]+\b", content)
    counts = {level: sum(level in line for line in lines) for level in ("INFO", "WARNING", "ERROR")}
    common = Counter(word.lower() for word in words if word.isalpha()).most_common(5)

    report = [
        "SERVER LOG ANALYSIS REPORT",
        "Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {len(content)}",
        *(f"{level} entries: {count}" for level, count in counts.items()),
        "Top five words: " + str(common),
    ]
    REPORT_FILE.write_text("\n".join(report) + "\n", encoding="utf-8")
    with AUDIT_FILE.open("a", encoding="utf-8") as audit:
        audit.write(f"{datetime.now().isoformat(timespec='seconds')} - Log report generated.\n")
    print("\n".join(report))
    print(f"\nFiles created: {LOG_FILE.name}, {REPORT_FILE.name}, {AUDIT_FILE.name}")

if __name__ == "__main__":
    main()
