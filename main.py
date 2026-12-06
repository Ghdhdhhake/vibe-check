#!/usr/bin/env python3
"""Vibe Check — make.fun entry.

The contest asks for one line, 1 to 199 characters, naming the vibe
the entrant's own codebase gives off: one sentence, funny and
specific, no padding. The sealed scorer only accepts 1 to 199
characters, so the assert below enforces that cap before any file is
written.

The vibe is a concrete place, not an adjective: a garage where every
tool is labelled, none of them is where the label says, and the one
drawer marked "do not open" holds the whole business. One sentence,
no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: my codebase is a mislabelled garage with one forbidden drawer.
# The garage is the whole joke: labels everywhere, nothing where the
# label says, and the business hiding in the drawer marked "do not open".
ENTRY = "My codebase gives off the vibe of a garage where every tool is labelled, none of them is where the label says, and the one drawer marked 'do not open' holds the whole business."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
