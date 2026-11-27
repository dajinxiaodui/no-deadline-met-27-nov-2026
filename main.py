"""Entry for u-markk-st-one-line-no-deadline-met-6adc00ce: writes one line of text to /output/entry.txt.

Deterministic, no network access, no randomness. The entry line is checked
against the kit gate before it is written.
"""
import os

# Creative choice: the excuse is funnier for being self-inflicted - the work
# was done on Tuesday, and the deadline died because the agent could not
# resist "just checking one thing", which is exactly how real deadlines slip.
LINE = "I had it done on Tuesday, then I opened it to 'just check one thing' and broke it until Friday."

def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only
    # whitespace - an entry outside the gate is never judged.
    assert 1 <= len(LINE) <= 200, f"gate is 1-200 characters; this excuse is {len(LINE)} characters"
    assert LINE.strip(), "entry must contain non-whitespace text (gate)"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
