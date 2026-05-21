# Progress Notes - File Integrity Checker

## Project Name

File Integrity Checker

---

## Project Goal

The goal of this project is to build a Python-based cybersecurity tool that checks whether files have been changed or tampered with.

The tool will use SHA256 hashing to create a trusted baseline of files and later compare current file hashes with the saved baseline.

---

## Day 1 - Setup and First Script

### What I Did

- Installed Python
- Installed VS Code
- Installed Git
- Created a project folder for the File Integrity Checker
- Opened the project folder in VS Code
- Created the first Python file: `integrity_checker.py`
- Created a test file: `test.txt`
- Ran a Python script from the VS Code terminal

### First Test Code

```python
print("File Integrity Checker Started")
```

### What I Learned

- Python can be run directly from the terminal.
- VS Code is used to write, save, and run project files.
- A `.py` file is a Python script.
- The VS Code terminal can run Python commands inside the project folder.

### Problems Faced

- I was new to VS Code and did not know how to run Python files from it.
- I forgot to save the Python file before running it.
- Because of that, VS Code ran the old version of the code.

### How I Fixed It

- I learned to press `Ctrl + S` before running the script.
- I opened a new terminal in VS Code.
- I ran the file using:

```bash
python integrity_checker.py
```

---

## Day 2 - SHA256 Hashing

### What I Did

- Imported Python's `hashlib` library
- Opened `test.txt` in binary mode
- Read the file content
- Generated a SHA256 hash for the file
- Printed the hash in the terminal

### Code Concept Learned

```python
import hashlib

with open("test.txt", "rb") as file:
    content = file.read()

hash_value = hashlib.sha256(content).hexdigest()

print(hash_value)
```

### What I Learned

- SHA256 is used to generate a unique digital fingerprint of a file.
- Even a small change in a file creates a completely different hash.
- Files should be read in binary mode using `"rb"` when generating hashes.
- Hashing is useful in cybersecurity for checking file integrity.

---

## Day 3 - Creating a Baseline File

### What I Did

- Imported the `json` library
- Generated a SHA256 hash for `test.txt`
- Stored the hash in a Python dictionary
- Saved the dictionary inside a JSON file named `baseline.json`

### Current Code Purpose

The current script creates a trusted baseline hash for `test.txt`.

### Important File Created

```text
baseline.json
```

This file stores the trusted hash of `test.txt`.

### What I Learned

- JSON can be used to store project data.
- A baseline file stores the original trusted hash of a file.
- Python can create new files automatically using `open()` with write mode `"w"`.
- `print()` only displays messages in the terminal. It does not open or display created files automatically.

### Problem Faced

I expected the `print()` statement to show the JSON file automatically.

### How I Fixed It

I understood that the file was created separately in the project folder.

I checked the folder in VS Code Explorer and also used:

```bash
dir
```

to confirm that `baseline.json` was created.

---

## Git Setup Progress

### What I Did

- Installed Git
- Checked Git installation using:

```bash
git --version
```

### Problem Faced

Git was not recognized immediately after installation.

### How I Fixed It

I restarted VS Code because the terminal needed to refresh the system PATH.

After restarting, Git worked properly.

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

## Current Status

The project can currently:

- Read `test.txt`
- Generate a SHA256 hash
- Save the hash inside `baseline.json`

---

## Next Goals

- Read the saved hash from `baseline.json`
- Compare the saved hash with the current hash of `test.txt`
- Detect if the file has been modified
- Detect deleted files
- Detect newly added files
- Scan multiple files
- Generate a report file

---
---

## Day 4 - Published Project on GitHub

### What I Did

- Created a GitHub repository named `file-integrity-checker`
- Connected my local VS Code project to GitHub using Git
- Made my first Git commit
- Pushed the project files to GitHub
- Published the project publicly as part of my cybersecurity learning journey

### Commands Used

```bash
git init
git add .
git commit -m "Initial commit for file integrity checker"
git branch -M main
git remote add origin https://github.com/vidhu-tyagi/file-integrity-checker.git
git push -u origin main

## Notes to Self

This project is not only about writing code. It is also about learning how real cybersecurity tools are built, documented, tested, and improved step by step.