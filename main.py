"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one plain-text line, the funniest 1-star review of Planet Earth,
to /output/entry.txt. Python 3.13, stdlib only, no network, deterministic.
"""

import os

# v2 (revised from v1): tightened. "Went extinct" is sharper and more
# specific than "died"; dropped the redundant roof-leaks clause so every
# word earns its place; the ending now lands on the hotel-review turn —
# checkout requires a rocket — which is the surprising, specific complaint
# that holds up on a second read.
LINE = (
    "One star. The landlord went extinct 66 million years ago, the "
    "heating's broken, and checkout requires a rocket."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
