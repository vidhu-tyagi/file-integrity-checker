import hashlib
import json
import os
from datetime import datetime

FOLDER_TO_SCAN = "test_files"
BASELINE_FILE = "baseline.json"
REPORT_FILE = "scan_report.txt"


def calculate_hash(file_path):
    """Generate SHA256 hash for a file."""
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


def scan_folder(folder_path):
    """Scan all files inside a folder and return their hashes."""
    file_hashes = {}

    for root, dirs, files in os.walk(folder_path):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            relative_path = os.path.relpath(file_path, folder_path)
            file_hashes[relative_path] = calculate_hash(file_path)

    return file_hashes


def save_baseline(file_hashes):
    """Save file hashes to baseline.json."""
    with open(BASELINE_FILE, "w") as file:
        json.dump(file_hashes, file, indent=4)


def load_baseline():
    """Load saved baseline hashes."""
    with open(BASELINE_FILE, "r") as file:
        return json.load(file)


def generate_report(modified_files, deleted_files, new_files):
    """Generate scan report."""
    with open(REPORT_FILE, "w") as report:
        report.write("File Integrity Scan Report\n")
        report.write("==========================\n")
        report.write(f"Scan Time: {datetime.now()}\n\n")

        report.write(f"Modified Files: {len(modified_files)}\n")
        for file in modified_files:
            report.write(f"- {file}\n")

        report.write(f"\nDeleted Files: {len(deleted_files)}\n")
        for file in deleted_files:
            report.write(f"- {file}\n")

        report.write(f"\nNew Files: {len(new_files)}\n")
        for file in new_files:
            report.write(f"- {file}\n")


def check_integrity():
    """Compare current file hashes with saved baseline."""
    if not os.path.exists(FOLDER_TO_SCAN):
        print(f"Folder not found: {FOLDER_TO_SCAN}")
        print("Please create a folder named test_files and add files inside it.")
        return

    current_hashes = scan_folder(FOLDER_TO_SCAN)

    if not os.path.exists(BASELINE_FILE):
        save_baseline(current_hashes)
        print("Baseline created successfully.")
        print(f"Folder scanned: {FOLDER_TO_SCAN}")
        print(f"Baseline saved in: {BASELINE_FILE}")
        print("Run the program again later to check for changes.")
        return

    baseline_hashes = load_baseline()

    modified_files = []
    deleted_files = []
    new_files = []

    for file_path, old_hash in baseline_hashes.items():
        if file_path not in current_hashes:
            deleted_files.append(file_path)
        elif current_hashes[file_path] != old_hash:
            modified_files.append(file_path)

    for file_path in current_hashes:
        if file_path not in baseline_hashes:
            new_files.append(file_path)

    generate_report(modified_files, deleted_files, new_files)

    print("\nFile Integrity Check Completed")
    print("==============================")
    print(f"Modified files: {len(modified_files)}")
    print(f"Deleted files: {len(deleted_files)}")
    print(f"New files: {len(new_files)}")
    print(f"\n Report saved in: {REPORT_FILE}")

    if not modified_files and not deleted_files and not new_files:
        print("\n No changes detected. Files are safe.")
    else:
        print("\n Changes detected! Check scan_report.txt")


check_integrity()