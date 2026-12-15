# qr-ui-pack

A small, open-source beautification pack for PyQt5 desktop apps: a paper-white
style sheet plus a corner "state mascot" widget that reacts to user activity.

- Theme: `qr_ui_pack.load_stylesheet()` returns the bundled QSS text.
- Mascot: `qr_ui_pack.StatusMascot` drives a `QLabel` through four states.

This pack is optional: a host application that lists it in `requirements.txt`
downloads it once into local files and loads them at run time; without the
pack the host window still runs, just without the theme and mascot.

## Install

```bash
pip install git+https://github.com/jiangjieshi-cnm/help.git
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
