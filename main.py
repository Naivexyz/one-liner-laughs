"""One-Liner Laughs — entry writer.

Writes a single funny line (at most 200 chars) to /output/entry.txt:
a one-line joke with a clear setup and a surprise payoff.
"""

import os

ENTRY = (
    "I asked my AI assistant to act more human, so now it ignores "
    "my messages, blames the Wi-Fi, and says 'per my last email.'"
)


def main() -> None:
    # The gate requires UTF-8 text of 1-200 chars, not only whitespace,
    # on a single line. Fail loudly here rather than shipping invalid output.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
