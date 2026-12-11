"""Restart Required to Update entry: writes one honest popup line."""

import os

LINE = "Restarting in 60 seconds. Your 40 unsaved tabs hold a breakup text, a job application, and a eulogy. None of them are saved."

# The house gate refuses entry.txt outside 1-199 characters; fail fast
# locally instead of shipping an entry the judge never sees.
assert 1 <= len(LINE) <= 199, "popup line must be 1-199 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
