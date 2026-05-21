# File Integrity Checker

## Project Overview

This is a beginner-friendly cybersecurity project built using Python.

The purpose of this tool is to check whether a file has been modified by generating a SHA256 hash and saving it as a trusted baseline.

File integrity checking is useful in cybersecurity because even a small change in a file creates a completely different hash.

---

## Technologies Used

- Python
- VS Code
- Git
- hashlib
- JSON

---

## Features Completed

- Created a Python project in VS Code
- Created and ran a Python script from the terminal
- Read a file in binary mode
- Generated a SHA256 hash of a file
- Saved the hash inside a `baseline.json` file
- Created a basic trusted baseline for file integrity checking

---

## Current Project Files

```text
file-integrity-checker/
│
├── integrity_checker.py
├── baseline.json
├── test.txt
├── README.md
└── progress_notes.md
```

---

## How It Works

1. The program opens `test.txt`
2. It reads the file content in binary mode
3. It generates a SHA256 hash using Python's `hashlib` library
4. It stores the hash in `baseline.json`
5. This saved hash acts as the original trusted version of the file

---

## How to Run

Open terminal inside the project folder and run:

```bash
python integrity_checker.py
```

After running the program, a file named `baseline.json` is created or updated.

---

## What I Learned

- How to use VS Code for Python projects
- How to run Python scripts from the terminal
- How SHA256 hashing works
- Why file integrity matters in cybersecurity
- How to store data using JSON
- How Git is used for tracking project changes

---

## Challenges Faced

- VS Code ran the old version of the code when the file was not saved.
- Git was not recognized at first because VS Code needed to be restarted after installing Git.
- I initially expected `print()` to show the JSON file automatically, but later understood that `print()` only shows terminal output while the file is created separately.

---

## Next Goals

- Compare current file hash with the saved baseline hash
- Detect modified files
- Detect deleted files
- Detect newly added files
- Scan multiple files in a folder
- Generate a final scan report

---

## Project Status

Currently under development.