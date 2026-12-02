# FileWatch: File Integrity Monitor

**SkillMe Cybersecurity Internship — Weeks 1 to 4**

FileWatch watches a folder and tells you when files are added, modified or
deleted. It computes SHA-256 hashes for every file, saves them as a baseline,
and compares the folder against that baseline. Even a single-character change
produces a completely different hash — that is how hashing detects tampering.

## Features

- Week 1: SHA-256 hashing of files with `hashlib`
- Week 2: baseline and check commands, subfolders included, added / modified /
  deleted reported in separate sections, 6 pytest tests
- Week 3: continuous monitoring with `monitor.py`, timestamped scan summaries,
  alerts in the console and in `changes.log`, locked files skipped safely,
  `.git`, `__pycache__`, `*.tmp` and hidden files ignored
- Week 4: `report.py` parses the log into a change table with counts by type
  and generates an integrity report (Markdown or HTML); `dashboard.py` is a
  Flask page showing the latest changes, counts by type and a timeline

## How it works

1. `hash_file(path)` reads a file in binary mode, in chunks, and returns its
   SHA-256 hash using Python's `hashlib`.
2. `snapshot(folder)` walks the folder with `os.walk`, including subfolders,
   and returns a dictionary of relative path to hash.
3. `baseline` saves that dictionary to `baseline.json`.
4. `check` builds a new snapshot, compares it with the baseline using set
   operations on the dictionary keys, and prints Added, Modified and Deleted
   sections. If nothing changed it prints "No changes detected."
5. `monitor.py` rescans the folder every few seconds, compares each hash with
   the baseline, prints an alert with a timestamp for every change and appends
   it to `changes.log`.
6. `report.py` reads `changes.log`, prints a table of events with counts by
   type, and writes `integrity_report.md` (or `.html` with the `html` argument).

## Why hashing detects tampering

A cryptographic hash is a one-way fingerprint of a file's exact contents.
SHA-256 always produces a fixed 64-character fingerprint, and changing even
one character in the file produces a completely different fingerprint. So if
a stored hash and a fresh hash do not match, the file must have changed.

## Setup

```bash
python3 filewatch.py baseline   # save a baseline of test_folder
python3 filewatch.py check      # compare the folder against the baseline
python3 monitor.py 10 3         # monitor: rescan every 10 seconds, 3 cycles
python3 report.py               # print the change table, write integrity_report.md
python3 report.py html          # write integrity_report.html instead
python3 dashboard.py            # start the Flask dashboard on http://127.0.0.1:5000
python3 -m pytest               # run all 16 tests
```

## Where file integrity monitoring fits in real defence

File integrity monitoring is a detective control: it does not stop an attack,
it tells you quickly that something changed. Real tools like OSSEC and Wazuh
do the same thing on servers — they watch important files (system files,
configs, web files) and raise an alert when a hash changes, so an admin can
check whether the change was planned or an intrusion.

## Limitations

1. If an attacker also edits `baseline.json`, the monitor trusts the fake
   baseline and reports nothing. Reduce this by signing the baseline with an
   HMAC, keeping a copy of the baseline somewhere safe, and limiting who can
   write to it.
2. A hash only tells you that a file changed, not who changed it or whether
   the new content is safe. Reduce this by keeping backups and checking system
   logs alongside the alerts.
3. The monitor only checks every few seconds, so a change made and undone
   between two scans is missed. Reduce this by using a shorter interval for
   important folders.
4. It watches one folder on one machine and cannot see the whole system.
   Real deployments watch many machines from one place and store events
   centrally, so one compromised machine cannot hide its own alerts.

## Ethical rule

Only monitor systems and folders you own or have written permission to use.
Scanning or attacking systems you do not own or have written permission to
test is illegal, and this tool only monitors your own test folder.
