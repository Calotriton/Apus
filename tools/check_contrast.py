"""Contrast of every colour pair that must contrast (WCAG 2.2 AA: text 4.5:1; control borders, focus rings and chart
marks 3:1), computed from the tokens in app/style.css and the colours of app/icons/logo.svg and favicon.svg.
The page has a day set and a night set. The band has one colour per choice in the colour menu, the same by day and by
night; it also colours the main action at night, the bars at night, the open tab and the spectrograms, so every band
colour is checked by day and by night.

    python tools/check_contrast.py        # prints the lowest ratio of each kind; exits 1 if a pair fails
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "app" / "style.css").read_text(encoding="utf-8")
ICONS = ROOT / "app" / "icons"
SURF = ["bg", "surface", "surface-2", "inset", "bay", "hover"]
# The page, the same with every band colour
TEXT = [(t, s) for t in ["ink", "ink-2"] for s in SURF + ["accent-soft"]] + \
       [("accent", s) for s in ["bg", "surface", "surface-2", "inset", "bay", "accent-soft"]] + \
       [("on-accent", "accent"), ("on-danger", "danger-solid"), ("warn", "warn-soft"),
        ("warn", "surface"), ("warn", "surface-2"), ("warn", "bay"), ("danger", "surface"), ("danger", "surface-2"), ("danger", "inset")]
MARKS = [("field-line", s) for s in SURF] + \
        [(m, s) for m in ["accent", "s1", "s2", "s3"] for s in ["surface", "surface-2", "inset"]] + \
        [("accent", "accent-soft"), ("warn", "warn-soft"), ("ink", "track"), ("knob", "accent")]
# What the band colour paints: the main action, the bars at night, the band itself, the open tab, the spectrograms
BAND_TEXT = [("on-primary", "primary"), ("on-primary", "primary-hover"), ("field-ink", "field"), ("field-ink-2", "field"),
             ("field-ink", "field-hover")]
BAND_MARKS = [(m, s) for m in ["primary", "bar"] for s in ["surface", "inset"]] + \
             [("field", "spec-lo"), ("spec-mark", "spec-lo"), ("field-ink", "field")]
# The model's status: a white chip on the band, the same by day and by night
PILL_TEXT = [("pill-ink", "pill-bg"), ("pill-warn", "pill-bg")]
PILL_MARKS = [("pill-ok", "pill-bg"), ("field-ink-2", "pill-bg"), ("pill-ink", "pill-track")]


def tokens(block):
    return dict(re.findall(r"--([\w-]+):\s*([^;]+);", block))


def palettes():
    base = tokens(re.search(r":root \{(.*?)\n\}", CSS, re.S).group(1))
    out = {"saffron": base}
    for name, block in re.findall(r':root\[data-palette="(\w+)"\] \{(.*?)\}', CSS, re.S):
        out[name] = {**base, **tokens(block)}
    return out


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
for theme in ["l", "d"]:
    when = "day" if theme == "l" else "night"
    for name, t in palettes().items():
        get = getter(t, theme)
        if name == "saffron":
            failed |= report(f"page {when} text", TEXT, get, 4.5)
            failed |= report(f"page {when} marks", MARKS, get, 3.0)
        failed |= report(f"{name} {when} text", BAND_TEXT, get, 4.5)
        failed |= report(f"{name} {when} marks", BAND_MARKS, get, 3.0)
for name, t in palettes().items():
    get = getter(t, "l")
    failed |= report(f"model status on {name}", PILL_TEXT, get, 4.5)
    failed |= report(f"model status on {name} dot", PILL_MARKS, get, 3.0)

# The logo: the swift and its call drawn straight on each band colour; the tab icon's swift on its saffron tile
logo = dict(re.findall(r'id="(\w+)"[^>]*?(?:fill|stroke)="(#[0-9a-fA-F]{6})"', (ICONS / "logo.svg").read_text(encoding="utf-8")))
favicon = dict(re.findall(r'id="(\w+)"[^>]*?fill="(#[0-9a-fA-F]{6})"', (ICONS / "favicon.svg").read_text(encoding="utf-8")))
for name, t in palettes().items():
    colours = logo | {"band": getter(t, "l")("field")}
    failed |= report(f"logo on {name}", [("swift", "band"), ("call", "band")], colours.__getitem__, 3.0)
failed |= report("tab icon", [("swift", "tile")], favicon.__getitem__, 3.0)
sys.exit(1 if failed else 0)
