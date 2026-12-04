"""Late-for-work excuse, one line, straight to the office door.

The excuse is assembled from three spoken fragments so the line reads
like something said out loud while still holding a coffee: an apology
for the lateness, the morning's obstacle, and the punchline detail.
Nothing is imported beyond the standard library.
"""

import os
import sys


def _apology():
    return "Sorry I'm late"


def _morning_ordeal():
    return "I spent the morning convincing my toddler"


def _punchline():
    return "that pants are legally required at the office."


def build_excuse():
    pieces = [_apology(), _morning_ordeal(), _punchline()]
    return " — ".join([pieces[0], pieces[1] + " " + pieces[2]])


def _validate(line):
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if not 1 <= len(line) <= 120:
        problems.append("line must be 1-120 characters, got %d" % len(line))
    return problems


def main():
    line = build_excuse()
    faults = _validate(line)
    if faults:
        for fault in faults:
            print("self-check failed: %s" % fault, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
