"""Draws the Apus logo, "Swift and call", into app/icons/: a common swift seen from below (anchor-shaped: sickle
wings, short forked tail) above a short waveform of its call, in dark ink. In the page it is drawn straight on the
coloured band of the header, with no tile (ADR 0012). Edit the shapes or colours below and rerun.

    py tools/make_icons.py

logo.svg              the logo, shown on the band of the page header
favicon.svg           the browser-tab icon: the swift alone and larger, since the waveform turns to mush at 16 px,
                      on a saffron tile, as a tab has no band behind it
favicon-32.png        the same, for browsers that do not take SVG icons
apple-touch-icon.png  180 x 180, the logo on a full saffron square (phones round the corners themselves)

The ink is the band's ink and the tile is the default band colour, saffron (app/style.css).
tools/check_contrast.py reads the colours back from logo.svg and favicon.svg by their ids. The PNGs are drawn by
Edge or Chrome, run headless.
"""
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

INK, TILE = "#201c12", "#f5b700"
# The swift, in a 100 x 100 box: wingtips at x 2 and 98, head at y 30, tail tips at y 72
SWIFT = ("M50 30C46 30 44 32 43 36C32 33 13 38 2 63C15 52 31 50 44 55C45 60 45 64 43 72C46 70 48 67 50 65"
         "C52 67 54 70 57 72C55 64 55 60 56 55C69 50 85 52 98 63C87 38 68 33 57 36C56 32 54 30 50 30Z")
# Its call: the length of each bar, left to right, drawn as rounded strokes about one line
CALL = [1, 4, 8, 4, 12, 7, 10, 4, 1]


def svg(body, size, radius=None):
    """The drawing, alone or (with a radius) on a saffron tile."""
    tile = "" if radius is None else f'<rect id="tile" width="64" height="64" rx="{radius}" fill="{TILE}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}">{tile}{body}</svg>\n'


def logo(size=64, radius=None):
    swift = f'<path id="swift" transform="translate(9 -2) scale(0.46)" fill="{INK}" d="{SWIFT}"/>'  # x 10-54, y 12-31
    bars = "".join(f"M{14 + 4.5 * i:g} {45 - h / 2:g}v{h:g}" for i, h in enumerate(CALL))         # x 14-50, about y 45
    call = f'<path id="call" d="{bars}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
    return svg(swift + call, size, radius)


def favicon(size=64):
    swift = f'<path id="swift" transform="translate(32 33) scale(0.5) translate(-50 -51)" fill="{INK}" d="{SWIFT}"/>'
    return svg(swift, size, 14)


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
