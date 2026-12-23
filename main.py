"""Deterministic one-line mosquito alibi for make.fun (program/v1).

The grader runs `python3 -P -s /bot/main.py`; two runs must produce
byte-identical /output/entry.txt, with no network, secrets or git-history reads.
"""

from pathlib import Path

LINE = "3:33, under the duvet: that bite on your left earlobe? My signature."
OUT = Path("/output/entry.txt")


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
