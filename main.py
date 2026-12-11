"""The Moon's Review of Earth — make.fun entry."""

# The Moon has watched Earth for four billion years and is not
# impressed: a flag, footprints, and a species in love with itself.
# The review is one sentence plus a 2/5 star rating.

import os

TEXT = 'Four billion years pulling your tides, and all I get is a flag, footprints, and a species that stares back and calls it love. 2/5 stars.'

def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
