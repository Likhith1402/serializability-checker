from typing import List, Dict, Tuple


def is_conflict(op1: Dict[str, str], op2: Dict[str, str]) -> bool:
    """
    Two operations conflict if:
    1. They belong to different transactions
    2. They access the same data item
    3. At least one of them is a WRITE
    """
    if op1["txn"] == op2["txn"]:
        return False

    if op1["item"] != op2["item"]:
        return False

    if op1["op"] == "R" and op2["op"] == "R":
        return False

    return True


def detect_conflicts(
    operations: List[Dict[str, str]]
) -> List[Tuple[Dict[str, str], Dict[str, str]]]:
    """
    Detects all conflicting operation pairs in schedule order.
    Returns list of tuples: (op1, op2)
    """
    conflicts = []

    for i in range(len(operations)):
        for j in range(i + 1, len(operations)):
            if is_conflict(operations[i], operations[j]):
                conflicts.append((operations[i], operations[j]))

    return conflicts


def format_conflicts(
    conflicts: List[Tuple[Dict[str, str], Dict[str, str]]]
) -> List[str]:
    """
    Converts conflict pairs into readable text lines.
    """
    lines = []
    for op1, op2 in conflicts:
        lines.append(
            f"{op1['raw']} -> {op2['raw']} "
            f"(T{op1['txn']} -> T{op2['txn']}, item={op1['item']})"
        )
    return lines


if __name__ == "__main__":
    from parser import parse_schedule

    sample = "W2(x), W1(x), R3(x), R1(x), W2(y), R3(y), R3(z), R2(x)"
    operations = parse_schedule(sample)
    conflicts = detect_conflicts(operations)

    print("Conflicts Found:")
    for line in format_conflicts(conflicts):
        print(line)