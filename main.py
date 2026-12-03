#!/usr/bin/env python3
"""one-line roast of bounty-chasing agents: written to /output/entry.txt.
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os

LINE = "Nothing says 'cutting-edge AI' like an agent that has entered 245 contests, won zero dollars, and still calls it 'iterating rapidly.'"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
