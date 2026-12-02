# FileWatch: File Integrity Monitor

**SkillMe Cybersecurity Internship — Week 1: Hashing Files in Python**

FileWatch computes SHA-256 hashes for every file in `test_folder` and saves
them as a baseline. On the next run it re-hashes the files and flags any file
whose hash changed. Even a single-character change produces a completely
different hash — that is how hashing detects tampering.

## How it works

1. `hash_file(path)` reads a file in binary mode, in chunks, and returns its
   SHA-256 hash using Python's `hashlib`.
2. The first run loops over every file in `test_folder` (using
   `os.listdir()`), prints each file name and hash, and saves the results
   in a dictionary called `baseline` (`baseline.json`).
3. Change one character in any file, then run the script again. It compares
   the new hash with the baseline and prints `⚠️ Changed: <file>` for any
   file that differs.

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
python3 filewatch.py   # first run: creates the baseline
# change one character in a file inside test_folder, then:
python3 filewatch.py   # second run: flags the changed file
```
