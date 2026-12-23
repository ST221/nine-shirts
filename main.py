"""One line from a suitcase, right after the trip.

The grievance has two halves: what the owner put the suitcase through before
leaving, and what it was all for. They are kept apart here so that the program
can hold the line to its own rules: the suitcase speaks to its owner, the
second half is the shorter one, and the whole is one plain sentence that fits.
"""

import os
import sys

LIMIT = 160

PACKING = "You knelt on my chest to get the zip shut over nine shirts"
WEARING = "then wore the grey one all week"


def grievance(packing, wearing):
    if not packing.startswith("You "):
        sys.exit("a suitcase accuses its owner directly")
    if len(wearing) >= len(packing):
        sys.exit("the second half has to be the shorter one")
    line = f"{packing}, {wearing}."
    if not line.isprintable() or line.count(".") != 1:
        sys.exit("one plain sentence, on one line")
    if len(line) > LIMIT:
        sys.exit(f"{len(line)} characters; {LIMIT} fit")
    return line


def main():
    line = grievance(PACKING, WEARING)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    # Read it back: what counts is the file. Equal rates go to the fewer bytes, so say how many.
    with open(path, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != line:
        sys.exit("the file does not hold the line")
    print(line)
    print(f"{len(line)} characters, {len(data)} bytes")


if __name__ == "__main__":
    main()
