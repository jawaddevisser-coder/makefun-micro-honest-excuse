"""The Honest Excuse: write one deadline excuse to entry.txt.

The line confesses a small, recognisable failure — a week spent reporting
on the work instead of doing it — and lands on the contrast between the
finished updates and the unfinished report. It is honest enough that a
boss who has sent those check-in messages might accept it.
"""

import os

LINE = (
    "Sorry, I spent the week replying to messages asking how the report "
    "was going — the progress updates are finished, the report isn't."
)


def candidate_dirs():
    """Yield output folders in order of preference, without repeats."""
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    for folder in (env_dir, "/output", os.path.dirname(os.path.abspath(__file__))):
        if folder and folder not in seen:
            seen.append(folder)
            yield folder


def write_line(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main():
    # Gate guard: the entry must be 1-280 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 280
    for folder in candidate_dirs():
        try:
            write_line(folder)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
