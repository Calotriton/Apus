"""Draws the Apus logo, "Swift and call", into app/icons/: a common swift seen from below (anchor-shaped: sickle
wings, short forked tail) above a short waveform of its call, lit in green on a display set in a moulded bezel, like
the displays of the page (ADR 0010). Edit the shapes or colours below and rerun.

    py tools/make_icons.py

logo.svg              the logo, shown in the page header
favicon.svg           the browser-tab icon: the swift alone and larger, since the waveform turns to mush at 16 px
favicon-32.png        the same, for browsers that do not take SVG icons
apple-touch-icon.png  180 x 180, the logo on a full square (phones round the corners themselves)

The dark display sets the logo apart from a light page and the light bezel from a dark one.
tools/check_contrast.py reads the colours back from logo.svg by their ids. The PNGs are drawn by Edge or Chrome,
run headless.
"""
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

BEZEL, SCREEN, SWIFT_INK, CALL_INK = "#c9c0a6", "#10180f", "#8ef59b", "#62c46f"
# The swift, in a 100 x 100 box: wingtips at x 2 and 98, head at y 30, tail tips at y 72
SWIFT = ("M50 30C46 30 44 32 43 36C32 33 13 38 2 63C15 52 31 50 44 55C45 60 45 64 43 72C46 70 48 67 50 65"
         "C52 67 54 70 57 72C55 64 55 60 56 55C69 50 85 52 98 63C87 38 68 33 57 36C56 32 54 30 50 30Z")
# Its call: the length of each bar, left to right, drawn as rounded strokes about one line
CALL = [1, 4, 8, 4, 12, 7, 10, 4, 1]


def display(body, size, radius, inset, screen_radius):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}">'
            f'<rect id="bezel" width="64" height="64" rx="{radius}" fill="{BEZEL}"/>'
            f'<rect id="screen" x="{inset}" y="{inset}" width="{64 - 2 * inset}" height="{64 - 2 * inset}" '
            f'rx="{screen_radius}" fill="{SCREEN}"/>{body}</svg>\n')


def logo(size=64, radius=15):
    swift = f'<path id="swift" transform="translate(9 -2) scale(0.46)" fill="{SWIFT_INK}" d="{SWIFT}"/>'  # x 10-54, y 12-31
    bars = "".join(f"M{14 + 4.5 * i:g} {45 - h / 2:g}v{h:g}" for i, h in enumerate(CALL))         # x 14-50, about y 45
    call = f'<path id="call" d="{bars}" stroke="{CALL_INK}" stroke-width="2.6" stroke-linecap="round"/>'
    return display(swift + call, size, radius, 5, 10)


def favicon(size=64):
    swift = f'<path transform="translate(32 33) scale(0.5) translate(-50 -51)" fill="{SWIFT_INK}" d="{SWIFT}"/>'
    return display(swift, size, 14, 6, 8)


def browser():
    for name in ("msedge", "chrome", "google-chrome", "chromium"):
        if found := shutil.which(name):
            return found
    for path in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                 r"C:\Program Files\Google\Chrome\Application\chrome.exe"):
        if Path(path).exists():
            return path
    raise SystemExit("Edge or Chrome is needed to draw the PNGs")


def png(svg, path, size):
    start = time.time()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        src = Path(tmp) / "icon.svg"
        src.write_text(svg, encoding="utf-8")
        subprocess.run([browser(), "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--default-background-color=00000000", f"--user-data-dir={Path(tmp) / 'profile'}",
                        f"--window-size={size},{size}", f"--screenshot={path}", src.as_uri()],
                       check=True, capture_output=True, timeout=60)
        # Edge's launcher can return before the browser it started has drawn the file: wait for it
        while not (path.exists() and path.stat().st_mtime >= start - 1):
            if time.time() - start > 60:
                raise SystemExit(f"{path.name} was not drawn")
            time.sleep(0.2)


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "app" / "icons"
    out.mkdir(exist_ok=True)
    (out / "logo.svg").write_text(logo(), encoding="utf-8")
    (out / "favicon.svg").write_text(favicon(), encoding="utf-8")
    png(favicon(32), out / "favicon-32.png", 32)
    png(logo(180, radius=0), out / "apple-touch-icon.png", 180)
    print("wrote", ", ".join(sorted(p.name for p in out.iterdir())))
