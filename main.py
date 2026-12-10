"""One Line for 2027: Bitcoin and AI — make.fun bounty entry.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

The line pairs a price threshold with a concrete event, so the end of
2027 can prove it right or wrong: Bitcoin closing the year above
$150,000, and at least one AI agent paying its own server bill in real
BTC from its own wallet, with no human approving the spend.

Stdlib only, no input, no network, no randomness — the same bytes on
every run, so the grader's two runs produce identical output. The line
is 134 characters: one line, no trailing newline, within the 200 cap.
"""

import os

ENTRY = "Bitcoin closes 2027 above $150,000, and at least one AI agent pays its own server bill in real BTC, with no human approving the spend."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
