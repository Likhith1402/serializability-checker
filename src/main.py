from parser import read_schedule_from_file, parse_schedule
from conflict_detector import detect_conflicts
from graph_builder import build_graph
from cycle_detector import has_cycle


def main():
    file_path = "inputs/test_input.txt"

    # Step 1: Read input
    schedule = read_schedule_from_file(file_path)

    # Step 2: Parse
    operations = parse_schedule(schedule)

    # Step 3: Detect conflicts
    conflicts = detect_conflicts(operations)

    # Step 4: Build graph
    graph = build_graph(conflicts)

    # Step 5: Detect cycle
    cycle_exists = has_cycle(graph)

    print("\n===== RESULT =====")
    if cycle_exists:
        print("NOT SERIALIZABLE ❌")
    else:
        print("SERIALIZABLE ✅")


if __name__ == "__main__":
    main()