"""Cat Hotel Review: One Line, No Mercy — make.fun one-liner entry.

Writes the single review line to entry.txt (MAKEFUN_OUTPUT_DIR when set,
otherwise the script directory) and prints it to stdout.
"""

import os

LINE = "One star: the staff packed a suitcase, dragged out the vet carrier, and called it a getaway — I booked the heated lap, not a thermometer up my tail."


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
