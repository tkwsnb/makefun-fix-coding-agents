from pathlib import Path

DIAGNOSE_PART = "Before writing any code, run the failing test, read its output,"
MINIMAL_FIX_PART = "and state the smallest change that would make it pass."
ENTRY = " ".join((DIAGNOSE_PART, MINIMAL_FIX_PART))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
