"""Shared drawing tools for the UV-light graphics: fonts, rosettes, the lamp, timing."""
import hashlib
import math
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path("C:/Windows/Fonts")
NIGHT, DEEP, FAINT, SOFT, PAPER = "#0B0620", "#170D3A", "#38287A", "#A797EC", "#F1EDFF"
LAMP, LIME, AQUA, HOT = "#7A4DFF", "#D8FF3E", "#3DF2DE", "#FF5147"


class Face:
    def __init__(self, file):
        f = TTFont(FONTS / file, fontNumber=0)
        self.glyphs, self.cmap = f.getGlyphSet(), f.getBestCmap()
        self.upm = f["head"].unitsPerEm

    def width(self, s, size):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in s) * size / self.upm

    def text(self, s, x, y, size, fill, anchor="start", extra="", fit=None):
        if fit and self.width(s, size) > fit:
            raise ValueError(f"{s!r} is {self.width(s, size):.0f}px wide, only {fit} available")
        k = size / self.upm
        x -= {"start": 0, "middle": self.width(s, size) / 2, "end": self.width(s, size)}[anchor]
        nd = 1 if size > 14 else 2
        pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.{nd}f}".rstrip("0").rstrip("."))
        for c in s:
            g = self.glyphs[self.cmap[ord(c)]]
            g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += g.width * k
        return f'<path fill="{fill}" d="{pen.getCommands()}" {extra}/>'


CUT = Face("CASTELAR.TTF")      # engraved capitals, like a banknote
NUM = Face("COPRGTB.TTF")       # the solid capitals of a certificate
OCR = Face("OCRAEXT.TTF")       # the machine-readable zone of a passport
SYM = Face("seguisym.ttf")      # chess pieces


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" {extra}/>'


def tick(cx, cy, r, colour):
    return (f'<path d="M{cx - r:g} {cy:g}l{r * .7:g} {r * .7:g}l{r * 1.3:g} {-r * 1.4:g}" fill="none" '
            f'stroke="{colour}" stroke-width="{r * .4:g}"/>')


def cross(cx, cy, r, colour):
    return (f'<path d="M{cx - r:g} {cy - r:g}l{2 * r:g} {2 * r:g}m0 {-2 * r:g}l{-2 * r:g} {2 * r:g}" '
            f'fill="none" stroke="{colour}" stroke-width="{r * .4:g}"/>')


def loop(points):
    """A smooth closed path through the midpoints of `points`."""
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    x, y = mid(points[-1], points[0])
    d = f"M{x:.1f} {y:.1f}"
    for a, b in zip(points, points[1:] + points[:1]):
        m = mid(a, b)
        d += f"Q{a[0]:.1f} {a[1]:.1f} {m[0]:.1f} {m[1]:.1f}"
    return d + "z"


def rosette(tag, seed, r, colours, width=1.0, spin=None):
    """A banknote rosette grown from the SHA-256 of `seed`: same name, same flower.

    Returns (defs, body). Each ring is one wavy line, copied and turned."""
    h = hashlib.sha256(seed.encode()).digest()
    defs = body = ""
    rings = ((1.0, .16), (.74, .2), (.45, .16))
    for i, (outer, depth) in enumerate(rings):
        n = 5 + h[i * 3] % 8
        copies = 7 + h[i * 3 + 1] % 5
        second = .25 + h[i * 3 + 2] / 255 * .5
        steps = n * 14
        pts = []
        for s in range(steps):
            a = 2 * math.pi * s / steps
            wave = (math.cos(n * a) + second * math.cos(3 * n * a)) / (1 + second)
            q = r * (outer - depth + depth * wave)
            pts.append((q * math.cos(a), q * math.sin(a)))
        defs += f'<path id="{tag}{i}" d="{loop(pts)}"/>'
        uses = "".join(f'<use href="#{tag}{i}" transform="rotate({360 * c / copies / n:.2f})"/>' for c in range(copies))
        cls = f' class="{spin}{i % 2}"' if spin else ""
        body += f'<g{cls} fill="none" stroke="{colours[i % len(colours)]}" stroke-width="{width}">{uses}</g>'
    return defs, body


SPIN = ("@keyframes turn{to{transform:rotate(360deg)}}.r0{animation:turn 90s linear infinite}"
        ".r1{animation:turn 70s linear infinite reverse}")


class Clock:
    """Collects CSS animations that share one loop length."""

    def __init__(self, seconds):
        self.T, self.css = seconds, ""

    def p(self, t):
        return f"{min(100, 100 * t / self.T):.2f}%"

    def show(self, cls, *stops, fade=.18):
        """Opacity over time from (seconds, value) stops, starting at 0."""
        frames, last = "", stops[0][1]
        for t, v in stops:
            frames += f"{self.p(t)}{{opacity:{last}}}{self.p(t + fade)}{{opacity:{v}}}" if t else f"0%{{opacity:{v}}}"
            last = v
        self.css += f".{cls}{{animation:{cls} {self.T}s infinite}}@keyframes {cls}{{{frames}100%{{opacity:{last}}}}}"

    def at(self, cls, t):
        self.show(cls, (0, 0), (t, 1))

    def stamp(self, cls, t):
        """Lands like a rubber stamp."""
        self.css += (f".{cls}{{animation:{cls} {self.T}s infinite;transform-box:fill-box;transform-origin:center}}"
                     f"@keyframes {cls}{{0%,{self.p(t)}{{opacity:0;transform:scale(1.9)}}{self.p(t + .16)}{{opacity:1;transform:scale(.95)}}"
                     f"{self.p(t + .3)},100%{{opacity:1;transform:none}}}}")

    def draw(self, cls, t, length=.6):
        """Draws a line whose pathLength is 1."""
        self.css += (f".{cls}{{animation:{cls} {self.T}s infinite}}@keyframes {cls}{{0%,{self.p(t)}{{stroke-dashoffset:1}}"
                     f"{self.p(t + length)},100%{{stroke-dashoffset:0}}}}")

    def move(self, cls, *stops, ease="ease-in-out"):
        """Transform over time from (seconds, css transform) stops."""
        frames = "".join(f"{self.p(t)}{{transform:{v}}}" for t, v in stops)
        self.css += f".{cls}{{animation:{cls} {self.T}s {ease} infinite}}@keyframes {cls}{{{frames}}}"


def rubber(label, cx, cy, size, colour, cls, turn=-5):
    w, h = OCR.width(label, size) + size * 1.1, size * 1.75
    return (f'<g transform="translate({cx:g} {cy:g}) rotate({turn})"><g class="{cls}">'
            f'<rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{NIGHT}" stroke="{colour}" stroke-width="4"/>'
            f'<rect x="{-w / 2 + 7:.1f}" y="{-h / 2 + 7:.1f}" width="{w - 14:.1f}" height="{h - 14:.1f}" rx="2" fill="none" stroke="{colour}" stroke-width="1.5"/>'
            f'{OCR.text(label, 0, size * .36, size, colour, "middle")}</g></g>')


GLOW = (f'<radialGradient id="glow"><stop offset="0" stop-color="{LAMP}" stop-opacity=".62"/><stop offset=".55" stop-color="{LAMP}" '
        f'stop-opacity=".26"/><stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="hole"><stop offset="0" stop-color="#fff"/><stop offset=".72" stop-color="#fff"/>'
        '<stop offset="1" stop-color="#000"/></radialGradient>')


def svg(path, w, h, title, body, css="", defs=""):
    style = f"<style>@media (prefers-reduced-motion:no-preference){{{css}}}</style>" if css else ""
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
           f'<title>{title}</title>{style}<defs>{GLOW}{defs}</defs>{rect(0, 0, w, h, NIGHT)}{body}</svg>')
    Path(path).write_text(out, encoding="utf-8")
    print(f"{Path(path).name:26}{len(out) // 1024:5} KB")
