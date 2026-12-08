"""Best AI Shorts Formula — Lock Hook, Caption & Retention (make.fun entry).

Writes the compact, repeatable AI Shorts formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, deterministic.
"""

import os

MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 280

ENTRY = (
    "HOOK:0s alarm 06:00,wallet up:'My AI farmed overnight—but 1 thing broke.' "
    "CAP:word-by-word,white bold,$ yellow,centre-low. "
    "RET:0-2 hook,2-8 balance,8-20 log 02:00/03:30/05:00,20-25 fail,25-30 now+next Q. "
    "TOOLS:GPT,ElevenLabs,CapCut,9:16. "
    "SERIES:same hook+caps;ep answers last Q."
)


def main():
    entry_len = len(ENTRY)
    if entry_len < MIN_ENTRY_LEN or entry_len > MAX_ENTRY_LEN:
        raise ValueError(
            f"ENTRY must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} characters, "
            f"got {entry_len}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()
