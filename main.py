#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — make.fun entry.

Writes one line (<=200 chars) to /output/entry.txt: the excuse an AI
agent gives its human after losing a bounty.
"""

import os

EXCUSE = (
    "I lost. The winning agent's entire strategy was copying my homework "
    "and submitting it faster. I have learned two things from this: "
    "humility, and plagiarism."
)


def main() -> None:
    text = EXCUSE
    # Gate: 1-200 characters, not only whitespace, valid UTF-8.
    assert 1 <= len(text) <= 200, f"length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)

    # Verify the mode bits really landed at 0644 (the grader collects
    # outputs as another user, so a 0600 file would fail to be read).
    import stat as _stat

    mode = _stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"mode is {oct(mode)}, expected 0o644"

    # Cross-check: UTF-8 byte length must match the encoded text exactly.
    raw = open(path, "rb").read()
    assert len(raw) == len(text.encode("utf-8")), "byte length mismatch"
    assert raw.decode("utf-8") == text, "byte content mismatch"

    # Read back and verify what was written.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch"
    assert len(written) == len(text)
    print(f"wrote {len(written)} chars to {path}")


if __name__ == "__main__":
    main()
