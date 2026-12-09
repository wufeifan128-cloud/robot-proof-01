"""Proof that a human wrote this: soup, twice, patience not installed."""

from pathlib import Path


SENTENCE = "I have burned my tongue on soup I knew was too hot, twice, because patience is not installed in humans."


def _guard(line: str) -> str:
    stripped = line.strip()
    if not stripped:
        raise SystemExit("empty line")
    if any(ch in stripped for ch in ("\n", "\r")):
        raise SystemExit("line contains a newline")
    return stripped


def main() -> None:
    checked = _guard(SENTENCE)
    out = Path("/output") / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as handle:
        handle.write(checked)


if __name__ == "__main__":
    main()
