#!/usr/bin/env python3
"""One Password Rule That Makes No Sense.

Writes a single password rule, exactly as a signup form would state it,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Stdlib only.
"""

import os

LINE = (
    "Must contain one uppercase letter, one lowercase letter, one number, "
    "and one letter that is both uppercase and lowercase."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
