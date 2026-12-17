"""Write the one-line AI excuse entry for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "I promised the client a demo at 9:00, got it running at 8:58 by "
    "hard-coding Tuesday in three places, so the README says 'works on my "
    "machine' — it sounded better than admitting the whole thing expires "
    "on Wednesday."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
