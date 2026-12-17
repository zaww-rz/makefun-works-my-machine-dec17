"""Verify the entry text without reading any generated output file."""

import tempfile
from pathlib import Path

from main import ENTRY

EXPECTED = (
    "I promised the client a demo at 9:00, got it running at 8:58 by "
    "hard-coding Tuesday in three places, so the README says 'works on my "
    "machine' — it sounded better than admitting the whole thing expires "
    "on Wednesday."
)


def main() -> None:
    assert ENTRY == EXPECTED
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "entry.txt"
        path.write_text(ENTRY + "\n", encoding="utf-8")
        assert path.read_text(encoding="utf-8") == EXPECTED + "\n"
    print(f"OK: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()
