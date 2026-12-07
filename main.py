#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes the single promotional line to /output/entry.txt.
The line is at most 280 characters of UTF-8 text.
"""

import os

LINE = "Wake to Bromo's sea of mist at dawn, eat rendang in Padang by noon, surf Uluwatu at sunset — one ticket, three lifetimes in Indonesia."

def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, must be 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")

if __name__ == "__main__":
    main()
