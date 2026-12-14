"""Write an alarm clock's excuse for not waking its owner.

The line is a fixed, deterministic string inside the competition gate
(1 to 200 characters, one line, in the clock's own voice). It is
written to /output/entry.txt, the path the competition harness reads,
creating the directory first so the program does not depend on the
current working directory.
"""

from pathlib import Path

LINE = (
    "At 7 a.m. I rang my heart out; you threw me across the room, "
    "so I filed it under 'message received.'"
)


def check(line: str) -> str:
    """Fail loudly rather than emit a line outside the gate."""
    if not 1 <= len(line) <= 200 or "\n" in line or not line.strip():
        raise ValueError("line must be 1-200 characters on one line")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
