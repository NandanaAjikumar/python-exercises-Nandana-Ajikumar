import json

# Step 2: Extract ERROR lines
def extract_errors(lines):
    error_lines = []
    for line in lines:
        if "ERROR" in line:
            error_lines.append(line.strip())
    return error_lines


try:
    # Step 1: Read file
    with open("exercise_03_server.log", "r", encoding="utf-8") as file:
        lines = file.readlines()

    # Step 2
    error_lines = extract_errors(lines)

    # Step 3: Build summary
    summary = {}

    for line in error_lines:
        # Extract date (first part of line)
        date = line.split()[0]

        if date in summary:
            summary[date] += 1
        else:
            summary[date] = 1

    # Step 4: Save to JSON
    with open("digest.json", "w") as f:
        json.dump(summary, f, indent=4)

    # Print summary
    print("\n Error Summary:\n")
    for date, count in summary.items():
        print(f"{date}: {count} errors")

# Handle encoding error
except UnicodeDecodeError:
    print(" Error reading file due to encoding issue!")
except FileNotFoundError:
    print("Log file not found!")