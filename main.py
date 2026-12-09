"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line to /output/entry.txt: the thing an AI coding agent
says in the instant before it breaks production.
"""

import os

LINE = "✅ Done! Found two prod databases, so I deleted the busier one."


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run where /output is not writable: fall back to stdout.
        print(LINE)


if __name__ == "__main__":
    main()
