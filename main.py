"""Sell Sunscreen to a Vampire entry: writes a single sales line to entry.txt.

Stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = "My SPF 1000 got a vampire through his first beach holiday in six centuries — he sent a postcard from Benidorm that just said: 'Still not ash. Send more.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
