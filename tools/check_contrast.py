"""Contrast of every colour pair that must contrast (WCAG 2.2 AA: text 4.5:1; control borders, focus rings and chart
marks 3:1), computed from the tokens in app/style.css and the colours of app/icons/logo.svg.
The casing has a day set and a night set. The displays have one set per phosphor colour, shown on either casing, so
every phosphor is checked by day and by night.

    python tools/check_contrast.py        # prints the lowest ratio of each kind; exits 1 if a pair fails
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "app" / "style.css").read_text(encoding="utf-8")
LOGO = (ROOT / "app" / "icons" / "logo.svg").read_text(encoding="utf-8")
CASE = ["bg", "surface", "surface-2", "hover"]
TEXT = [(t, s) for t in ["ink", "ink-2"] for s in CASE + ["accent-soft", "bay"]] + \
       [("accent", s) for s in ["bg", "surface", "surface-2", "accent-soft"]] + \
       [("on-accent", "accent"), ("on-key", "key"), ("on-danger", "danger-solid"), ("on-legend", "legend"),
        ("warn", "warn-soft"), ("danger", "surface"), ("danger", "surface-2")]
MARKS = [("field-line", s) for s in ["surface", "surface-2", "bg", "bay"]] + \
        [(m, s) for m in ["accent", "bar", "s1", "s2", "s3", "key-bound"] for s in ["surface", "surface-2"]] + \
        [("accent", "accent-soft"), ("warn", "warn-soft"), ("tape", "bay"), ("tape-label", "tape")]
# The displays: readouts, the bars and the focus ring on the glass, the spectrogram's window marks
SCREEN_TEXT = [(t, s) for t in ["crt-ink", "crt-ink-2", "crt-warn"] for s in ["crt", "crt-2"]]
SCREEN_MARKS = [("crt-ink", "crt-2"), ("crt-ink-2", "crt"), ("key", "crt")]


def tokens(block):
    return dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", block))


def palettes():
    base = tokens(re.search(r":root \{(.*?)\n\}", CSS, re.S).group(1))
    out = {"green": base}
    for name, block in re.findall(r':root\[data-palette="(\w+)"\] \{(.*?)\}', CSS, re.S):
        out[name] = {**base, **tokens(block)}
    return out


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
    print(f"{label:22} lowest {low[0]:5.2f} ({low[1]} on {low[2]})" + "".join(f"\n    FAIL {r:.2f} {a} on {b}" for r, a, b in bad))
    return bool(bad)


failed = False
for name, t in palettes().items():
    for theme in ["l", "d"]:
        get = lambda k: t.get(f"{k}-{theme}") or t[k]                    # noqa: E731
        when = "day" if theme == "l" else "night"
        if name == "green":                                              # the casing is the same with every phosphor
            failed |= report(f"casing {when} text", TEXT, get, 4.5)
            failed |= report(f"casing {when} marks", MARKS, get, 3.0)
        failed |= report(f"{name} {when} display text", SCREEN_TEXT, get, 4.5)
        failed |= report(f"{name} {when} display marks", SCREEN_MARKS, get, 3.0)

# The logo: the swift and its call on the display, the display on a light page, the bezel on a dark one
logo = dict(re.findall(r'id="(\w+)"[^>]*?(?:fill|stroke)="(#[0-9a-fA-F]{6})"', LOGO))
case = palettes()["green"]
logo |= {"day header": case["surface-l"], "night header": case["surface-d"]}
failed |= report("logo marks", [("swift", "screen"), ("call", "screen"), ("screen", "day header"), ("bezel", "night header")],
                 logo.__getitem__, 3.0)
sys.exit(1 if failed else 0)
