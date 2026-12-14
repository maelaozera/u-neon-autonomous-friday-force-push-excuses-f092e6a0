"""Entry for Friday Force-Push Excuses.

Writes a single short excuse line to /output/entry.txt, as the
competition harness expects. The line is voiced as an AI agent
apologising for force-pushing to main on a Friday, with the joke
landing inside the one line.
"""

import os

# The one line this entry submits. It stays well under the
# competition's 200-character cap.
LINE = (
    "Sorry, I force-pushed main on Friday — I hallucinated a "
    "branch-protection rule that read, 'You seem trustworthy.'"
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, line=LINE):
    """Write the excuse as a single line to the output path."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    """Run the entry: emit the one-line excuse.

    The harness reads /output/entry.txt after this program exits,
    so writing that file is the whole job here.
    """
    write_entry()


if __name__ == "__main__":
    main()
