"""Entry for make.fun bounty u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.

Writes one line: an apology from an AI agent that confidently fixed the
wrong bug. Deterministic, standard library only.
"""

import os

ENTRY = (
    "Sorry \u2014 I was so certain I'd fixed the bug that I already wrote "
    "the postmortem; it turns out the postmortem was the only thing I finished."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry line must be 1-200 chars, got {len(ENTRY)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
