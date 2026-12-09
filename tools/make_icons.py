"""Draws the Apus icons into app/icons/: a common swift seen from below (anchor-shaped: sickle wings, short forked
tail) in forest green on apricot, the colours of the header (ADR 0013). The header draws the same swift, several
times, in its dusk scene (app/index.html), so there is no separate logo file. Edit the shape or colours below, rerun,
and copy the swift's path into the scene if you change it.

    py tools/make_icons.py

favicon.svg           the browser-tab icon: the swift on an apricot tile
favicon-32.png        the same, for browsers that do not take SVG icons
apple-touch-icon.png  180 x 180, the swift on a full apricot square (phones round the corners themselves)

The ink and the tile are --field-ink and --field in app/style.css. tools/check_contrast.py reads the colours back
from favicon.svg by their ids. The PNGs are drawn by Edge or Chrome, run headless.
"""
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

INK, TILE = "#16302b", "#f0a25e"
# The swift, in a 100 x 100 box: wingtips at x 3 and 97, head at y 34, tail tips at y 69
SWIFT = ("M50 34C47 34 45.5 36 45 39C33 37 16 45 3 66C17 54 33 49 44.5 50C45 56 45 61 42.5 69L50 60.5L57.5 69"
         "C55 61 55 56 55.5 50C67 49 83 54 97 66C84 45 67 37 55 39C54.5 36 53 34 50 34Z")


def icon(size=64, radius=14):
    """The swift, as large as the tile allows, on an apricot tile (radius 0: a full square)."""
    swift = f'<path id="swift" transform="translate(32 33) scale(0.58) translate(-50 -51.5)" fill="{INK}" d="{SWIFT}"/>'
    tile = f'<rect id="tile" width="64" height="64" rx="{radius}" fill="{TILE}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}">{tile}{swift}</svg>\n'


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
    (out / "logo.svg").unlink(missing_ok=True)      # retired in ADR 0013: the header draws its swifts itself
    (out / "favicon.svg").write_text(icon(), encoding="utf-8")
    png(icon(32), out / "favicon-32.png", 32)
    png(icon(180, radius=0), out / "apple-touch-icon.png", 180)
    print("wrote", ", ".join(sorted(p.name for p in out.iterdir())))
