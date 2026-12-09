"""Contrast of every colour pair that must contrast (WCAG 2.2 AA: text 4.5:1; control borders, focus rings and chart
marks 3:1), computed from the tokens in app/style.css and the colours of app/icons/favicon.svg.
The page and the header's dusk scene have a day set and a night set. Apricot, the field colour, is the same by day
and by night; it colours the open tab, the main action and the bars at night, and the spectrograms. The model's
status and the header buttons share a cream capsule, the same by day and by night.

    python tools/check_contrast.py        # prints the lowest ratio of each kind; exits 1 if a pair fails
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "app" / "style.css").read_text(encoding="utf-8")
ICONS = ROOT / "app" / "icons"
SURF = ["bg", "surface", "surface-2", "inset", "bay", "hover"]
# The page
TEXT = [(t, s) for t in ["ink", "ink-2"] for s in SURF + ["accent-soft"]] +        [("accent", s) for s in ["bg", "surface", "surface-2", "inset", "bay", "accent-soft"]] +        [("on-accent", "accent"), ("on-danger", "danger-solid"), ("warn", "warn-soft"),
        ("warn", "surface"), ("warn", "surface-2"), ("warn", "bay"), ("danger", "surface"), ("danger", "surface-2"), ("danger", "inset")]
MARKS = [("field-line", s) for s in SURF] +         [(m, s) for m in ["accent", "s1", "s2", "s3"] for s in ["surface", "surface-2", "inset"]] +         [("accent", "accent-soft"), ("warn", "warn-soft"), ("ink", "track"), ("knob", "accent")]
# What apricot paints: the main action, the open tab, the play button, the bars at night, the spectrograms
FIELD_TEXT = [("on-primary", "primary"), ("on-primary", "primary-hover"), ("field-ink", "field"), ("field-ink-2", "field"),
              ("field-ink", "field-hover"), ("field", "spec-lo")]
FIELD_MARKS = [(m, s) for m in ["primary", "bar"] for s in ["surface", "inset"]] +               [("field", "spec-lo"), ("spec-mark", "spec-lo"), ("field-ink", "field")]
# The header: the name and tagline over the stepped sky (they sit on sky-1 at every width; the lower steps are kept as a
# margin), the swifts and the town against it, and the stars at night
SKY = ["sky-1", "sky-2", "sky-3"]
HEAD_TEXT = [("head-ink", s) for s in SKY]
HEAD_MARKS = [(m, s) for m in ["swift", "town"] for s in SKY] + [("town", "hills")]
NIGHT_MARKS = [("sun", "sky-1")]          # the stars, drawn in the moon's colour
# The capsule: the model's status and the buttons, with their hover, the loading dot, the progress and the focus ring
PILL_TEXT = [("pill-ink", "pill-bg"), ("pill-warn", "pill-bg"), ("pill-ink", "pill-hover")]
PILL_MARKS = [("pill-ok", "pill-bg"), ("field-ink-2", "pill-bg"), ("pill-warn", "pill-bg"), ("pill-ink", "pill-track"),
              ("pill-ink", "pill-hover")]


def tokens(block):
    return dict(re.findall(r"--([\w-]+):\s*([^;]+);", block))


def page():
    return tokens(re.search(r":root \{(.*?)\n\}", CSS, re.S).group(1))


def getter(t, theme):
    def get(k):
        v = t[f"{k}-{theme}"] if f"{k}-{theme}" in t else t[k]
        ref = re.fullmatch(r"var\(--([\w-]+)\)", v.strip())
        return get(ref.group(1)) if ref else v.strip()
    return get


def luminance(hex_):
    c = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def over(fg, bg, alpha):
    """fg drawn at alpha opacity over bg, as one colour"""
    return "#" + "".join(f"{round(alpha * int(fg[i:i + 2], 16) + (1 - alpha) * int(bg[i:i + 2], 16)):02x}" for i in (1, 3, 5))


def ratio(a, b):
    la, lb = sorted([luminance(a), luminance(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def report(label, pairs, get, need):
    ratios = [(ratio(get(a), get(b)), a, b) for a, b in pairs]
    low = min(ratios)
    bad = [r for r in ratios if r[0] < need]
    print(f"{label:28} lowest {low[0]:5.2f} ({low[1]} on {low[2]})" + "".join(f"\n    FAIL {r:.2f} {a} on {b}" for r, a, b in bad))
    return bool(bad)


failed = False
t = page()
for theme in ["l", "d"]:
    when = "day" if theme == "l" else "night"
    get = getter(t, theme)
    failed |= report(f"page {when} text", TEXT, get, 4.5)
    failed |= report(f"page {when} marks", MARKS, get, 3.0)
    failed |= report(f"apricot {when} text", FIELD_TEXT, get, 4.5)
    failed |= report(f"apricot {when} marks", FIELD_MARKS, get, 3.0)
    failed |= report(f"header {when} text", HEAD_TEXT, get, 4.5)
    failed |= report(f"header {when} marks", HEAD_MARKS, get, 3.0)
    if theme == "d":
        failed |= report("header night stars", NIGHT_MARKS, get, 3.0)
    # The scream trail is decoration at partial opacity: reported, not required
    trail = over(get("swift"), get("sky-1"), float(get("trail")))
    print(f"{'header ' + when + ' trail':28} {ratio(trail, get('sky-1')):5.2f} (newer half on sky-1; decoration, not required)")
get = getter(t, "l")
failed |= report("capsule text", PILL_TEXT, get, 4.5)
failed |= report("capsule marks", PILL_MARKS, get, 3.0)

# The tab and phone icons: the swift on its apricot tile
favicon = dict(re.findall(r'id="(\w+)"[^>]*?fill="(#[0-9a-fA-F]{6})"', (ICONS / "favicon.svg").read_text(encoding="utf-8")))
failed |= report("tab and phone icon", [("swift", "tile")], favicon.__getitem__, 3.0)
sys.exit(1 if failed else 0)
