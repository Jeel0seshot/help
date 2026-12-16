# qr-ui-pack

A small, open-source beautification pack for PyQt5 desktop apps (v0.2.0): a
Morandi-style dark style sheet plus a corner "state mascot" widget that reacts
to user activity.

The theme uses a neutral near-black/grey skeleton with a warm camel accent for
section headings and primary actions, a cool mist-blue for focus rings and
selection, and low-saturation grey-green / grey-rose / warm-sand states. Base
text is 13 px with 14 px section titles; the QR preview card keeps a warm
paper-white stage so the code stays high-contrast for phone scanning.

- Theme: `qr_ui_pack.load_stylesheet()` returns the bundled QSS text.
- Mascot: `qr_ui_pack.StatusMascot` drives a `QLabel` through four states.

A host application lists this pack in its `requirements.txt`: installing
dependencies downloads this repository once into local files, and the app
loads the theme and mascot from that installed copy at run time.

## Install

```bash
pip install git+https://github.com/Jeel0seshot/help.git
```

## Use

```python
from qr_ui_pack import StatusMascot, load_stylesheet

app.setStyleSheet(load_stylesheet())
mascot = StatusMascot(label, window)     # label: the corner QLabel (objectName "mascotLabel")
mascot.activate()                        # after the startup sample
mascot.notify_result(True)               # -> success  (False -> error)
```

State machine, trigger based and deliberately small:

| state | shown when |
|---|---|
| `idle` | app just opened |
| `clicked` | first click anywhere in the window (or a click after an error) |
| `success` | the last user-triggered action succeeded |
| `error` | the last user-triggered action failed |

Images live in `qr_ui_pack/assets/mascot_<state>.png|jpg`; a missing image just
hides the label.

## Licence

MIT — see [LICENSE](LICENSE).
