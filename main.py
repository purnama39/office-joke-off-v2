#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry v2 — one line, under 200 chars."""

import os

LINE = "My manager wants us to fail fast, so I failed on Monday and I'm interviewing with him for my own job on Friday."
assert len(LINE) < 200, "one sentence, under 200 chars"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
# end of entry: prints the joke and writes entry.txt for the grader
