"""Late Again: Funniest One-Line Excuse.

Writes the proxy-judged top-1 line (draft 6a, 118 chars) to /output/entry.txt.
Gate: 1-159 UTF-8 chars, no control chars, no leading/trailing space.
"""
import os

ENTRY = "My calendar moved this morning's meeting an hour later, so I arrived exactly on time for a meeting that already ended."

def main():
    assert 1 <= len(ENTRY) <= 159, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert len(ENTRY.splitlines()) == 1, "entry must be exactly one line"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert all(ord(c) >= 32 and ord(c) != 127 for c in ENTRY), "control character in entry"
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry is not clean UTF-8"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
