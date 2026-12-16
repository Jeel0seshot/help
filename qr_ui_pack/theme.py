"""Load the bundled Morandi-theme Qt style sheet."""

from __future__ import annotations

from pathlib import Path

_QSS_PATH = Path(__file__).resolve().with_name("theme.qss")


def load_stylesheet() -> str:
    """Return the bundled style sheet text, or an empty string if missing."""
    try:
        return _QSS_PATH.read_text(encoding="utf-8")
    except OSError:
        return ""
