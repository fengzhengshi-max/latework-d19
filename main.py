#!/usr/bin/env python3
"""Write the one-line entry for the funniest late-to-work excuse contest.

The line doubles as a miniature app-store pitch: it opens with what the
fictional app does, embeds the excuse itself, and closes with an invite.
"""

import os

ENTRY = (
    "LateAgain turns one tap into a boss-proof excuse: sorry I'm late, "
    "my alarm clock filed for divorce and took the snooze button. "
    "Download LateAgain!"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit is 160"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY.strip()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
