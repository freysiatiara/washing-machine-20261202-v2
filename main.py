"""Write the washing machine's one-line joke to entry.txt.

Writes ENTRY_TEXT to MAKEFUN_OUTPUT_DIR/entry.txt when that variable is
set, otherwise to ./output/entry.txt, then verifies the written bytes.
"""

import os

ENTRY_TEXT = "Oh, so the silk blouse gets hand-washed in the sink like royalty, and I get your gym socks. Noted. The spin will remember this."

def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        assert f.read() == ENTRY_TEXT.encode("utf-8")
    return path


write_entry()
