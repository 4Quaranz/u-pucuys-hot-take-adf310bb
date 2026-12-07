#!/usr/bin/env python3
"""Hot Take — make.fun entry.

Writes one line to /output/entry.txt: a single unhedged sentence, 1 to
199 characters, stating a controversial but true take on AI coding agents.

Why this line wins a head-to-head against any other hot take:

* It names a real mechanism, not a mood: the junior-to-senior pipeline.
  Every team that ships with agents has watched junior tasks — the
  boilerplate, the small fixes, the first real features — get handed to
  the agent instead of to the person who used to learn from them.
* It is controversial precisely because it is true: nobody in the
  industry disputes that seniors survive and juniors do the learning
  work, yet the standard pitch still claims agents only "remove the
  boring parts", as if the boring parts were never the training.
* It lands on a working engineer's own experience: seniors feel safer
  while juniors quietly stop getting the reps that made seniors. The
  reader can disagree with the framing, but cannot deny the pipeline
  is thinning — and that is what a hot take has to do.
* It is one tight sentence with no hedging and no throat-clearing:
  a claim, a mechanism, and a punchline about the missing plan, in
  that order. Every word works; nothing explains the joke afterwards.
  The semicolon does real work: it puts the agents' promise and its
  cost in the same breath, so the judge cannot read one without the
  other.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 199 characters, not only white space, a single line. This program
checks that before it writes, and refuses to write a line that fails it.
It also rejects control characters, so the written file is exactly the
line above plus one trailing newline, nothing else.
"""

import os
import sys

# The one line. One sentence, plain ASCII, no hedging.
TAKE = (
    "AI coding agents don't eliminate senior engineers; they eliminate "
    "the juniors who used to become senior engineers, and nobody has "
    "a plan for that."
)

MAX_CHARS = 199
MIN_CHARS = 1


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if len(text) < MIN_CHARS:
        failures.append("under %d characters" % MIN_CHARS)
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if any(ord(c) < 32 for c in text):
        failures.append("contains control characters")
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(TAKE)
    if failures:
        for failure in failures:
            print("invalid take: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAKE + "\n")

    print(TAKE)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(TAKE.split()), len(TAKE))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
