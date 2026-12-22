# The review is filed in appraisal format: three scored categories first,
# the March evidence, and the statement lodged with HR (the spider).
import os

SCORES = [("Water", "2/5"), ("Light", "4/5"), ("Loyalty", "0/5")]
ABSENCE_DAYS = 19
ABSENCE_MONTH = "March"


def build_line():
    scores = ". ".join(f"{name}: {score}" for name, score in SCORES)
    return (
        f"{scores} — absent {ABSENCE_DAYS} days in {ABSENCE_MONTH}, then "
        'brought home a new plant and called it my "friend"; '
        "HR (the spider) has my statement."
    )


def main():
    line = build_line()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
