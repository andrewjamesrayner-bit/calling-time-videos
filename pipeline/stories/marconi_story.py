# word fixups
_m = {"Marconey.": "Marconi.", "Marcony.": "Marconi.", "Marconi": "Marconi", "bard.": "barred.", "GEC.": "GEC.", "pay-off?": "payoff?"}
_o = []
for _w in WORDS:
    _w = list(_w); _w[0] = _m.get(_w[0], _w[0]).replace("\"", ""); _o.append(_w)
WORDS[:] = _o

_o2 = []
for _w in WORDS:
    if _o2 and re.match(r'^[.,]\d', _w[0]): _o2[-1][0] += _w[0]; _o2[-1][2] = _w[2]
    elif _o2 and _w[0] == ".com,": _o2[-1][0] += _w[0]; _o2[-1][2] = _w[2]
    else: _o2.append(_w)
WORDS[:] = _o2

# ================= Marconi story =================
NAVY = (0.10, 0.18, 0.38)

def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "BRITISH GIANT. 3 YEARS.", W / 2, 215, 44, INK)
    sp_ = 22
    tot = tw(c, "£35BN", 76) + tw(c, "→ £16M", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£35BN", x, 298, 76, GREEN, align="left"); x += tw(c, "£35BN", 76) + sp_
    text(c, "→ £16M", x, 298, 76, RED, align="left")

HL0 = {"barred", "oi", "internet!", "ended", "halved", "sacked", "sell", "boring"}
GOLDW0 = {"thirty-five", "billion", "pounds", "pounds.", "sixteen", "million", "three", "years", "years.", "nineteen", "ninety-six", "twelve",
          "fifty", "two", "thousand", "one", "ten", "four", "half", "percent", "hundred"}
HL = {h.strip(".!") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 15
SPIT_LI, SPIT_WORD, SPIT_BADGE = 10, "300", "A £300K PAYOFF?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 13, "sell", "DON'T BUY AT THE TOP"
LABELS = {"smug": "POSH", "facepalm": "OH NO", "wince": "OOF", "jaw": "BLIMEY"}
PUNCHW = [(0, "million"), (1, "cash"), (2, "internet"), (5, "loved"), (6, "shopping"), (7, "halved"), (8, "sacked"), (9, "half")]

SPEC = [
    ("hook", 0, None), ("gec", 1, None), ("simpson", 2, None), ("rename", 3, None),
    ("spree", 4, None), ("peak", 5, None), ("boomend", 6, None), ("warning", 7, None), ("sacked", 8, None),
    ("debt", 9, None), ("spit", 10, "300"), ("pension", 11, None), ("fair", 12, None),
    ("moral", 13, None), ("bell", 14, None), ("cheeky", 15, None),
]

def reactions():
    return [
        (W_(5, "loved") + 0.1, W_(5, "loved") + 1.1, "smug", 895, 560),
        (W_(7, "halved") + 0.1, W_(7, "halved") + 1.1, "jaw", 170, 560),
        (W_(9, "1%") + 0.05, W_(9, "1%") + 1.1, "facepalm", 895, 560),
    ]

def chart(c, x, y, w, h, pts, col, label=""):
    rrect(c, x - w / 2, y - h / 2, w, h, 16, fill=WHITE, stroke=INK, lw=8)
    if len(pts) > 1:
        line(c, [(x - w / 2 + 40 + px * (w - 80), y + h / 2 - 40 - py * (h - 80)) for px, py in pts], 10, col)
    if label: text(c, label, x, y - h / 2 + 50, 36, INK)

def bag(c, x, y, s=1.0, lab=""):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -60, 140, 130, 10, fill=GOLD, stroke=INK, lw=7)
    c.save(); setc(c, INK); c.set_line_width(7); c.arc(0, -60, 40, math.pi, 2 * math.pi); c.stroke(); c.restore()
    if lab: text(c, lab, 0, 8, 26, INK)
    c.restore()

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        # action hook: a giant share-price line rockets up then nosedives through the floor
        k = clamp(t / 1.6)
        pts = []
        for j in range(int(40 * k) + 1):
            u = j / 40
            pts.append((u, 0.9 * math.sin(min(u, 0.55) / 0.55 * math.pi / 2) if u < 0.55 else max(-0.05, 0.9 - (u - 0.55) * 2.3)))
        chart(c, 540, 680, 820, 560, pts, RED if k > 0.55 else GREEN, "MARCONI SHARES")
        man(c, 900, hip(0.65), 0.65, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="scream" if k > 0.6 else "grin", brow="worried" if k > 0.6 else "raised")
        if k > 0.6: hitshake(tm, s0 + 1.0, 22)
        tg = W_(0, "million") - s0
        if t > tg: stamp(c, "£35BN → £16M", W / 2, 1450, clamp((t - tg) / 0.18), size=90)
    elif name == "gec":
        floor(c)
        building(c, 320, GROUND, 480, 540, "GEC", sign=NAVY)
        tb = W_(1, "boring") - s0
        badge(c, 320, 470, "DEFENCE + ELECTRONICS", ph(t, W_(1, "defence") - s0, 0.25), size=36)
        tc = W_(1, "cash") - s0
        if t > tc:
            for j in range(3): bag(c, 760 + (j % 2) * 120, 1040 - (j // 2) * 120 - 20 * j, 1.1, "£")
            badge(c, W / 2, 1500, "BORING... BUT LOADED", ph(t, tc, 0.25), fill=GOLD, size=60)
        else:
            man(c, 800, hip(0.8), 0.8, P(ra=(-30, -20), la=(30, 20)), mouth="flat", eyes="half", brow="neutral")
            if t > tb: text(c, "zzz", 860, 560, 60, GREY)
    elif name == "simpson":
        floor(c)
        badge(c, 230, 420, "1996", ph(t, 0.05, 0.25), size=60)
        man(c, 420, hip(0.9), 0.9, P(ra=(-150, -100), la=(40, 20)), outfit="tycoon", mouth="grin", brow="raised")
        badge(c, 420, 560, "LORD SIMPSON", ph(t, W_(2, "Simpson") - s0, 0.25), fill=WHITE, size=44)
        ti = W_(2, "internet") - s0
        if t > ti:
            rrect(c, 640, 560, 340, 260, 16, fill=INK, stroke=INK, lw=8)
            rrect(c, 656, 576, 308, 228, 8, fill=(0.85, 0.90, 0.98))
            text(c, "WWW", 810, 700, 70, BLUE)
            burst(c, 810, 690, 210, clamp((t - ti) / 0.4))
            badge(c, W / 2, 1500, "TELECOMS!", ph(t, ti, 0.25), fill=GOLD, size=84); hitshake(tm, s0 + ti + 0.1, 14)
    elif name == "rename":
        floor(c)
        ts = W_(3, "defence") - s0
        k = ease(clamp((t - ts) / 0.8))
        building(c, 320, GROUND, 460, 520, "MARCONI" if t > W_(3, "renamed") - s0 else "GEC", sign=NAVY)
        # defence business wheeled away
        rrect(c, lerp(620, 1100, k), 900, 260, 160, 12, fill=(0.35, 0.40, 0.30), stroke=INK, lw=8)
        text(c, "DEFENCE", lerp(750, 1230, k), 990, 36, WHITE)
        tr = W_(3, "renamed") - s0
        if t > tr: badge(c, W / 2, 1500, "NEW NAME: MARCONI", ph(t, tr, 0.25), fill=GOLD, size=66)
        else: badge(c, W / 2, 1500, "SOLD", ph(t, ts, 0.25), fill=RED, col=WHITE, size=80)
    elif name == "spree":
        floor(c)
        k = ease(clamp(t / 1.2))
        man(c, lerp(200, 520, k), hip(0.75), 0.75, walkpose(t, 12, 24), outfit="tycoon", mouth="grin", brow="raised")
        tr = W_(4, "borrowed") - s0
        if t > tr: badge(c, 250, 470, "BORROWED", ph(t, tr, 0.25), fill=RED, col=WHITE, size=50)
        tsp = W_(4, "shopping") - s0
        if t > tsp:
            for j in range(4):
                kk = clamp((t - tsp - j * 0.2) / 0.3)
                if kk > 0: bag(c, 620 + (j % 2) * 170, 900 - (j // 2) * 170, 1.1 * pop(kk), "TELCO")
            badge(c, W / 2, 1500, "SHOPPING SPREE", ph(t, tsp, 0.25), fill=GOLD, size=70)
    elif name == "peak":
        floor(c)
        text(c, f"£{12.5 * ease(clamp(t / 0.8)):.2f}", W / 2 - 60, 620, 135, GREEN, stroke=INK, sw=12)
        badge(c, W / 2, 760, "PER SHARE", ph(t, 0.1, 0.25), fill=WHITE, size=50)
        tl = W_(5, "loved") - s0
        if t > tl:
            for j in range(3):
                man(c, 250 + j * 290, hip(0.55), 0.55, P(la=(155, 125), ra=(-155, -125)), outfit="tycoon", mouth="grin", brow="raised")
            badge(c, W / 2, 1500, "THE CITY LOVED IT", ph(t, tl, 0.25), fill=GOLD, size=60)
    elif name == "boomend":
        floor(c)
        te = W_(6, "ended") - s0
        circle(c, 540, 650, 220 * (1 if t < te else max(0.01, 1 - (t - te) / 0.2)), fill=(0.75, 0.88, 0.98), stroke=INK, w=8)
        if t < te: text(c, "TELECOMS BOOM", 540, 660, 46, INK)
        else:
            burst(c, 540, 650, 300, clamp((t - te) / 0.3), col=RED); hitshake(tm, s0 + te + 0.05, 20)
            stamp(c, "POP!", 540, 650, clamp((t - te) / 0.18), size=130)
        tsh = W_(6, "shopping") - s0
        if t > tsh:
            man(c, 870, hip(0.7), 0.7, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="o", brow="worried")
            bag(c, 760, 1060, 0.9, "TELCO"); bag(c, 980, 1060, 0.9, "TELCO")
            badge(c, W / 2, 1500, "JUST BOUGHT IT ALL", ph(t, tsh, 0.25), fill=RED, col=WHITE, size=58)
    elif name == "warning":
        floor(c)
        badge(c, 260, 420, "JULY 2001", ph(t, 0.05, 0.25), size=54)
        tw_ = W_(7, "warning") - s0
        if t > tw_:
            poly(c, [(540, 480), (720, 800), (360, 800)], fill=GOLD, stroke=INK, lw=10); text(c, "!", 540, 730, 160, INK)
        th = W_(7, "halved") - s0
        if t > th:
            c.save(); c.translate(0, 120 * ease(clamp((t - th) / 0.3)))
            rrect(c, 380, 880, 140, 160, 10, fill=GREEN, stroke=INK, lw=8)
            rrect(c, 560, 960, 140, 80, 10, fill=RED, stroke=INK, lw=8); c.restore()
            stamp(c, "HALVED", W / 2, 1450, clamp((t - th) / 0.18), size=100); hitshake(tm, s0 + th + 0.1, 20)
    elif name == "sacked":
        floor(c)
        counter(c, W / 2, 560, "", 10000 * clamp(t / 1.0), "", 1.0, size=150, col=RED)
        badge(c, W / 2, 700, "JOBS GONE IN 2001", ph(t, 0.2, 0.25), fill=WHITE, size=50)
        for j in range(6):
            man(c, 130 + j * 165, hip(0.5), 0.5, walkpose(t + j, 14, 20), outfit="worker", mouth="frown", brow="worried")
    elif name == "debt":
        floor(c)
        counter(c, W / 2, 560, "£", 4 * clamp(t / 0.8), "BN DEBT", 1.0, size=120, col=RED)
        th = W_(9, "half") - s0
        if t > th:
            circle(c, 540, 900, 200, fill=(0.85, 0.85, 0.85), stroke=INK, w=8)
            c.save(); setc(c, GOLD); c.move_to(540, 900); c.arc(540, 900, 200, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.012); c.close_path(); c.fill(); c.restore()
            badge(c, 820, 760, "YOU", ph(t, th, 0.25), fill=GOLD, size=40)
            badge(c, W / 2, 1500, "SHAREHOLDERS: 0.5%", ph(t, th, 0.25), fill=RED, col=WHITE, size=62)
    elif name == "pension":
        floor(c)
        man(c, 330, hip(0.85), 0.85, walkpose(t, 10, 18), outfit="tycoon", mouth="smirk", brow="raised")
        jar(c, 760, GROUND, clamp(t / 1.0), label="RETIREMENT", col=GOLD)
        tm_ = W_(11, "million") - s0
        if t > tm_: badge(c, W / 2, 1500, "+ £2.5M BENEFITS", ph(t, tm_, 0.25), fill=GOLD, size=70)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        man(c, 260, hip(0.8), 0.8, P(ra=(-120, -60), la=(40, 20)), mouth="talk", talk=(t * 6) % 1, brow="neutral")
        tc = W_(12, "crashed") - s0
        if t > tc - 0.3: badge(c, 640, 700, "WHOLE MARKET CRASHED", ph(t, tc - 0.3, 0.25), fill=RED, col=WHITE, size=38)
        tg = W_(12, "pretty") - s0
        if t > tg:
            man(c, 800, hip(0.75), 0.75, P(ra=(-150, -110), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
            badge(c, W / 2, 1500, "BIG INVESTORS: \"PRETTY GOOD\"", ph(t, tg, 0.25), fill=GREEN, col=WHITE, size=44)
