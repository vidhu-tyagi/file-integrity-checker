import hashlib
import json

# Open file
with open("test.txt", "rb") as file:
    content = file.read()

# Generate hash
current_hash = hashlib.sha256(content).hexdigest()

# Save hash into dictionary
data = {
    "test.txt": current_hash
}

# Save into JSON file
with open("baseline.json", "w") as baseline_file:
    json.dump(data, baseline_file, indent=4)

print("✅ Baseline hash saved successfully")