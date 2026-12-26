"""Entry emitter for Blame the Robot: The Mince Pie Excuse-Off.

Reads the sibling line.txt file and writes it verbatim to entry.txt.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set, falling back to /output."""
    # Fallback handles both unset and empty MAKEFUN_OUTPUT_DIR values.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt next to this script and write it verbatim to entry.txt."""
    # Anchor to __file__ so invocation from an external working directory finds line.txt.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw UTF-8 bytes verbatim and set world-readable permissions (0644).
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(entry_bytes)
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
