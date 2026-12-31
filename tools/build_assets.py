"""Generates every graphic in ../assets.

Text is converted to outlines, so the SVGs look identical on every machine.
Animations are CSS only and switch off under prefers-reduced-motion; the
resting state of each file is its finished picture.

Needs: pip install fonttools   (and the Windows fonts named below)
"""
import random
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).resolve().parent.parent / "assets"
FONTS = Path("C:/Windows/Fonts")

RED, BLUE, INK = "#D3213A", "#2443C4", "#14205A"
PALE, MID, WHITE = "#E8EDFC", "#BECBF2", "#FFFFFF"


class Face:
    def __init__(self, file, **axes):
        f = TTFont(FONTS / file)
        if axes:
            f = instantiateVariableFont(f, axes)
        self.glyphs, self.cmap = f.getGlyphSet(), f.getBestCmap()
        self.upm = f["head"].unitsPerEm

    def width(self, s, size):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in s) * size / self.upm

    def text(self, s, x, y, size, fill, anchor="start", extra=""):
        k = size / self.upm
        w = self.width(s, size)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        for c in s:
            g = self.glyphs[self.cmap[ord(c)]]
            g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += g.width * k
        return f'<path fill="{fill}" d="{pen.getCommands()}" {extra}/>'


SLAB = Face("ROCKEB.TTF")
SANS = Face("bahnschrift.ttf", wght=500, wdth=100)
MONO = Face("consolab.ttf")


def save(name, w, h, title, body, css=""):
    style = f"<style>@media (prefers-reduced-motion:no-preference){{{css}}}</style>" if css else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img"><title>{title}</title>{style}{body}</svg>')
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"{name:22}{len(svg) // 1024:5} KB")


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" {extra}/>'


# ---------------------------------------------------------------- the hero
# The board is a hex dump: 64 squares, 64 ASCII bytes, one message.
MESSAGE = "I BREAK IN WITH CONSENT AND DEFEND WITH EVIDENCE. TRUST NOTHING."
# The intruder's knight moves through it. The bytes it lands on spell a word,
# and only the last one lies on the rook's lines.
WORD, PATH, ROOK = "INSIDER", [42, 25, 19, 36, 26, 20, 3], 7
KNIGHT = ('<path d="M17 60V53H53V60Z"/><path d="M23 50C23 40 33 37 33 31L22 35L16 28L28 15L30 8L37 13C49 16 52 32 48 50Z"/>'
          '<circle cx="33" cy="21" r="2.4" fill="{c}"/>')
CASTLE = '<path d="M17 60V53H53V60Z"/><path d="M19 13H27V19H31V13H39V19H43V13H51V28H46L48 50H22L24 28H19Z"/>'
HOP, SLIDE = 1.0, 0.4
CAUGHT = 1.0 + HOP * len(PATH) + 0.6
TOTAL = CAUGHT + 7.4


def check_puzzle():
    assert len(MESSAGE) == 64 and "".join(MESSAGE[i] for i in PATH) == WORD
    for p, q in zip(PATH, PATH[1:]):
        assert sorted((abs(p // 8 - q // 8), abs(p % 8 - q % 8))) == [1, 2], "not a knight move"
    seen = [q // 8 == ROOK // 8 or q % 8 == ROOK % 8 for q in PATH]
    assert seen == [False] * 6 + [True], "the rook should see only the last square"


def pct(t):
    return f"{100 * t / TOTAL:.2f}%"


def appear(cls, t, gone=None):
    """Hidden until t, and hidden again as the loop restarts (or at `gone`)."""
    off = TOTAL - 0.5 if gone is None else gone
    return (f".{cls}{{animation:{cls} {TOTAL:g}s infinite}}@keyframes {cls}{{0%,{pct(t)}{{opacity:0}}"
            f"{pct(t + .15)},{pct(off)}{{opacity:1}}{pct(off + .15)},100%{{opacity:0}}}}")


def tile(piece, ground, ink):
    return rect(0, 0, 70, 70, ground) + f'<g fill="{ink}">{piece.replace("{c}", ground)}</g>'


def board_svg(x0, y0, size):
    xy = lambda i: (i % 8 * 70, i // 8 * 70)
    out = [f'<g transform="translate({x0} {y0}) scale({size / 70:g})">', rect(0, 0, 560, 560, BLUE)]
    dark = "".join(f"M{f * 70} {r * 70}h70v70h-70z" for f in range(8) for r in range(8) if (f + r) % 2)
    out.append(f'<path fill="{INK}" d="{dark}"/>')
    for i, ch in enumerate(MESSAGE):
        x, y = xy(i)
        out.append(MONO.text(f"{ord(ch):02X}", x + 35, y + 45, 30, "#B4C3F7", "middle"))
    css = []
    for n, i in enumerate(PATH):
        x, y = xy(i)
        out.append(f'<g class="p{n}">{rect(x, y, 70, 70, RED)}{SLAB.text(MESSAGE[i], x + 35, y + 50, 42, WHITE, "middle")}</g>')
        css.append(appear(f"p{n}", .3 + n * HOP))
    # The rook's line lights up, then the rook takes.
    (rx, ry), (kx, ky) = xy(ROOK), xy(PATH[-1])
    out.append(rect(kx + 70, ry + 31, rx - kx - 70, 8, WHITE, 'class="beam" opacity="0"'))
    css.append(appear("beam", CAUGHT - .8, CAUGHT + .2))
    ease = "animation-timing-function:cubic-bezier(.3,0,.1,1)"
    frames = []
    for n, i in enumerate(PATH):
        x, y = xy(i)
        t = .3 + n * HOP
        frames.append(f"{pct(t if n else 0)},{pct(t + HOP - SLIDE)}{{transform:translate({x}px,{y}px);opacity:1;{ease}}}")
    frames.append(f"{pct(CAUGHT + .3)}{{transform:translate({kx}px,{ky}px);opacity:1}}"
                  f"{pct(CAUGHT + .4)},100%{{transform:translate({kx}px,{ky}px);opacity:0}}")
    css.append(f".knight{{animation:knight {TOTAL:g}s infinite}}@keyframes knight{{{''.join(frames)}}}")
    out.append(f'<g class="knight" opacity="0">{tile(KNIGHT, RED, WHITE)}</g>')
    css.append(f".rook{{animation:rook {TOTAL:g}s infinite}}@keyframes rook{{0%,{pct(CAUGHT)}{{transform:translate({rx}px,{ry}px);{ease}}}"
               f"{pct(CAUGHT + .45)},{pct(TOTAL - .6)}{{transform:translate({kx}px,{ky}px);{ease}}}100%{{transform:translate({rx}px,{ry}px)}}}}")
    out.append(f'<g class="rook" style="transform:translate({kx}px,{ky}px)">{tile(CASTLE, WHITE, INK)}</g>')
    return "".join(out) + "</g>", "".join(css)


def panel(x, scale, ys):
    """Name, headline, role, and a log of what the intruder has read so far."""
    name, head, lead, role, log = ys
    css = []
    body = SANS.text("Sujay G", x, name, 38 * scale, INK)
    for i, line in enumerate(["Every", "network is", "a board."]):
        body += SLAB.text(line, x - 3, head + i * lead, 84 * scale, INK)
    body += SANS.text("Security and AI engineering student", x, role, 33 * scale, BLUE)
    size = 30 * scale
    body += SANS.text("Intruder read", x, log, size, INK)
    cx = x + SANS.width("Intruder read", size) + 16 * scale
    for n, ch in enumerate(WORD):
        body += SLAB.text(ch, cx, log, size, RED, extra=f'class="p{n}"')
        cx += SLAB.width(ch, size) + 3 * scale
    body += SANS.text("Caught.", cx + 14 * scale, log, size, INK, extra='class="end"')
    css.append(appear("end", CAUGHT + .45))
    return body, "".join(css)


def hero():
    check_puzzle()
    title = "Sujay G, security and AI engineering student. Every network is a board."
    b, c1 = board_svg(720, 0, 70)
    t, c2 = panel(56, 1, (88, 190, 86, 422, 500))
    save("hero.svg", 1280, 560, title, rect(0, 0, 720, 560, PALE) + t + b, c1 + c2)
    b, c1 = board_svg(0, 600, 90)
    t, c2 = panel(44, 1.14, (88, 200, 98, 462, 542))
    save("hero-mobile.svg", 720, 1320, title, rect(0, 0, 720, 600, PALE) + t + b, c1 + c2)
    save("knight.svg", 70, 70, "Knight", tile(KNIGHT, RED, WHITE))
    save("rook.svg", 70, 70, "Rook", tile(CASTLE, BLUE, WHITE))


# ------------------------------------------------------------- the projects
def red_team():
    """One command waits for a person; the out-of-scope one never gets that far."""
    T = 12
    p = lambda t: f"{100 * t / T:.1f}%"
    g1, g2, w, h = 470, 850, 350, 64

    def chip(cmd, y, cls, fill, ink):
        return f'<g class="{cls}">{rect(0, y, w, h, fill)}{MONO.text(cmd, w / 2, y + 42, 31, ink, "middle")}</g>'

    y1, y2 = 104, 200
    css = (
        f".a{{animation:a {T}s infinite}}@keyframes a{{0%{{transform:translateX(-420px)}}{p(1.4)},{p(3.6)}{{transform:translateX({g2 - w - 14}px)}}"
        f"{p(4.4)},100%{{transform:translateX({g2 + 40}px)}}}}"
        f".b{{animation:b {T}s infinite}}@keyframes b{{0%,{p(.5)}{{transform:translateX(-420px)}}{p(1.5)},100%{{transform:translateX({g1 - w - 14}px)}}}}"
        f".ok{{animation:ok {T}s infinite}}@keyframes ok{{0%,{p(3)}{{opacity:0}}{p(3.2)},100%{{opacity:1}}}}"
        f".no{{animation:no {T}s infinite}}@keyframes no{{0%,{p(1.5)}{{opacity:0}}{p(1.7)},100%{{opacity:1}}}}")
    body = rect(0, 0, 1280, 300, RED)
    body += SANS.text("Scope policy", g1, 58, 32, WHITE, "middle") + SANS.text("Your approval", g2, 58, 32, WHITE, "middle")
    body += rect(g1 - 4, 80, 8, 14, WHITE) + rect(g1 - 4, y1 + h + 10, 8, 96, WHITE)
    body += rect(g2 - 4, 80, 8, 14, WHITE) + rect(g2 - 4, y1 + h + 10, 8, 96, WHITE)
    body += f'<g style="transform:translateX({g2 + 40}px)" class="a">{chip("nmap 10.0.0.5", y1, "", WHITE, INK)}</g>'
    body += f'<g style="transform:translateX({g1 - w - 14}px)" class="b">{chip("nmap 172.16.9.9", y2, "", INK, WHITE)}</g>'
    body += SANS.text("Out of scope", g1 + 28, y2 + 43, 32, WHITE, extra='class="no"')
    body += SANS.text("Approved", g2 + 28, y2 + 43, 32, WHITE, extra='class="ok"')
    save("red-team.svg", 1280, 300, "An in-scope command waits for approval, then runs. An out-of-scope command is stopped by policy.", body, css)


def isolate(points, target, rng, box):
    """Real isolation-tree cuts: random axis, random value, keep the target's side."""
    x0, y0, x1, y1 = box
    cuts, pts = [], points[:]
    while len(pts) > 1:
        ax = rng.randrange(2)
        lo, hi = min(q[ax] for q in pts), max(q[ax] for q in pts)
        v = rng.uniform(lo, hi)
        cuts.append((v, y0, v, y1) if ax == 0 else (x0, v, x1, v))
        keep_low = target[ax] < v
        pts = [q for q in pts if (q[ax] < v) == keep_low]
        if ax == 0:
            x0, x1 = (x0, v) if keep_low else (v, x1)
        else:
            y0, y1 = (y0, v) if keep_low else (v, y1)
    return cuts


def anomaly():
    rng = random.Random(27)
    pts = []
    while len(pts) < 170:
        x, y = rng.gauss(400, 120), rng.gauss(150, 48)
        if 40 < x < 760 and 24 < y < 276:
            pts.append((x, y))
    odd = (955.0, 92.0)
    normal = min(pts, key=lambda q: (q[0] - 400) ** 2 + (q[1] - 150) ** 2)
    pts.append(odd)
    box = (0, 0, 1280, 300)
    # Average depth over many trees is what the forest actually scores.
    avg = lambda t: sum(len(isolate(pts, t, rng, box)) for _ in range(500)) / 500
    a_odd, a_norm = avg(odd), avg(normal)
    print(f"  mean cuts: outlier {a_odd:.1f}, normal {a_norm:.1f}")

    def pick(t, n, room):
        """One representative tree, with cuts at least `room` px clear of the dot."""
        while True:
            cuts = isolate(pts, t, rng, box)
            if len(cuts) == n and all((abs(a - t[0]) if a == c else abs(b - t[1])) > room for a, b, c, d in cuts):
                return cuts

    co, cn = pick(odd, round(a_odd), 28), pick(normal, round(a_norm), 0)
    T = 14
    css = ""
    body = rect(0, 0, 1280, 300, BLUE)

    def lines(cuts, colour, width, start, gap, tag):
        nonlocal css
        out = ""
        for i, (a, b, c, d) in enumerate(cuts):
            t = start + i * gap
            out += (f'<path d="M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}" pathLength="1" stroke-dasharray="1" stroke="{colour}" '
                    f'stroke-width="{width}" class="{tag}{i}"/>')
            css += (f".{tag}{i}{{animation:{tag}{i} {T}s infinite}}@keyframes {tag}{i}{{0%,{100 * t / T:.1f}%{{stroke-dashoffset:1}}"
                    f"{100 * (t + .35) / T:.1f}%,100%{{stroke-dashoffset:0}}}}")
        return out

    body += lines(cn, "#8FA5F5", 2, 1.6 + len(co) * .4, .3, "n")
    body += lines(co, WHITE, 4, .8, .4, "o")
    body += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{MID}"/>' for x, y in pts if (x, y) not in (odd, normal))
    body += f'<circle cx="{normal[0]:.1f}" cy="{normal[1]:.1f}" r="10" fill="{WHITE}"/>'
    body += f'<circle cx="{odd[0]}" cy="{odd[1]}" r="15" fill="{RED}" stroke="{WHITE}" stroke-width="4"/>'
    body += rect(1000, 176, 280, 124, WHITE)
    body += f'<circle cx="1030" cy="212" r="10" fill="{RED}"/>' + SANS.text(f"alone in {len(co)} cuts", 1054, 223, 30, INK)
    body += f'<circle cx="1030" cy="260" r="8" fill="{WHITE}" stroke="{BLUE}" stroke-width="4"/>' + SANS.text(f"alone in {len(cn)}", 1054, 271, 30, INK)
    save("anomaly.svg", 1280, 300, f"Isolation Forest: random cuts separate the outlier in {len(co)} steps and a normal point in {len(cn)}.", body, css)


def cyberguard():
    """Weights and verdict are the scanner's real output for this URL."""
    url, size, x0 = "http://secure@paypa1.example/login.php", 41, 48
    cw = MONO.width("0", size)
    T, css = 14, ""
    body = rect(0, 0, 1280, 300, INK) + rect(960, 0, 320, 300, RED)
    marks = [("secure@", "+25", "login in host"), ("paypa1", "+58", "posing as paypal"), ("login", "+18", "bait word")]
    for i, (part, pts, why) in enumerate(marks):
        a = x0 + url.index(part) * cw
        w = len(part) * cw
        t = .5 + i * .6
        body += f'<g class="u{i}">{rect(a + 1.5, 82, w - 3, 56, RED)}</g>'
        css += (f".u{i},.w{i}{{animation:u{i} {T}s infinite}}@keyframes u{i}{{0%,{100 * t / T:.1f}%{{opacity:0}}"
                f"{100 * (t + .25) / T:.1f}%,100%{{opacity:1}}}}")
        lx = [48, 372, a + w / 2 - 30][i]
        body += (f'<g class="w{i}"><path d="M{a + w / 2:.1f} 138V168H{lx + 30}V186" fill="none" stroke="{MID}" stroke-width="3"/>'
                 + SLAB.text(pts, lx, 228, 40, WHITE) + SANS.text(why, lx, 264, 28, MID) + "</g>")
    body += MONO.text(url, x0, 125, size, WHITE)
    body += SLAB.text("100", 1120, 170, 130, WHITE, "middle", 'class="v"') + SANS.text("likely malicious", 1120, 226, 32, WHITE, "middle", 'class="v"')
    css += f".v{{animation:v {T}s infinite}}@keyframes v{{0%,{100 * 2.3 / T:.1f}%{{opacity:0}}{100 * 2.5 / T:.1f}%,100%{{opacity:1}}}}"
    save("cyberguard.svg", 1280, 300, "CyberGuard scores a fake PayPal URL 100: credentials in host +25, lookalike brand +58, keyword +18, capped at 100.", body, css)


def promptops():
    """The repo's own demo: 30 cases pass, the candidate prompt breaks two."""
    # Case positions in prompts/*.yaml order: meeting, product, support.
    broken = {15: "medical claim", 20: "unapproved promise"}
    T, x0, gap, css = 14, 240, 22, ""
    body = rect(0, 0, 1280, 300, PALE) + rect(960, 0, 320, 300, INK)
    body += SANS.text("Accepted", 48, 98, 34, INK) + SANS.text("Candidate", 48, 178, 34, INK)
    for row, y in enumerate((64, 144)):
        for i in range(30):
            x = x0 + i * gap
            bad = row == 1 and i in broken
            body += rect(x, y, 16, 44, RED if bad else BLUE, f'class="t{row}x{i}"')
            t = .3 + row * 1.1 + i * .035
            css += (f".t{row}x{i}{{animation:t{row}x{i} {T}s infinite}}@keyframes t{row}x{i}{{0%,{100 * t / T:.1f}%{{opacity:.15}}"
                    f"{100 * (t + .1) / T:.1f}%,100%{{opacity:1}}}}")
    for (i, why), anchor in zip(broken.items(), ("end", "start")):
        x = x0 + i * gap + 8
        body += f'<g class="v"><path d="M{x} 188V218" stroke="{RED}" stroke-width="3"/>{SANS.text(why, x, 248, 28, RED, anchor)}</g>'
    body += SLAB.text("28/30", 1120, 156, 82, WHITE, "middle", 'class="v"') + SANS.text("change rejected", 1120, 212, 32, WHITE, "middle", 'class="v"')
    css += f".v{{animation:v {T}s infinite}}@keyframes v{{0%,{100 * 2.6 / T:.1f}%{{opacity:0}}{100 * 2.8 / T:.1f}%,100%{{opacity:1}}}}"
    save("promptops.svg", 1280, 300, "PromptOps demo: the accepted prompt passes 30 of 30 cases, the candidate 28 of 30, so the change is rejected.", body, css)


def guardgap():
    """The repo's own demo: ten rules, removed in turn; its tests notice one."""
    # Order as guardgap prints it. Only the refund limit (second) was tested.
    pawn = ('<path d="M17 60V53H53V60Z"/><path d="M22 50C29 46 31 39 31 33H25V28H45V33H39C39 39 41 46 48 50Z"/>'
            '<circle cx="35" cy="19" r="10"/>')
    T, size, y0, caught, css = 14, 96, 92, 1, ""
    write = 7.4

    def show(cls, *stops):
        nonlocal css
        frames, last = "", stops[0][1]
        for t, v in stops:
            frames += f"{100 * t / T:.1f}%{{opacity:{last}}}{100 * (t + .15) / T:.1f}%{{opacity:{v}}}" if t else f"0%{{opacity:{v}}}"
            last = v
        css += f".{cls}{{animation:{cls} {T}s infinite}}@keyframes {cls}{{{frames}100%{{opacity:{last}}}}}"

    body = rect(0, 0, 1280, 300, PALE) + rect(960, 0, 320, 300, RED)
    body += SANS.text("Remove a rule. Does a test fail?", 48, 60, 34, INK)
    for i in range(10):
        x, t = i * size, .6 + i * .6
        body += rect(x, y0, size, size, INK if i % 2 else BLUE)
        if i != caught:
            body += rect(x, y0, size, size, RED, f'opacity="0" class="g{i}"')
            show(f"g{i}", (0, 0), (t, 1), (write + i * .14, 0))
        body += f'<g class="p{i}"><g transform="translate({x} {y0}) scale({size / 70:.4f})" fill="{WHITE}">{pawn}</g></g>'
        a, b, c, d = (100 * v / T for v in (t, t + .2, t + .4, t + .6))
        css += (f".p{i}{{animation:p{i} {T}s infinite}}@keyframes p{i}{{0%,{a:.1f}%{{transform:none;opacity:1}}"
                f"{b:.1f}%,{c:.1f}%{{transform:translateY(-40px);opacity:0}}{d:.1f}%,100%{{transform:none;opacity:1}}}}")
        body += (f'<g class="w{i}">{rect(x, y0 + size, size, 40, BLUE if i == caught else RED)}'
                 f'<path d="M{x + 38} {y0 + size + 21}l7 7l13 -14" fill="none" stroke="{WHITE}" stroke-width="5"/></g>')
        show(f"w{i}", (0, 0), (t + .1 if i == caught else write + i * .14, 1))
    x = 48
    for colour, label in ((BLUE, "your test"), (RED, "written by guardgap")):
        body += rect(x, 252, 24, 24, colour) + SANS.text(label, x + 36, 274, 28, INK)
        x += 72 + SANS.width(label, 28)
    body += SLAB.text("0/10", 1120, 156, 82, WHITE, "middle", 'class="s0" opacity="0"')
    body += SLAB.text("1/10", 1120, 156, 82, WHITE, "middle", 'class="s1" opacity="0"') + SLAB.text("10/10", 1120, 156, 82, WHITE, "middle", 'class="s2"')
    body += SANS.text("rules tested", 1120, 212, 32, WHITE, "middle")
    noticed = .6 + caught * .6 + .1
    show("s0", (0, 1), (noticed, 0))
    show("s1", (0, 0), (noticed, 1), (write + 1.5, 0))
    show("s2", (0, 0), (write + 1.5, 1))
    save("guardgap.svg", 1280, 300, "guardgap demo: ten rules are removed in turn. The tests notice one, so guardgap writes the other nine.", body, css)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero()
    red_team()
    anomaly()
    cyberguard()
    guardgap()
    promptops()
