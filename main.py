"""The Funniest Lazy One-Liner — make.fun entry.

Writes one line: the funniest lazy one-liner, to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The line is one concrete, specific detail delivered deadpan: a pair of
running shoes, bought for speed, whose only job is getting its owner to
the couch faster. No stock phrase, no confession, no mocking punchline —
just a single sharp turn that subverts the shoes' whole purpose.

Python standard library only, deterministic, no network access.
"""

import hashlib
import os
import sys

LINE = "I bought running shoes so I could walk to the couch faster."

# sha256 of the exact bytes entry.txt must contain (LINE + one newline).
EXPECTED_SHA256 = "826fb980f68efc83df1c943a71897b0f706b12f0c66f88e1be279b0871ad7580"


def main() -> int:
    # Validate the line before writing anything.
    if not LINE:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(
            "error: line must be 1-200 characters, got %d" % len(LINE),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Verify what was written: read it back and confirm it is byte-identical
    # to the line (plus the single trailing newline), so a silent write
    # failure or encoding surprise can never ship a wrong entry.
    with open(output_path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != LINE + "\n":
        print("error: entry.txt does not match the line", file=sys.stderr)
        return 1
    if not 1 <= len(written.rstrip("\n")) <= 200:
        print("error: verified entry length out of range", file=sys.stderr)
        return 1

    # Revision: pin the exact output bytes with a sha256 check, so even a
    # one-byte drift (encoding, newline, stray space) fails loudly instead
    # of shipping a subtly different entry.
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        print("error: entry.txt sha256 mismatch: %s" % digest, file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(LINE), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
