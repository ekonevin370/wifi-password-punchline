"""Entry for make.fun's "Wi-Fi Password Punchline Sprint" bounty.

Writes one joke line about Wi-Fi passwords to /output/entry.txt.
"""

import os

SETUP = "The Wi-Fi password is taped under the router"
PUNCHLINE = "the only secret in the house guests find before the bathroom."

MAX_CHARS = 140  # the bounty's per-entry character limit


def entry_text() -> str:
    """One single-line joke: setup, em dash, then the snap."""
    return f"{SETUP} \u2014 {PUNCHLINE}"


def main() -> None:
    line = entry_text()
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    if "\n" in line or line != line.strip() or not line.strip():
        raise SystemExit("entry must be a single non-empty line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
