"""Draws the profile's graphics: documents held under a UV lamp.

Text is converted to outlines, so the SVGs look identical on every machine.
Animations are CSS only and switch off under prefers-reduced-motion; the
resting state of each file is its finished picture.

Needs: pip install fonttools segno cryptography   (and the Windows fonts in uv_lib.py)
"""
import hashlib
import math
import random
from pathlib import Path

from uv_lib import (AQUA, CUT, DEEP, FAINT, HOT, LAMP, LIME, NIGHT, NUM, OCR, PAPER, SOFT, SPIN, SYM, Clock, cross, rect,
                    rosette, rubber, svg, tick)

OUT = Path(__file__).resolve().parent.parent / "assets"
W, H = 1280, 340


# ---------------------------------------------------------------- the hero
def check_digit(field):
    """ICAO 9303, the check used in passports: weights 7, 3, 1; A is 10; < is 0."""
    value = lambda c: 0 if c == "<" else int(c) if c.isdigit() else ord(c) - 55
    return sum(value(c) * (7, 3, 1)[i % 3] for i, c in enumerate(field)) % 10


FIELDS = ["RED<TEAM<<", "DETECTION<", "TRUST<ME<<", "AI<TESTING"]
FORGED = 2
DIGITS = [(check_digit(f) + (4 if i == FORGED else 0)) % 10 for i, f in enumerate(FIELDS)]
LINE1 = "GH<G<<SUJAY<<HOLD<IT<UP<TO<THE<LIGHT".ljust(44, "<")


def fibres(w, h, n, rng, clear):
    """The loose glowing threads mixed into security paper."""
    out = ""
    while n:
        x, y, a = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(0, 6.3)
        if any(p < x < r and q < y < s for p, q, r, s in clear):
            continue
        n -= 1
        l, b = rng.uniform(14, 34), rng.uniform(-14, 14)
        out += (f'<path d="M{x:.0f} {y:.0f}q{l / 2 * math.cos(a) - b * math.sin(a):.0f} {l / 2 * math.sin(a) + b * math.cos(a):.0f} '
                f'{l * math.cos(a):.0f} {l * math.sin(a):.0f}" stroke="{rng.choice((LIME, AQUA, HOT))}"/>')
    return f'<g fill="none" stroke-width="1.6" opacity=".75">{out}</g>'


def hero(name, w, h, flower, r, panel, zone, path, clear):
    """`panel` and `zone` draw text in the colours they are given: dark, then lit."""
    clock, T = Clock(20), 20
    cx, cy = flower
    d1, dim = rosette("d", "Sujay2004-real", r, [FAINT], 1.1, "r")
    d2, lit = rosette("l", "Sujay2004-real", r, [LIME, AQUA, HOT], 1.3, "r")
    key = lambda c: f'<path fill="{c}" d="M0-{r * .16:.1f}a{r * .085:.1f} {r * .085:.1f} 0 0 1 {r * .04:.1f} {r * .16:.1f}l{r * .035:.1f} {r * .14:.1f}h-{r * .15:.1f}l{r * .035:.1f}-{r * .14:.1f}a{r * .085:.1f} {r * .085:.1f} 0 0 1 {r * .04:.1f}-{r * .16:.1f}z"/>'
    place = lambda g: f'<g transform="translate({cx} {cy})">{g}</g>'
    far = 2 * math.hypot(w, h) / 200
    # The lamp wanders over the page, then is pulled back until it lights everything.
    stops = [(0, f"translate({path[0][0]}px,{path[0][1]}px) scale(0)")]
    for i, (x, y) in enumerate(path):
        stops.append((.6 + i * 1.5, f"translate({x}px,{y}px) scale(1)"))
    end = stops[-1][0]
    full = f"translate({w / 2:g}px,{h / 2:g}px) scale({far:.2f})"
    stops += [(end + 1.8, full), (T - 1.1, full), (T, f"translate({path[0][0]}px,{path[0][1]}px) scale(0)")]
    clock.move("lamp", *stops)
    clock.css += SPIN
    clock.show("dusk", (0, 1), (end + .6, .42), (T - 1.1, 1), fade=1)
    lamp = lambda fill: f'<circle class="lamp" r="200" fill="url(#{fill})" style="transform:{full}"/>'
    rng = random.Random(9)
    mask = f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">{lamp("hole")}</mask>'
    body = f'<g class="dusk" opacity=".42">{lamp("glow")}</g>' + place(dim + key(FAINT)) + panel(False) + zone(False)
    body += f'<g mask="url(#m)">{fibres(w, h, w * h // 14000, rng, clear)}{place(lit + key(LIME))}{panel(True)}{zone(True)}</g>'
    svg(OUT / name, w, h, "Sujay G, security and AI engineering student. A UV lamp sweeps over a dark document and its hidden marks light up.",
        body, clock.css, d1 + d2 + mask)


def mrz(x, y, size, field, lit):
    """One field and its check digit. Only light shows which digit is forged."""
    i = FIELDS.index(field)
    colour = (HOT if i == FORGED else LIME) if lit else SOFT
    out = OCR.text(field, x, y, size, PAPER if lit else SOFT) if lit or True else ""
    return out + OCR.text(str(DIGITS[i]), x + OCR.width(field, size), y, size, colour)


def heroes():
    def panel(lit):
        if lit:
            return CUT.text("Hold it up", 56, 340, 52, LIME) + CUT.text("to the light.", 56, 402, 52, LIME)
        return (CUT.text("Sujay G", 52, 164, 122, PAPER) + OCR.text("security + AI engineering student", 58, 226, 31, AQUA, fit=700)
                + CUT.text("Hold it up", 56, 340, 52, FAINT) + CUT.text("to the light.", 56, 402, 52, FAINT))

    def zone(lit):
        size = 1168 / OCR.width("<" * 44, 1)
        x, step = 56, 1168 / 4
        out = "" if lit else rect(0, 470, 1280, 130, DEEP)
        out += OCR.text(LINE1, x, 522, size, PAPER if lit else SOFT)
        return out + "".join(mrz(x + i * step, 572, size, f, lit) for i, f in enumerate(FIELDS))

    hero("hero.svg", 1280, 600, (1010, 236), 222, panel, zone,
         [(180, 120), (420, 370), (900, 160), (1120, 330), (760, 545), (260, 545)],
         [(20, 30, 710, 250), (20, 270, 510, 430), (0, 435, 1280, 600)])

    def panel_m(lit):
        if lit:
            return CUT.text("Hold it up", 44, 690, 56, LIME) + CUT.text("to the light.", 44, 758, 56, LIME)
        return (CUT.text("Sujay G", 40, 540, 118, PAPER) + OCR.text("security + AI engineering student", 46, 594, 31, AQUA, fit=640)
                + CUT.text("Hold it up", 44, 690, 56, FAINT) + CUT.text("to the light.", 44, 758, 56, FAINT))

    def zone_m(lit):
        size = 632 / OCR.width("<" * 22, 1)
        out = "" if lit else rect(0, 810, 720, 150, DEEP)
        return out + "".join(mrz(44 + i % 2 * 316, 870 + i // 2 * 58, size, f, lit) for i, f in enumerate(FIELDS))

    hero("hero-mobile.svg", 720, 960, (360, 220), 200, panel_m, zone_m,
         [(200, 120), (520, 300), (260, 500), (480, 720), (180, 890), (560, 890)],
         [(0, 410, 660, 625), (0, 620, 560, 790), (0, 775, 720, 960)])


# ------------------------------------------------------------ the projects
def watermark(seed, cx, cy, r, colour, opacity=.6):
    defs, body = rosette("w", seed, r, [colour], 1, "r")
    return defs, f'<g transform="translate({cx} {cy})" opacity="{opacity}">{body}</g>'


def verdict(big, small, colour, clock, t, cx=1112, size=92, y=178):
    clock.stamp("v", t)
    return (f'<g class="v">{NUM.text(big, cx, y, size, colour, "middle", fit=330)}'
            f'{OCR.text(small, cx, y + 50, 27, PAPER, "middle", fit=330)}</g>')


def guardgap():
    """The repo's demo: ten rules, removed in turn; its own tests notice one."""
    c, caught, write = Clock(16), 1, 8.2
    defs, body = watermark("guardgap", 1112, 170, 190, FAINT)
    d, seal = rosette("s", "guardgap", 38, ["currentColor"], 1.1)
    defs += d
    body += OCR.text("Remove a rule. Does a test fail?", 48, 62, 32, PAPER)
    xs = [84 + i * 88 for i in range(10)]
    for i, x in enumerate(xs):
        t = .8 + i * .66
        body += f'<g transform="translate({x} 160)" color="{FAINT}">{seal}</g>'
        if i != caught:
            body += f'<g class="g{i}" opacity="0"><circle cx="{x}" cy="160" r="37" fill="{NIGHT}" stroke="{HOT}" stroke-width="3" stroke-dasharray="7 6"/></g>'
            c.show(f"g{i}", (0, 0), (t, 1), (write + i * .2, 0))
        when = t if i == caught else write + i * .2
        colour = AQUA if i == caught else LIME
        c.stamp(f"k{i}", when)
        body += f'<g class="k{i}"><g transform="translate({x} 160)" color="{colour}">{seal}</g><circle cx="{x}" cy="160" r="17" fill="{NIGHT}"/>{tick(x, 161, 10, colour)}</g>'
    c.move("lamp", (0, "translateX(-140px)"), (.4, "translateX(0px)"), (7.2, "translateX(800px)"), (8, "translateX(1000px)"), (16, "translateX(1000px)"), ease="linear")
    c.show("lampo", (0, 1), (7.4, 0))
    body = f'<g class="lampo" opacity="0"><circle class="lamp" cx="84" cy="160" r="130" fill="url(#glow)"/></g>' + body
    x = 48
    for colour, label in ((AQUA, "your test"), (LIME, "written by guardgap")):
        body += f'<circle cx="{x + 10}" cy="268" r="10" fill="{colour}"/>' + OCR.text(label, x + 34, 278, 27, PAPER)
        x += 74 + OCR.width(label, 27)
    noticed = .8 + caught * .66 + .1
    for cls, label, colour, hidden in (("s0", "0/10", HOT, 1), ("s1", "1/10", HOT, 1), ("s2", "10/10", LIME, 0)):
        body += NUM.text(label, 1112, 180, 70, colour, "middle", f'class="{cls}"' + ' opacity="0"' * hidden)
    c.show("s0", (0, 1), (noticed, 0))
    c.show("s1", (0, 0), (noticed, 1), (write + 1.9, 0))
    c.show("s2", (0, 0), (write + 1.9, 1))
    body += OCR.text("rules tested", 1112, 232, 27, PAPER, "middle")
    svg(OUT / "guardgap.svg", W, H, "guardgap demo: ten rules are removed in turn. The tests notice one, so guardgap writes the other nine.", body, c.css + SPIN, defs)


def red_team():
    """Every command needs two stamps. The out-of-scope one never gets its second."""
    c = Clock(13)
    defs, body = watermark("red-teaming-framework", 1130, 170, 200, FAINT)
    for x, label in ((470, "scope policy"), (790, "your approval")):
        body += OCR.text(label, x + 110, 56, 27, SOFT, "middle")
    for i, (y, cmd, colour) in enumerate(((84, "nmap 10.0.0.5", LIME), (208, "nmap 172.16.9.9", HOT))):
        c.move(f"t{i}", (0, "translateX(-440px)"), (.4 + i * 3.6, "translateX(-440px)"), (1.2 + i * 3.6, "none"), (13, "none"))
        body += (f'<g class="t{i}">{rect(40, y, 390, 92, DEEP, f"""stroke="{SOFT}" stroke-width="2" """)}'
                 f'<path d="M58 {y + 14}v64" stroke="{colour}" stroke-width="5" stroke-dasharray="4 4"/>{OCR.text(cmd, 82, y + 57, 32, PAPER, fit=340)}</g>')
    c.stamp("a", 1.8)
    c.stamp("b", 3.1)
    c.stamp("n", 5.6)
    c.at("run", 3.6)
    c.at("no", 6.1)
    body += rubber("IN SCOPE", 580, 130, 34, LIME, "a") + rubber("APPROVED", 900, 130, 34, LIME, "b", 4)
    body += rubber("OUT OF SCOPE", 600, 254, 34, HOT, "n", -4)
    body += OCR.text("runs", 1150, 142, 36, LIME, "middle", 'class="run"') + OCR.text("never runs", 1150, 266, 36, HOT, "middle", 'class="no"')
    svg(OUT / "red-team.svg", W, H, "An in-scope command is stamped by the scope policy, then approved by a person, then runs. An out-of-scope command is refused.", body, c.css + SPIN, defs)


def isolate(points, target, rng, box):
    """Real isolation-tree cuts: random axis, random value, keep the target's side."""
    x0, y0, x1, y1 = box
    cuts, pts = [], points[:]
    while len(pts) > 1:
        ax = rng.randrange(2)
        lo, hi = min(q[ax] for q in pts), max(q[ax] for q in pts)
        v = rng.uniform(lo, hi)
        cuts.append((v, y0, v, y1) if ax == 0 else (x0, v, x1, v))
        low = target[ax] < v
        pts = [q for q in pts if (q[ax] < v) == low]
        if ax == 0:
            x0, x1 = (x0, v) if low else (v, x1)
        else:
            y0, y1 = (y0, v) if low else (v, y1)
    return cuts


def anomaly():
    """Cut at random and the odd one is alone first. Depths are averages over 500 trees."""
    rng, pts = random.Random(27), []
    while len(pts) < 170:
        x, y = rng.gauss(380, 120), rng.gauss(170, 54)
        if 30 < x < 740 and 24 < y < 316:
            pts.append((x, y))
    odd, normal = (850.0, 96.0), min(pts, key=lambda q: (q[0] - 380) ** 2 + (q[1] - 170) ** 2)
    pts.append(odd)
    box = (0, 0, 960, H)
    mean = lambda t: sum(len(isolate(pts, t, rng, box)) for _ in range(500)) / 500
    a, b = mean(odd), mean(normal)
    print(f"  mean cuts: outlier {a:.1f}, normal {b:.1f}")

    def pick(t, n, room):
        while True:
            cuts = isolate(pts, t, rng, box)
            if len(cuts) == n and all((abs(p - t[0]) if p == r else abs(q - t[1])) > room for p, q, r, s in cuts):
                return cuts

    few, many, c = pick(odd, round(a), 34), pick(normal, round(b), 0), Clock(15)
    body = ""
    for cuts, colour, width, start, gap, tag in ((many, "#5B45B8", 2, 4.2, .3, "n"), (few, AQUA, 3.5, 1, .55, "o")):
        for i, (p, q, r, s) in enumerate(cuts):
            c.draw(f"{tag}{i}", start + i * gap, .4)
            body += f'<path d="M{p:.1f} {q:.1f}L{r:.1f} {s:.1f}" pathLength="1" stroke-dasharray="1" stroke="{colour}" stroke-width="{width}" class="{tag}{i}"/>'
    body += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{SOFT}"/>' for x, y in pts if (x, y) not in (odd, normal))
    body += f'<circle cx="{normal[0]:.1f}" cy="{normal[1]:.1f}" r="10" fill="{LIME}"/>'
    c.at("hit", 1 + len(few) * .55)
    body += f'<circle cx="{odd[0]}" cy="{odd[1]}" r="11" fill="{PAPER}"/>'
    body += f'<g class="hit"><circle cx="{odd[0]}" cy="{odd[1]}" r="90" fill="url(#glow)"/><circle cx="{odd[0]}" cy="{odd[1]}" r="22" fill="none" stroke="{HOT}" stroke-width="3"/><circle cx="{odd[0]}" cy="{odd[1]}" r="11" fill="{HOT}"/></g>'
    body += rect(960, 0, 320, H, DEEP)
    for y, n, label, colour in ((130, len(few), "odd one out", HOT), (270, len(many), "normal traffic", LIME)):
        body += NUM.text(str(n), 996, y, 84, colour) + OCR.text("cuts", 996 + NUM.width(str(n), 84) + 18, y, 30, PAPER) + OCR.text(label, 998, y + 40, 27, SOFT, fit=270)
    svg(OUT / "anomaly.svg", W, H, f"Isolation Forest: random cuts isolate the outlier in {len(few)} steps and a normal point in {len(many)}.", body, c.css)


def cyberguard():
    """Weights and verdict are the scanner's real output for this URL."""
    url, c = "http://secure@paypa1.example/login.php", Clock(14)
    size = 880 / OCR.width(url, 1)
    cw = OCR.width("0", size)
    defs, body = watermark("cyberguard-url-scanner", 1112, 170, 200, FAINT)
    c.move("lamp", (0, "translateX(-200px)"), (1, "translateX(0px)"), (5.2, "translateX(860px)"), (6.4, "translateX(1200px)"), (14, "translateX(1200px)"), ease="linear")
    body += '<circle class="lamp" cx="60" cy="118" r="150" fill="url(#glow)" style="transform:translateX(1052px)"/>'
    body += OCR.text(url, 48, 130, size, PAPER)
    for i, (part, points, why, lx) in enumerate((("secure@", "+25", "login in host", 48), ("paypa1", "+58", "posing as paypal", 366), ("login", "+18", "bait word", 712))):
        a, w = 48 + url.index(part) * cw, len(part) * cw - 3
        c.at(f"u{i}", 1 + (a + w / 2 - 60) / 860 * 4.2)
        body += (f'<g class="u{i}">{rect(a + 1, 92, w - 2, 52, HOT)}{OCR.text(part, a, 130, size, NIGHT)}'
                 f'<path d="M{a + w / 2:.1f} 144V176H{lx + 30}V196" fill="none" stroke="{HOT}" stroke-width="3"/>'
                 f'{NUM.text(points, lx, 246, 48, HOT)}{OCR.text(why, lx, 288, 26, PAPER)}</g>')
    body += verdict("100", "likely malicious", HOT, c, 6)
    svg(OUT / "cyberguard.svg", W, H, "CyberGuard scores a fake PayPal URL 100: login in host +25, lookalike brand +58, bait word +18, capped at 100.", body, c.css + SPIN, defs)


QR_TEXT = "upi://pay?pa=refund.desk@example&pn=HDFC%20Bank&tn=Receive%20refund"


def qr_trust():
    """A real code holding QR_TEXT; the findings are what qr-trust prints for it."""
    import segno
    rows = [list(r) for r in segno.make(QR_TEXT, error="m", micro=False, boost_error=False).matrix]
    n, c = len(rows), Clock(13)
    s = 284 / (n + 6)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, r in enumerate(rows) for x, v in enumerate(r) if v)
    defs, body = watermark("qr-trust", 1130, 170, 200, FAINT)
    defs += '<clipPath id="q"><rect x="28" y="28" width="284" height="284"/></clipPath>'
    body += rect(28, 28, 284, 284, PAPER) + f'<path transform="translate({28 + 3 * s:.2f} {28 + 3 * s:.2f}) scale({s:.4f})" fill="{NIGHT}" d="{d}"/>'
    c.move("beam", (0, "translateY(-60px)"), (.5, "translateY(-60px)"), (3.4, "translateY(330px)"), (13, "translateY(330px)"), ease="linear")
    body += f'<g clip-path="url(#q)"><g class="beam" style="transform:translateY(330px)">{rect(28, -10, 284, 50, LAMP, """opacity=".45" """)}{rect(28, 38, 284, 5, LIME)}</g></g>'
    lines = (("It says", "HDFC Bank", LIME), ("It pays", "refund.desk@example", HOT), ("It says", "Receive refund", LIME), ("Truth", "you can only send", HOT))
    for i, (k, v, colour) in enumerate(lines):
        y = 82 + i * 64
        c.at(f"l{i}", 1.4 + i * 1.1)
        body += f'<g class="l{i}">{OCR.text(k, 356, y, 28, SOFT)}{OCR.text(v, 500, y, 32, colour, fit=420)}</g>'
    c.stamp("v", 6.2)
    body += rubber("DANGEROUS", 1112, 170, 40, HOT, "v", -8)
    svg(OUT / "qr-trust.svg", W, H, "qr-trust reads a QR code that claims to be an HDFC Bank refund. It pays a different ID, and scanning only sends money. Verdict: dangerous.", body, c.css + SPIN, defs)


def promptops():
    """The repo's demo: the accepted prompt passes 30 cases, the candidate breaks two."""
    broken, c = {15: "medical claim", 20: "unapproved promise"}, Clock(14)
    defs, body = watermark("promptops", 1112, 170, 200, FAINT)
    for row, (y, label) in enumerate(((92, "accepted"), (188, "candidate"))):
        body += OCR.text(label, 48, y + 10, 30, PAPER)
        for i in range(30):
            x, bad = 262 + i * 23.4, row == 1 and i in broken
            t = .5 + row * 2.2 + i * .06
            c.show(f"d{row}x{i}", (0, 0), (t, 1), fade=.1)
            body += f'<circle cx="{x:.1f}" cy="{y}" r="8" fill="none" stroke="{FAINT}" stroke-width="2"/>'
            if bad:
                body += f'<g class="d1x{i}">{rect(x - 11, y - 28, 22, 56, HOT)}</g>'
            else:
                body += f'<g class="d{row}x{i}"><circle cx="{x:.1f}" cy="{y}" r="9" fill="{LIME if row else AQUA}"/></g>'
    c.at("why", 5)
    for (i, why), anchor in zip(broken.items(), ("end", "start")):
        x = 262 + i * 23.4
        body += f'<g class="why"><path d="M{x:.1f} 216V246" stroke="{HOT}" stroke-width="3"/>{OCR.text(why, x + (8 if anchor == "end" else -8), 280, 27, HOT, anchor)}</g>'
    body += verdict("28/30", "change rejected", HOT, c, 5.6, size=66)
    svg(OUT / "promptops.svg", W, H, "PromptOps demo: the accepted prompt passes 30 of 30 cases, the candidate 28 of 30, so the change is rejected.", body, c.css + SPIN, defs)


def internship():
    """Four tools. The hashes and the ciphertext are computed, not made up."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    c, body = Clock(12), ""
    for i, label in enumerate(("File integrity", "Web scanner", "Port scanner", "Encryption")):
        body += rect(i * 320, 0, 320, H, DEEP if i % 2 else NIGHT) + OCR.text(label, i * 320 + 36, 58, 29, PAPER, fit=270)
    # One changed character changes the whole fingerprint.
    for r, (text, y) in enumerate((("pay 100", 114), ("pay 900", 226))):
        digest = hashlib.sha256(text.encode()).hexdigest()[:20]
        body += f'<g class="h{r}">' + OCR.text(text, 36, y, 27, HOT if r else LIME)
        body += OCR.text(digest[:10], 36, y + 34, 27, HOT if r else SOFT) + OCR.text(digest[10:], 36, y + 66, 27, HOT if r else SOFT) + "</g>"
        c.at(f"h{r}", .5 + r * 1.6)
    # Headers this scanner looks for.
    for r, (header, ok) in enumerate((("HSTS", True), ("X-Frame", True), ("CSP", False), ("nosniff", False))):
        y = 118 + r * 52
        body += OCR.text(header, 356, y, 29, PAPER) + f'<g class="x{r}">{(tick if ok else cross)(580, y - 9, 11, LIME if ok else HOT)}</g>'
        c.at(f"x{r}", 1 + r * .7)
    cx, cy = 800, 200
    body += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{FAINT}" stroke-width="2"/>' for r in (40, 75, 110))
    c.css += "@keyframes sweep{to{transform:rotate(360deg)}}.sweep{animation:sweep 4s linear infinite}"
    body += (f'<g transform="translate({cx} {cy})"><g class="sweep"><path d="M0 0L110 0A110 110 0 0 0 {110 * math.cos(-.7):.1f} {110 * math.sin(-.7):.1f}z" fill="{LIME}" opacity=".28"/>'
             f'<path d="M0 0H110" stroke="{LIME}" stroke-width="3"/></g></g>')
    for port, dx, dy in (("22", -62, -34), ("80", 46, -52), ("443", 14, 66)):
        body += f'<circle cx="{cx + dx}" cy="{cy + dy}" r="7" fill="{HOT}"/>' + OCR.text(port, cx + dx + 13, cy + dy + 9, 25, PAPER)
    secret = AESGCM(bytes(range(32))).encrypt(bytes(12), b"MEET AT 9", None).hex()
    body += OCR.text("MEET AT 9", 996, 128, 32, LIME) + f'<path d="M1010 150V186m-10-12l10 12l10-12" fill="none" stroke="{AQUA}" stroke-width="4"/>'
    body += OCR.text("AES-256", 1040, 180, 26, AQUA)
    for r in range(3):
        body += f'<g class="e{r}">{OCR.text(secret[r * 14:r * 14 + 14], 996, 228 + r * 36, 27, SOFT)}</g>'
        c.at(f"e{r}", 1.4 + r * .5)
    svg(OUT / "internship.svg", W, H, "Four tools: a file integrity checker, a web scanner, a port scanner and an encryption tool.", body, c.css)


def chess():
    """Morphy's Opera Game, 1858: the last three moves, from examples/opera-game.pgn."""
    before, c, s = "4kb1r/p2n1ppp/4q3/4p1B1/4P3/1Q6/PPP2PPP/2KR4", Clock(13), H / 8
    moves = (("b3", "b8", "Qb8+", 1.4), ("d7", "b8", "Nxb8", 3.4), ("d1", "d8", "Rd8#", 5.6))
    xy = lambda sq: ((ord(sq[0]) - 97) * s, (8 - int(sq[1])) * s)
    body = rect(0, 0, H, H, DEEP)
    body += f'<path fill="#33217A" d="{"".join(f"M{f * s:g} {r * s:g}h{s:g}v{s:g}h-{s:g}z" for f in range(8) for r in range(8) if (f + r) % 2)}"/>'
    for sq in ("d1", "d8"):
        x, y = xy(sq)
        body += rect(x, y, s, s, LAMP, 'class="mate"')
    kx, ky = xy("e8")
    body += rect(kx, ky, s, s, HOT, 'class="mate"')
    c.at("mate", 6.1)
    glyph = dict(k="♚", q="♛", r="♜", b="♝", n="♞", p="♟")
    pieces = ""
    for r, row in enumerate(before.split("/")):
        f = 0
        for ch in row:
            if ch.isdigit():
                f += int(ch)
                continue
            sq = f"{chr(97 + f)}{8 - r}"
            art = SYM.text(glyph[ch.lower()], f * s + s / 2, r * s + s * .86, s * .98, PAPER if ch.isupper() else AQUA, "middle",
                           f'stroke="{NIGHT}" stroke-width="3" paint-order="stroke" stroke-linejoin="round"')
            for a, b, _, t in moves:
                if a == sq:
                    (ax, ay), (bx, by) = xy(a), xy(b)
                    go = f"translate({bx - ax:g}px,{by - ay:g}px)"
                    c.move(f"m{a}", (0, "none"), (t, "none"), (t + .6, go), (13, go))
                    art = f'<g class="m{a}" style="transform:{go}">{art}</g>'
            if sq == "b3":      # the queen is taken on b8
                c.show("gone", (0, 1), (3.9, 0))
                art = f'<g class="gone" opacity="0">{art}</g>'
            pieces += art
            f += 1
    defs, mark = watermark("chess-line-interface", 1050, 170, 200, FAINT)
    body = mark + body + pieces + OCR.text("The Opera Game, Paris 1858", 392, 66, 30, SOFT)
    for i, (_, _, san, t) in enumerate(moves):
        y = 136 + i * 62
        colour = LIME if i == 2 else PAPER
        c.at(f"s{i}", t - .3)
        body += OCR.text(">", 392, y, 40, SOFT) + OCR.text(san, 436, y, 40, colour, extra=f'class="s{i}"')
    body += verdict("Mate", "in your terminal", LIME, c, 6.5, cx=1050, size=96, y=196)
    svg(OUT / "chess.svg", W, H, "The Opera Game played by typed moves: queen b8 check, knight takes b8, rook d8 mate.", body, c.css + SPIN, defs)


def cricket():
    """A gold-slab player goes to auction. The bids are an example, not game data."""
    c = Clock(13)
    d, art = rosette("g", "cricket-squad-architect", 118, [LIME, HOT, LIME], 1.2, "r")
    body = f'<g transform="translate(640 160)">{art}<circle r="52" fill="{NIGHT}"/></g>'
    # A bat and ball in the middle of the seal.
    body += (f'<g transform="translate(634 160) rotate(38)"><rect x="-10" y="-14" width="20" height="50" rx="6" fill="{PAPER}"/>{rect(-4, -42, 8, 30, SOFT)}</g>'
             f'<circle cx="668" cy="140" r="9" fill="{HOT}"/>')
    body += OCR.text("gold slab", 640, 318, 28, LIME, "middle")
    bids = [(0, 10), (1, 14), (0, 18), (1, 22), (0, 26)]
    for side, (x, name) in enumerate(((210, "Team A"), (1070, "Team B"))):
        body += OCR.text(name, x, 72, 32, PAPER, "middle")
        mine = [(i, b) for i, (who, b) in enumerate(bids) if who == side]
        for k, (i, b) in enumerate(mine):
            t, last = .8 + i * 1.05, k == len(mine) - 1
            c.show(f"b{i}", (0, 0), (t, 1), *([] if last else [(.8 + (i + 2) * 1.05, 0)]))
            body += NUM.text(str(b), x, 206, 124, LIME if side == 0 else AQUA, "middle", f'class="b{i}"' + ("" if last else ' opacity="0"'))
        c.draw(f"p{side}", .8, 5)
        body += f'<path d="M{x + (110 if side == 0 else -110)} 160H{640 - 130 if side == 0 else 640 + 130}" stroke="{FAINT}" stroke-width="3" stroke-dasharray="6 8"/>'
    c.stamp("sold", 6.6)
    body += rubber("SOLD", 210, 268, 40, LIME, "sold", -6)
    c.at("out", 6.6)
    body += OCR.text("outbid", 1070, 280, 30, HOT, "middle", 'class="out"')
    svg(OUT / "cricket.svg", W, H, "Two teams bid in turn for a gold-slab player. Team A wins.", body, c.css + SPIN, d)


def placements():
    """guessinggame.py: a number from 0 to 10, three tries, no hints."""
    c, tries, defs = Clock(11), ((4, 1), (8, 2.6), (6, 4.2)), ""
    body = OCR.text("Guess a number", 48, 66, 32, PAPER) + OCR.text("0 to 10, three tries", 48, 306, 28, SOFT)
    for n in range(11):
        body += f'<circle cx="{92 + n * 84}" cy="178" r="33" fill="{DEEP}" stroke="{FAINT}" stroke-width="2"/>' + OCR.text(str(n), 92 + n * 84, 190, 32, SOFT, "middle")
    for n, t in tries:
        x, win = 92 + n * 84, n == 6
        c.stamp(f"t{n}", t)
        body += (f'<g class="t{n}"><circle cx="{x}" cy="178" r="70" fill="url(#glow)"/><circle cx="{x}" cy="178" r="33" fill="{LIME if win else HOT}"/>'
                 f'{OCR.text(str(n), x, 190, 32, NIGHT, "middle")}</g>')
    d, mark = watermark("Programming-for-Placements", 1140, 170, 170, FAINT)
    c.stamp("v", 4.8)
    svg(OUT / "placements.svg", W, H, "A guessing game: 4 and 8 are wrong, 6 is correct on the third try.",
        mark + body + rubber("Correct!", 1140, 172, 34, LIME, "v", -6), c.css + SPIN, defs + d)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for draw in (heroes, guardgap, red_team, anomaly, cyberguard, qr_trust, promptops, internship, chess, cricket, placements):
        draw()
