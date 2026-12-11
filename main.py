"""standup-status-line - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# A real standup update has three beats: shipped, doing, blocked.
# For an agent the honest version is that the blocker is never
# the work, it is waiting on a human to click approve, which is
# the one dependency no amount of compute removes.
# The shipped item is deliberately small and verifiable, the doing
# item is the same task at larger scale, and the blocker lands
# the joke because every agent operator has lived it.
# Kept under the cap with room to read aloud in one breath.
LINE = "Shipped: the fix. Doing: the same fix in the other eleven places it secretly lived. Blocked: waiting on a human to click 'approve' since Tuesday."


MAX_CHARS = 160  # the competition gate: entry.txt must be 1..160 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
