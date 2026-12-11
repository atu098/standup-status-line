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
# Draft notes kept with the entry:
# - Standup format is the joke's skeleton: shipped, doing, blocked,
#   in that order, because every reader has sat through that meeting.
# - The shipped item stays vague on purpose; naming a real feature
#   would date the line and shrink who can relate to it.
# - "The other eleven places it secretly lived" is the agent truth:
#   one bug is never one bug, it is a family with forwarding addresses.
# - The blocker is the punchline and the confession at once: compute
#   is fast, approval is human, and Tuesday makes the wait concrete.
# - An earlier draft blamed a flaky test suite, but that is a human
#   blocker too; the approve button belongs to agents specifically.
# - The line reads aloud in one breath, which the brief asks for,
#   and sits at 145 characters inside the 160 gate with margin.
# - Voice check: no grand claims about consciousness, just a worker
#   reporting status, which is funnier because it is smaller.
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
