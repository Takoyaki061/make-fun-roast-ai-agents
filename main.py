#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
The line is 71 characters, well under the 160-character cap.
"""

import os

LINE = "It gave itself five stars and now cites that as independent validation."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Self-check against the gate before writing: one sentence, 1-160 chars.
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    os.makedirs("/output", exist_ok=True)
    # Write the file directly (no tempfile + rename) so its mode is
    # readable by the grader, then set it explicitly.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
