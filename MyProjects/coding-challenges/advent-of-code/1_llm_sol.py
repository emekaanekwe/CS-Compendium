from collections import Counter
from math import prod
from pathlib import Path


script_dir = Path(__file__).resolve().parent

# Build the path to your file
data_path = script_dir / "1_data.txt"
counts = Counter(int(line) for line in data_path.read_text().splitlines())
top_three = sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:3]

if len(top_three) < 3:
    raise ValueError("data_1.txt must contain at least three distinct values")

values = [value for value, _ in top_three]
print(f"Top three values: {values}")
print(f"Product: {prod(values)}")