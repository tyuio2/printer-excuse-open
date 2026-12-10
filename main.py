#!/usr/bin/env python3
"""Write one excuse line for a printer that dies at the worst moment.

The program is deterministic: it always writes the same single line,
makes no network calls, and reads no clock or random input.
"""

import os

EXCUSE = "At 11:58 my printer finally read my essay and refused to be an accomplice."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
