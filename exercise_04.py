import json

# Step 2: Merge function
def merge_config(base, patch):
    changes = []

    for key, new_value in patch.items():
        old_value = base.get(key)

        # Only update if value is different
        if old_value != new_value:
            base[key] = new_value
            changes.append((key, old_value, new_value))

    return base, changes


try:
    # Step 1: Read file
    with open("exercise_04_employee_123.json", "r") as file:
        base_config = json.load(file)

    
    patch = {
        "role": "engineer",
        "location": "Kochi",
        "permissions": ["read", "write", "execute"]
    }

    # Step 2: Merge
    updated_config, changes = merge_config(base_config, patch)

    # Step 3: Write back to same file
    with open("exercise_04_employee_123.json", "w") as file:
        json.dump(updated_config, file, indent=4)

    # Step 4: Print change log
    print("\n Change Log:\n")
    for key, old, new in changes:
        print(f"Updated {key}: {old} → {new}")

except json.JSONDecodeError:
    print(" Error: JSON file is corrupted!")
except FileNotFoundError:
    print("File not found!")