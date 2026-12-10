"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt: the expired-session
notice rewritten as a reassuring promise of restoration, until the
final clause reveals the restored place is the empty form from
before any typing happened. Deterministic, standard library only.
"""

import os

LINE = (
    "Session expired. Sign in again and we will restore you to "
    "exactly where you left off: the empty form, before you typed "
    "a single word."
)


def main():
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE and LINE.strip() == LINE, "one line, 1-199 chars"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
