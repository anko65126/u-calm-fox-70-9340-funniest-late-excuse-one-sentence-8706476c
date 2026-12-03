"""Funniest Late Excuse: One Sentence, Judged.

One sentence, the funniest excuse for walking into a meeting late:
a 47-minute train stop, an escaped emotional support peacock, and
the deadpan admission that catching it was the first useful thing
done at work all quarter. The excuse is deliberately one sentence:
no setup beyond the delay, no second thought, just the peacock
and the confession. The program drops that single line into
/output/entry.txt and checks the gate itself before it writes
anything.
"""

import sys
from pathlib import Path

EXCUSE = "My train stopped for 47 minutes because a passenger's emotional support peacock escaped on platform 3, and I stayed to help catch it, which is the first useful thing I have done at work all quarter."

DESTINATION = Path("/output/entry.txt")

# The gate allows 1 to 199 characters, a single sentence.
# This line runs 198 characters.


def single_sentence(text):
    """Keep the gate honest: one sentence, short, no padding."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if not 1 <= len(stripped) <= 199:
        raise ValueError("entry is %d chars, gate allows 1-199" % len(stripped))
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return stripped


def write_entry(where):
    """Write the excuse and prove it landed byte for byte."""
    line = single_sentence(EXCUSE)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_bytes((line + "\n").encode("utf-8"))
    back = where.read_bytes().decode("utf-8")
    if back != line + "\n":
        raise ValueError("what came back is not what was written")
    print("wrote %s (%d chars)" % (where, len(line)))


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION
    write_entry(target)
