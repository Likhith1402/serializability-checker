import re
from typing import List, Dict


def read_schedule_from_file(file_path: str) -> str:
    """
    Reads the schedule from a text file.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read().strip()


def parse_schedule(schedule_text: str) -> List[Dict[str, str]]:
    """
    Parses a schedule string like:
    W2(x), W1(x), R3(x), R1(x), W2(y)

    Returns a list of dictionaries, one per operation.
    """
    if not schedule_text or not schedule_text.strip():
        raise ValueError("Schedule is empty.")

    cleaned_text = schedule_text.replace(" ", "")
    pattern = r'([RW])(\d+)\(([a-zA-Z0-9_]+)\)'
    matches = re.findall(pattern, cleaned_text)

    if not matches:
        raise ValueError(
            "Invalid schedule format. Example valid format: W2(x), R1(y), W3(z)"
        )

    operations = []
    for index, match in enumerate(matches):
        op_type, txn_id, data_item = match
        operations.append({
            "op": op_type,
            "txn": txn_id,
            "item": data_item,
            "raw": f"{op_type}{txn_id}({data_item})",
            "index": index
        })

    return operations


if __name__ == "__main__":
    sample = "W2(x), W1(x), R3(x), R1(x), W2(y), R3(y), R3(z), R2(x)"
    parsed = parse_schedule(sample)

    print("Parsed Operations:")
    for op in parsed:
        print(op)