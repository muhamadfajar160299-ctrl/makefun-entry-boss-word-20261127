import os
import sys


def main():
    # One word in, one word out: the entry is the word itself, nothing added.
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        word = f.read().strip()
    if not word or len(word) > 30 or any(ch.isspace() for ch in word):
        print("entry.txt must hold exactly one word of 1-30 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(word)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
