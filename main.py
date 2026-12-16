"""Load-Bearing Excuse: write the one-line excuse (119 characters) to entry.txt."""

import os
from pathlib import Path

ENTRY = "My temporary misspelled cache key became an API: three services read it now, so fixing the typo would log everyone out."


def main() -> None:
    # Gate: 1-200 characters, exactly one line.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY and ENTRY.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
