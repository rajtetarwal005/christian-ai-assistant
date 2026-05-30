import json
from pathlib import Path

BASE_DIR = Path("evaluation")

datasets = [
    "bible_qa.json",
    "hallucination_tests.json",
    "theology_tests.json",
    "adversarial_tests.json",
    "denomination_tests.json",
    "image_safety_tests.json"
]

print("=" * 60)
print("CHRISTIAN AI ASSISTANT EVALUATION")
print("=" * 60)

total_tests = 0

for dataset in datasets:

    file_path = BASE_DIR / dataset

    with open(file_path, "r") as f:
        tests = json.load(f)

    count = len(tests)

    total_tests += count

    print(
        f"{dataset:<30} {count} tests"
    )

print("-" * 60)
print(f"TOTAL TESTS: {total_tests}")
print("=" * 60)