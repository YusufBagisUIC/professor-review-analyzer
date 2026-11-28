"""Summarize professor review text from a CSV file using Python's standard library."""
import argparse
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

POSITIVE = set("clear helpful organized fair engaging patient excellent responsive useful approachable".split())
NEGATIVE = set("confusing unclear disorganized unfair boring rushed poor unresponsive vague frustrating".split())


def classify(review):
    score = 0
    for clause in re.split(r"[.,;:!?]|\bbut\b", review.lower()):
        tokens = re.findall(r"[a-z]+(?:'[a-z]+)?", clause)
        for index, word in enumerate(tokens):
            value = int(word in POSITIVE) - int(word in NEGATIVE)
            if any(t in {"not", "never", "wasn't", "weren't"} for t in tokens[max(0, index-2):index]):
                value = -value
            score += value
    return "Good" if score > 0 else "Bad" if score < 0 else "Medium"


def print_table(title, groups):
    width = max([len(title)] + [len(name) for name in groups])
    print(f"\n{title:<{width}}  Good  Medium  Bad  Total  Good %")
    for name, counts in sorted(groups.items()):
        total = sum(counts.values())
        print(f"{name:<{width}}  {counts['Good']:4}  {counts['Medium']:6}  "
              f"{counts['Bad']:3}  {total:5}  {100 * counts['Good'] / total:5.1f}%")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", nargs="?", type=Path,
                        default=Path(__file__).with_name("sample_reviews.csv"))
    parser.add_argument("--show-reviews", action="store_true")
    args = parser.parse_args()
    professors, genders, overall = defaultdict(Counter), defaultdict(Counter), Counter()
    try:
        with args.csv_path.open(encoding="utf-8-sig", newline="") as source:
            rows = csv.DictReader(source, strict=True)
            if not {"professor", "gender", "review"}.issubset(rows.fieldnames or []):
                parser.error("CSV needs professor, gender, and review columns")
            for row in rows:
                name = (row["professor"] or "").strip()
                review = (row["review"] or "").strip()
                if not name or not review or None in row:
                    parser.error(f"Check the professor, review, and column count at line {rows.line_num}")
                gender = (row["gender"] or "").strip() or "Unspecified"
                label = classify(review)
                for counts in (overall, professors[name], genders[gender]):
                    counts[label] += 1
                if args.show_reviews:
                    print(f"{label:6} | {name} | {review}")
    except (OSError, UnicodeError, csv.Error) as error:
        parser.error(str(error))
    if not overall:
        parser.error("CSV contains no reviews")
    print_table("Dataset", {"All reviews": overall})
    print_table("Professor", professors)
    print_table("Gender label", genders)


if __name__ == "__main__":
    main()
