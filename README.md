# FileWatch: File Integrity Monitor

**SkillMe Cybersecurity Internship — Week 1 & 2**

FileWatch computes SHA-256 hashes for every file in `test_folder` and saves
them as a baseline. On the next run it re-hashes the files and flags any file
whose hash changed. Even a single-character change produces a completely
different hash — that is how hashing detects tampering.

Week 2 adds change detection: it walks the folder including subfolders and
reports added, modified and deleted files in separate sections.

## How it works

1. `hash_file(path)` reads a file in binary mode, in chunks, and returns its
   SHA-256 hash using Python's `hashlib`.
2. `snapshot(folder)` walks the folder with `os.walk`, including subfolders,
   and returns a dictionary of relative path to hash.
3. `baseline` saves that dictionary to `baseline.json`.
4. `check` builds a new snapshot, compares it with the baseline using set
   operations on the dictionary keys, and prints Added, Modified and Deleted
   sections. If nothing changed it prints "No changes detected."

## Why hashing detects tampering

A cryptographic hash is a one-way fingerprint of a file's exact contents.
SHA-256 always produces a fixed 64-character fingerprint, and changing even
one character in the file produces a completely different fingerprint. So if
a stored hash and a fresh hash do not match, the file must have changed.

## Ethical rule

Only monitor systems and folders you own or have written permission to use.
Scanning or attacking systems you do not own or have written permission to
test is illegal, and this tool only monitors your own test folder.

## Run it

```bash
python3 filewatch.py baseline   # save a baseline of test_folder
python3 filewatch.py check      # compare the folder against the baseline
python3 -m pytest test_filewatch.py   # run the 6 tests
```
