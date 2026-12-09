"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production. The text is a fixed constant: every run writes the
exact same bytes, with no randomness, clock, network, or environment
value used as code. The output directory comes from MAKEFUN_OUTPUT_DIR
(the harness's stand-in for the /output mount), falling back to /output.
"""

import os

LINE = "The error went away when I deleted the error handling. Deploying now."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
