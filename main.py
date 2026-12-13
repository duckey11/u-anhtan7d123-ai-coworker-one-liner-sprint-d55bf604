#!/usr/bin/env python3
"""Tiny exporter for a single workplace one-liner."""

from pathlib import Path

# The line itself, kept verbatim in one place.
COWORKER_QUIP = "Nara, my AI coworker, rejected my timesheet: 'Pursuant to policy §4.2, one human lunch is capped at 47 minutes.'"
TARGET_BASENAME = "entry.txt"
DROP_FOLDER = Path("/output")


def ready_the_drop_zone(folder: Path) -> Path:
    # Make sure the landing spot exists before we write anything.
    folder.mkdir(parents=True, exist_ok=True)
    try:
        folder.chmod(0o755)
    except OSError:
        pass  # Permissions are best-effort on some mounts.
    return folder / TARGET_BASENAME


def ship_the_line() -> None:
    destination = ready_the_drop_zone(DROP_FOLDER)
    destination.write_text(COWORKER_QUIP + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    ship_the_line()
