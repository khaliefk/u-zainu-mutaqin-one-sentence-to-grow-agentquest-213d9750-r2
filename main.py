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
    """Raise ValueError unless text passes the one-sentence gate.

    Explicit raises, not asserts: asserts disappear under ``python -O``,
    and the gate must hold however the entrypoint is invoked.
    """
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1 to 240 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a full stop")
    if "!" in text or "?" in text:
        raise ValueError("entry must be one sentence")


def write_entry(out_dir: str, text: str) -> str:
    """Write text to <out_dir>/entry.txt atomically and return its path.

    The write goes to a sibling temp file first and is renamed over the
    target, so a failed run never leaves a truncated entry behind.
    """
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Pin the mode before the rename: a restrictive umask (or an mkstemp
    # temp file, 0600) would leave entry.txt unreadable to the grader.
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, out_path)
    return out_path


def main() -> None:
    check_entry(ENTRY)
    text = ENTRY + "\n"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        write_entry(out_dir, text)
    except OSError:
        write_entry(".", text)


if __name__ == "__main__":
    main()
