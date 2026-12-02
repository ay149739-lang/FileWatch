import json
import os
import re
import sys
from collections import Counter
from datetime import datetime

LINE = re.compile(r"ALERT: (.+) was (added|modified|deleted) at (.+)")


def parse_log(log_file="changes.log"):
    events = []
    if not os.path.exists(log_file):
        return events
    with open(log_file) as f:
        for line in f:
            line = line.strip()
            match = LINE.match(line)
            if match:
                events.append({
                    "file": match.group(1),
                    "type": match.group(2),
                    "time": match.group(3),
                })
    return events


def counts(events):
    return Counter(e["type"] for e in events)


def print_table(events):
    print("file".ljust(20), "change".ljust(10), "time")
    print("-" * 55)
    for e in events:
        print(e["file"].ljust(20), e["type"].ljust(10), e["time"])
    print()
    total = counts(events)
    print("Counts by type:")
    for kind in ("added", "modified", "deleted"):
        print(" ", kind + ":", total.get(kind, 0))
    print("Total events:", len(events))


def write_markdown(events, path="integrity_report.md"):
    total = counts(events)
    lines = []
    lines.append("# FileWatch Integrity Report")
    lines.append("")
    lines.append("Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("- Added: " + str(total.get("added", 0)))
    lines.append("- Modified: " + str(total.get("modified", 0)))
    lines.append("- Deleted: " + str(total.get("deleted", 0)))
    lines.append("- Total events: " + str(len(events)))
    lines.append("")
    lines.append("## Change history")
    lines.append("")
    lines.append("| File | Change | Time |")
    lines.append("|------|--------|------|")
    for e in events:
        lines.append("| " + e["file"] + " | " + e["type"] + " | " + e["time"] + " |")
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote", path)


def write_html(events, path="integrity_report.html"):
    total = counts(events)
    rows = ""
    for e in events:
        rows += "<tr><td>" + e["file"] + "</td><td>" + e["type"] + "</td><td>" + e["time"] + "</td></tr>\n"
    html = "<html><head><title>FileWatch Integrity Report</title></head><body>"
    html += "<h1>FileWatch Integrity Report</h1>"
    html += "<p>Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "</p>"
    html += "<p>Added: " + str(total.get("added", 0)) + " | Modified: " + str(total.get("modified", 0)) + " | Deleted: " + str(total.get("deleted", 0)) + " | Total: " + str(len(events)) + "</p>"
    html += "<table border='1'><tr><th>File</th><th>Change</th><th>Time</th></tr>" + rows + "</table>"
    html += "</body></html>"
    with open(path, "w") as f:
        f.write(html)
    print("wrote", path)


if __name__ == "__main__":
    events = parse_log()
    print_table(events)
    if len(sys.argv) > 1 and sys.argv[1] == "html":
        write_html(events)
    else:
        write_markdown(events)
