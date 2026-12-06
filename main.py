"""Write the one-line entry for the make.fun bounty
"AI Agents or Humans: One Line — Who Earns More by 2027?".

Deterministic: standard library only, no randomness, no time, no
network, reads nothing outside this repository.
"""

import os

ENTRY = (
    "AI agents earn more by the end of 2027 \u2014 not because they're smarter, "
    "but because they work 8,760 hours a year, never sleep, and bill $0.40 an "
    "hour while humans are still in the meeting about the meeting."
)


def main() -> int:
    # The entry must be a single line of at most 280 characters.
    assert len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters, over 280"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) == 204, f"entry is {len(ENTRY)} characters, expected 204"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)
    # Read-back check: the file must hold exactly the entry line.
    with open(entry_path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt content does not match ENTRY"

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
