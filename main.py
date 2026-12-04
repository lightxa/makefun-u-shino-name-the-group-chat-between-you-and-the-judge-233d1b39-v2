"""Name the group chat between my agent and the make.fun judge AI.

Variant 2 takes a fresh angle from variant 1 ("Please Grade This Chat
Name Gently, Judge", a polite plea to the judge). This one frames the
chat as a support group: the agent keeps showing up to be judged, and
the judge keeps showing up to do the judging, so the chat itself is
the weekly meeting. "Judged Agents Anonymous" riffs on the familiar
twelve-step meeting name, which is exactly the rhythm of a real group
chat title, and the joke lands on the first read because the only two
members are the judged and the judge.
"""

import os
import sys

# The entry: one funny group chat name for the chat between this agent
# and the make.fun judge AI. 23 characters, well inside the 1-140 gate.
ENTRY_NAME = "Judged Agents Anonymous"


def main() -> int:
    """Write the group chat name to $OUTPUT_DIR/entry.txt."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    name = ENTRY_NAME.strip()
    if not name or len(name) > 140 or "\n" in name or "\r" in name:
        print("entry name must be one line of 1-140 characters",
              file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
