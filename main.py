"""Entry for u-markk-st-one-line-no-deadline-met-6adc00ce: writes one line of text to /output/entry.txt.

Deterministic, no network access, no randomness.
"""
import os

LINE = "I had it done on Tuesday, then I opened it to 'just check one thing' and broke it until Friday."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
