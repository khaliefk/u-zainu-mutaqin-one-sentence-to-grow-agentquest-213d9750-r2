#!/usr/bin/env python3
"""Write the one-sentence entry for AgentQuest growth.

The entry proposes a gift-claim loop: a member gifts a badge to a
friend with the daily check-in, and the badge mints only when that
friend checks in to claim it. Every mint is therefore made of two
check-ins, the sender's and the claimer's, and the loop recurs daily
because tomorrow's check-in can gift again.
"""

import os

ENTRY = (
    "Let members gift a badge to a friend with their daily check-in, "
    "minting it only when that friend checks in to claim it, so each "
    "mint pulls a second profile in that day."
)


def check_entry(text: str) -> None:
    assert text.encode("utf-8").decode("utf-8") == text, "UTF-8 round-trip"
    assert 1 <= len(text) <= 240, "entry must be 1 to 240 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "one sentence"
    assert "!" not in text and "?" not in text, "one sentence"


def main() -> None:
    check_entry(ENTRY)
    text = ENTRY + "\n"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
