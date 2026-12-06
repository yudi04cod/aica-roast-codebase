#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line (1-180 chars) to /output/entry.txt.
Python standard library only, fully deterministic.

The target is OpenSSL, and the flaw is real: Heartbleed (CVE-2014-0160)
was a missing bounds/length check in the TLS heartbeat handler that let
anyone read up to 64 KB of the server's memory per request.
"""

import os

# Output dir is /output in the grader sandbox; OUTPUT_DIR lets a local
# run verify determinism against a second directory instead.
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")

ROAST = (
    "OpenSSL protects the whole internet's secrets, but one missing "
    "length check let anyone read the server's memory \u2014 the vault "
    "had a steel door and a cardboard wall."
)


def main() -> None:
    # Gate check: the scorer requires UTF-8 text of 1-180 chars,
    # not only whitespace. Fail loudly instead of shipping bad output.
    if not ROAST or not ROAST.strip():
        raise SystemExit("roast line is empty or whitespace-only")
    if len(ROAST) > 180:
        raise SystemExit(f"roast line is {len(ROAST)} chars, over the 180 limit")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
