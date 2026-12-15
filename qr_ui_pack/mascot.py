"""Corner state mascot: a small image that reacts to activity in a window.

State machine (simple, trigger based):
    idle    -- shown until the first click inside the window
    clicked -- the first click (or a retry click after an error)
    success -- the last user-triggered action succeeded
    error   -- the last user-triggered action failed
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from PyQt5.QtCore import QEvent, QObject
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QLabel, QWidget

_EXTENSIONS = (".png", ".jpg", ".jpeg")
_ASSET_DIR = Path(__file__).resolve().parent / "assets"


class StatusMascot(QObject):
    """Drive a QLabel through the four states and wake it on a click."""

    STATES = ("idle", "clicked", "success", "error")

    def __init__(self, label: QLabel, window: QWidget) -> None:
        super().__init__(window)
        self._label = label
        self._window = window
        self._state = "idle"
        self._active = False  # becomes True once the startup sample is done
        self._pixmaps = self._load_pixmaps()
        self.set_state("idle")
        app = QApplication.instance()
        if app is not None:
            app.installEventFilter(self)

    @property
    def state(self) -> str:
        """Current state name (one of :attr:`STATES`)."""
        return self._state

    def activate(self) -> None:
        """Let results change the image (startup generation keeps 'idle')."""
        self._active = True

    def set_state(self, state: str) -> None:
        """Show the picture for *state*; hide the label if it is missing."""
        self._state = state
        pixmap = self._pixmaps.get(state)
        if pixmap is None or pixmap.isNull():
            self._label.hide()
            return
        self._label.setPixmap(pixmap)
        self._label.show()

    def notify_result(self, ok: bool) -> None:
        """Switch to success/error, but only after :meth:`activate`."""
        if self._active:
            self.set_state("success" if ok else "error")

    def eventFilter(self, obj: Any, event: QEvent) -> bool:
        """First click anywhere in the window wakes the mascot; a click after
        an error puts it back into the 'clicked' (retry) state.

        Child widgets swallow mouse events, so the filter is installed on the
        QApplication and only reacts to widgets inside ``window``.
        """
        if event.type() == QEvent.MouseButtonPress and self._state in ("idle", "error"):
            target = obj if isinstance(obj, QWidget) else None
            inside = target is self._window or (
                target is not None and self._window.isAncestorOf(target)
            )
            if inside:
                self.set_state("clicked")
        return super().eventFilter(obj, event)

    @staticmethod
    def _load_pixmaps() -> dict[str, QPixmap]:
        pixmaps: dict[str, QPixmap] = {}
        for state in StatusMascot.STATES:
            for ext in _EXTENSIONS:
                candidate = _ASSET_DIR / f"mascot_{state}{ext}"
                if candidate.exists():
                    pixmaps[state] = QPixmap(str(candidate))
                    break
        return pixmaps
