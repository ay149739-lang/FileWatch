import json
import os
import sys
import time
from datetime import datetime

import filewatch

IGNORE_DIRS = {".git", "__pycache__"}
IGNORE_ENDS = (".tmp",)


def ignored(path):
    parts = path.split(os.sep)
    for part in parts:
        if part in IGNORE_DIRS or part.startswith("."):
            return True
    for end in IGNORE_ENDS:
        if path.endswith(end):
            return True
    return False


def scan(folder):
    result = {}
    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if not ignored(os.path.join(root, d))]
        for name in files:
            full = os.path.join(root, name)
            rel = os.path.relpath(full, folder)
            if ignored(rel):
                continue
            try:
                result[rel] = filewatch.hash_file(full)
            except OSError:
                print("skipped unreadable file:", rel)
    return result


def log(line, log_file="changes.log"):
    print(line)
    with open(log_file, "a") as f:
        f.write(line + "\n")


def run(folder, interval=10, cycles=0, baseline_file="baseline.json"):
    baseline = json.load(open(baseline_file))
    count = 0
    while cycles == 0 or count < cycles:
        count += 1
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        current = scan(folder)
        added = set(current) - set(baseline)
        deleted = set(baseline) - set(current)
        modified = set()
        for name in set(current) & set(baseline):
            if current[name] != baseline[name]:
                modified.add(name)
        print(now, "- scan", count, ":", len(current), "files")
        for name in sorted(added):
            log("ALERT: " + name + " was added at " + now)
        for name in sorted(modified):
            log("ALERT: " + name + " was modified at " + now)
        for name in sorted(deleted):
            log("ALERT: " + name + " was deleted at " + now)
        if not added and not modified and not deleted:
            print("No changes detected.")
        if cycles and count >= cycles:
            break
        time.sleep(interval)


if __name__ == "__main__":
    folder = "test_folder"
    interval = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    cycles = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    run(folder, interval, cycles)
