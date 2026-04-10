import os
from parser import read_schedule_from_file, parse_schedule
from conflict_detector import detect_conflicts, format_conflicts


def main():
    # Get the project root folder from the current file location
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Build the correct path to inputs/test_input.txt
    file_path = os.path.join(base_dir, "inputs", "test_input.txt")

    # Optional debug print
    print("Reading from:", file_path)

    schedule_text = read_schedule_from_file(file_path)
    operations = parse_schedule(schedule_text)
    conflicts = detect_conflicts(operations)

    print("\nOriginal Schedule:")
    print(schedule_text)

    print("\nParsed Operations:")
    for op in operations:
        print(op)

    print("\nConflicts:")
    for line in format_conflicts(conflicts):
        print(line)


if __name__ == "__main__":
    main()