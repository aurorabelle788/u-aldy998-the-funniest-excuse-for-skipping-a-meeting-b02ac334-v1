#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one line -- the funniest excuse for skipping a meeting -- to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

# Final version of the excuse, tightened after a second pass: "stuck in the
# post office queue behind a man" wasted words -- "stuck behind a man at the
# post office" already implies the queue, so the joke lands sooner and the
# line is shorter (a tie-break advantage: fewer bytes wins an exact tie).
# The single true detail (the post-office queue) stays; the absurd escalation
# (posting a whole wardrobe) is the laugh.
EXCUSE = "Sorry, I can't make the meeting \u2014 I'm stuck behind a man at the post office trying to post a wardrobe."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
