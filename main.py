"""The Microwave's Best Excuse — make.fun entry.

Writes one line (at most 280 characters): the excuse the microwave
offers when the food comes out cold but the plate has been turning
the whole time. Pure standard library only.
"""

import os

LINE = (
    "I spun the plate, I beeped on time, I did my part — "
    "the heat is the one who called in sick, not me."
)


def main() -> None:
    if not (1 <= len(LINE) <= 280):
        raise ValueError(f"line is {len(LINE)} characters, must be 1-280")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    out_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
