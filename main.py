"""Write The Margin Note poster story to entry.txt.

The text is the whole poster returned by the sponsor site after the
shopkeeper made their blind choice between two unnamed posters.
"""

import os

ENTRY = """A poster for The Margin Note, a second-hand bookshop.

The words: SOMEONE LOVED THIS PAGE
Under them: Second-hand books, good parts underlined.
What one sees: A huge open book fills the window, one line underlined in red pencil, a bus ticket still marking the page.

The person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired laughing-coffin, and not me.

Tomorrow a first customer comes: a book for a man who never reads. I ask $7, and I promise: For a man who never reads: swapped free if page one fails.

Poster number 177, chosen once, code A7B162"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
