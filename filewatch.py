import hashlib
import json
import os
import sys


def hash_file(path):
    h = hashlib.sha256()
    f = open(path, "rb")
    data = f.read(4096)
    while data:
        h.update(data)
        data = f.read(4096)
    f.close()
    return h.hexdigest()


def snapshot(folder):
    result = {}
    for root, dirs, files in os.walk(folder):
        for name in files:
            full = os.path.join(root, name)
            rel = os.path.relpath(full, folder)
            result[rel] = hash_file(full)
    return result


def save_baseline(folder, baseline_file="baseline.json"):
    data = snapshot(folder)
    json.dump(data, open(baseline_file, "w"), indent=2)
    print("baseline saved:", len(data), "files")


def check(folder, baseline_file="baseline.json"):
    old = json.load(open(baseline_file))
    new = snapshot(folder)
    added = set(new) - set(old)
    deleted = set(old) - set(new)
    modified = set()
    for name in set(new) & set(old):
        if new[name] != old[name]:
            modified.add(name)
    if added:
        print("Added:")
        for name in sorted(added):
            print(" ", name)
    if modified:
        print("Modified:")
        for name in sorted(modified):
            print(" ", name)
    if deleted:
        print("Deleted:")
        for name in sorted(deleted):
            print(" ", name)
    if not added and not modified and not deleted:
        print("No changes detected.")


if __name__ == "__main__":
    folder = "test_folder"
    if len(sys.argv) < 2:
        print("usage: python3 filewatch.py baseline|check")
    elif sys.argv[1] == "baseline":
        save_baseline(folder)
    elif sys.argv[1] == "check":
        check(folder)
    else:
        print("unknown command:", sys.argv[1])
