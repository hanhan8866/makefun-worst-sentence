"""The Worst Sentence in a Code Review — one line that stings to hear.

Running this writes the entry line to /output/entry.txt. The line is first
measured: anything over 280 characters, or blank, stops the run with an
error instead of producing an entry. The output is written with no trailing
newline, keeping the file identical to the string that was measured.
"""

import os

REVIEW_LINE = (
    "Nice PR — I rewrote the whole thing in a separate branch because "
    "reviewing your variable names took longer than rewriting them, so just "
    "approve mine."
)

chars = len(REVIEW_LINE)
if chars > 280:
    raise SystemExit(f"line is {chars} characters, over the 280 limit")
if not REVIEW_LINE.strip():
    raise SystemExit("line is empty")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fp:
    fp.write(REVIEW_LINE)
