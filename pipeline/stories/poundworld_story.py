# word fixups
_m = {"bard.": "barred.", "off": "up", "Turn": "Turned", "down!": "down.", "waned": "blamed", "wheat": "weak", "your": "you're"}
_o = []
for _w in WORDS:
    _w = list(_w); _w[0] = _m.get(_w[0], _w[0]).replace("\"", "")
    if _o and (re.match(r'^[.,]\d', _w[0]) or _w[0] == '&M' or (_o[-1][0] == 'Pound' and _w[0].startswith('World'))):
        _o[-1][0] += _w[0].replace('World', 'world'); _o[-1][2] = _w[2]; continue
    _o.append(_w)
WORDS[:] = _o

# ================= POUNDWORLD story =================
PGREEN = (0.15, 0.55, 0.30)

def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "THE £1 SHOP THAT LOST", W / 2, 215, 52, INK)
    sp_ = 22
    tot = tw(c, "£226M", 76) + tw(c, "SHORT", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£226M", x, 298, 76, RED, align="left"); x += tw(c, "£226M", 76) + sp_
    text(c, "SHORT", x, 298, 76, INK, align="left")

HL0 = {"barred", "oi", "lost", "poundworld", "again", "administration", "down", "gone", "brexit", "take"}
GOLDW0 = {"two", "hundred", "twenty-six", "million", "pounds", "pound", "nineteen", "seventy-four", "twenty", "fifteen", "fifty",
          "eighteen", "thirty-five", "eighty", "five", "thousand", "£1", "£150", "£226", "335", "180", "5,000", "1974", "2015", "2018"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 14
SPIT_LI, SPIT_WORD, SPIT_BADGE = 4, "Called", "MORE THAN £1?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 12, "keep", "DO WHAT IT SAYS ON THE SIGN"
LABELS = {"smug": "KERCHING", "facepalm": "OH NO", "wince": "OOF", "jaw": "BLIMEY"}
PUNCHW = [(0, "Lost"), (3, "more"), (6, "again"), (7, "administration"), (8, "Turned"), (9, "gone"), (10, "couldn")]

SPEC = [
    ("hook", 0, None), ("founder", 1, None), ("buyout", 2, None), ("idea", 3, None), ("spit", 4, "Called"),
    ("rivals", 5, None), ("weak", 6, None), ("admin", 7, None), ("buyback", 8, None), ("shut", 9, None),
    ("quote", 10, None), ("fair", 11, None), ("moral", 12, None), ("bell", 13, None), ("cheeky", 14, None),
]

def reactions():
    return [
        (W_(3, "more") + 0.1, W_(3, "more") + 1.1, "facepalm", 895, 560),
        (W_(8, "Turned") + 0.05, W_(8, "Turned") + 1.1, "wince", 170, 560),
        (W_(9, "gone") + 0.05, W_(9, "gone") + 1.1, "jaw", 895, 560),
    ]

def pricetag(c, x, y, s, label, col=GOLD, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-110, -60), (70, -60), (120, 0), (70, 60), (-110, 60)], fill=col, stroke=INK, lw=7)
    circle(c, 75, 0, 12, fill=WHITE, stroke=INK, w=5)
    text(c, label, -20, 22, 64, INK)
    c.restore()

def shopfront(c, x, base, name="POUNDWORLD", k=0.0, t=0, shut=False):
    building(c, x, base, 600, 460, name, sign=PGREEN, k=k, t=t)
    if shut:
        for j in range(6):
            line(c, [(x - 250, base - 300 + j * 45), (x + 250, base - 300 + j * 45)], 10, GREY)

def stall(c, x, base):
    rrect(c, x - 220, base - 200, 440, 30, 6, fill=(0.6, 0.4, 0.2), stroke=INK, lw=6)
    line(c, [(x - 200, base - 170), (x - 200, base)], 10, INK); line(c, [(x + 200, base - 170), (x + 200, base)], 10, INK)
    for j in range(5):
        poly(c, [(x - 240 + j * 96, base - 420), (x - 144 + j * 96, base - 420), (x - 144 + j * 96, base - 360), (x - 192 + j * 96, base - 330), (x - 240 + j * 96, base - 360)],
             fill=[RED, WHITE][j % 2], stroke=INK, lw=5)
    line(c, [(x - 220, base - 420), (x - 220, base - 200)], 8, INK); line(c, [(x + 220, base - 420), (x + 220, base - 200)], 8, INK)

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        k = clamp(t / 0.25)
        counter(c, W / 2, lerp(200, 560, ease(k)), "£", int(226 * clamp(t / 1.3)), "M", 1.0, size=170, col=RED)
        if k >= 1: hitshake(tm, s0 + 0.25, 22)
        for j in range(9):
            coin(c, 120 + j * 110, 650 + ((t * 900 + j * 160) % 500), 36, spin=t * 8 + j)
        man(c, 540, hip(0.9), 0.9, P(la=(155, 125), ra=(-155, -125)), mouth="scream", brow="worried", eyes="wide")
        tl = W_(0, "Lost") - s0
        if t > tl: stamp(c, "LOST", W / 2, 1450, clamp((t - tl) / 0.18), size=120)
    elif name == "founder":
        floor(c)
        stall(c, 620, GROUND)
        man(c, 300, hip(0.95), 0.95, P(ra=(-150, -110), la=(30, 20)), outfit="worker", mouth="grin", brow="raised")
        for j in range(3): pricetag(c, 520 + j * 110, 860, 0.45, "£1", rot=0.1 * math.sin(t * 4 + j))
        badge(c, W / 2, 470, "YORKSHIRE, 1974", ph(t, 0.05, 0.25), size=60)
        tm_ = W_(1, "market") - s0
        if t > tm_: badge(c, W / 2, 1500, "MARKET STALL BEGINNINGS", ph(t, tm_, 0.25), fill=GREEN, col=WHITE, size=56)
    elif name == "buyout":
        floor(c)
        badge(c, 230, 470, "2015", ph(t, 0.05, 0.25), size=60)
        counter(c, W / 2, 640, "£", int(150 * clamp((t - 0.3) / 1.0)), "M", 1.0, size=160, col=GREEN)
        man(c, 300, hip(0.85), 0.85, P(ra=(-60, -30), la=(150, 60)), outfit="tycoon", mouth="smirk", brow="sly")
        man(c, 780, hip(0.85), 0.85, P(ra=(-150, -120), la=(150, 120)), outfit="worker", mouth="grin", brow="raised")
        for j in range(6): note(c, 300 + ((t * 300 + j * 80) % 480), 820 - j * 20, 0.6, 0.2 * j)
        badge(c, W / 2, 1500, "PRIVATE EQUITY BUYS IN", ph(t, 0.6, 0.25), fill=GOLD, size=56)
    elif name == "idea":
        floor(c)
        man(c, 380, hip(1.0), 1.0, P(ra=(-160, -150), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
        tb = W_(3, "bold") - s0
        if t > tb:
            k = pop(clamp((t - tb) / 0.3))
            c.save(); c.translate(380, 300); c.scale(k, k)
            circle(c, 0, 0, 60, fill=GOLD, stroke=INK, w=7); rrect(c, -25, 55, 50, 40, 6, fill=GREY, stroke=INK, lw=5)
            c.restore()
        tm_ = W_(3, "more") - s0
        pricetag(c, 720, 860, 1.0, "£1" if t < tm_ else "£2.50", col=GOLD if t < tm_ else RED, rot=math.sin(t * 5) * 0.1)
        if t > tm_: hitshake(tm, s0 + tm_, 16); badge(c, W / 2, 1500, "MULTI-PRICE", ph(t, tm_, 0.25), fill=RED, col=WHITE, size=72)
    elif name == "rivals":
        floor(c)
        man(c, 540, hip(0.8), 0.8, P(ra=(-30, -20), la=(30, 20)), mouth="o", brow="worried", eyes="wide")
        labs = ["POUNDLAND", "B&M", "ALDI", "LIDL"]
        for j, lb in enumerate(labs):
            ts = W_(5, ["Poundland", "B", "Aldi", "Lidl"][j]) - s0
            if t > ts:
                k = ease(clamp((t - ts) / 0.3)); x = [180, 900, 180, 900][j]; y = [600, 600, 900, 900][j]
                rrect(c, x - 140, y - 50, 280, 100, 16, fill=[BLUE, RED, GOLD, BLUE][j], stroke=INK, lw=6, a=k)
                text(c, lb, x, y + 18, fit(c, lb, 50, 250), WHITE if j != 2 else INK)
        badge(c, W / 2, 1500, "SURROUNDED", ph(t, d * 0.7, 0.25), fill=WHITE, size=70)
    elif name == "weak":
        floor(c)
        sag = ease(clamp(t / 1.2))
        c.save(); c.translate(540, 640 + sag * 120); c.rotate(sag * 0.4)
        circle(c, 0, 0, 150, fill=GOLD, stroke=INK, w=10); text(c, "£", 0, 60, 170, INK)
        c.restore()
        line(c, [(160, 520), (400, 600), (620, 700), (900, 900)], 14, RED)
        poly(c, [(900, 900), (850, 860), (880, 930)], fill=RED, stroke=RED, lw=4)
        ta = W_(6, "again") - s0
        if t > ta: stamp(c, "THE POUND, AGAIN!", W / 2, 1450, clamp((t - ta) / 0.18), size=72, rot=-0.08); hitshake(tm, s0 + ta + 0.1, 18)
        else: badge(c, W / 2, 1500, "IMPORTS COST MORE", ph(t, 0.4, 0.25), fill=WHITE, size=60)
    elif name == "admin":
        floor(c)
        badge(c, 250, 470, "JUNE 2018", ph(t, 0.05, 0.25), size=58)
        ta = W_(7, "administration") - s0
        shopfront(c, 540, GROUND - 40, k=0.0, t=t)
        if t > ta: stamp(c, "ADMINISTRATION", W / 2, 900, clamp((t - ta) / 0.18), size=76); hitshake(tm, s0 + ta + 0.1, 18)
        tsd = W_(7, "stores") - s0 - 0.6
        if t > tsd: badge(c, W / 2, 1500, "335 STORES", ph(t, tsd, 0.25), fill=GOLD, size=72)
    elif name == "buyback":
        floor(c)
        man(c, 340, hip(0.95), 0.95, P(ra=(-150, -60), la=(30, 20)), outfit="worker", mouth="grin" if t < W_(8, "Turned") - s0 else "frown", brow="raised")
        rrect(c, 520, 560, 360, 260, 12, fill=WHITE, stroke=INK, lw=7)
        text(c, "BID: 180", 700, 650, 52, INK); text(c, "SHOPS", 700, 720, 52, INK)
        tt = W_(8, "Turned") - s0
        if t > tt: stamp(c, "REJECTED", 700, 700, clamp((t - tt) / 0.18), size=80); hitshake(tm, s0 + tt + 0.1, 16)
        badge(c, W / 2, 1500, "FOUNDER TRIES TO BUY IT BACK", ph(t, 0.1, 0.25), fill=GOLD, size=50)
    elif name == "shut":
        floor(c)
        shopfront(c, 540, GROUND - 40, k=0.0, t=t, shut=True)
        tg = W_(9, "gone") - s0
        for j in range(5):
            man(c, 140 + j * 200, hip(0.5), 0.5, P(ra=(-20, -10), la=(20, 10)), mouth="frown", brow="worried", eyes="closed" if t > tg else "open")
        counter(c, W / 2, 520, "", int(5000 * clamp((t - 0.6) / 1.0)), "+ JOBS", 1.0, size=110, col=RED)
        if t > tg: stamp(c, "GONE", W / 2, 1450, clamp((t - tg) / 0.18), size=110)
    elif name == "quote":
        floor(c)
        man(c, 300, hip(0.95), 0.95, P(ra=(-150, -80), la=(30, 20)), outfit="worker", mouth="talk", talk=talkf(tm, li) or 0, brow="angry")
        rrect(c, 470, 470, 560, 330, 30, fill=WHITE, stroke=INK, lw=7)
        poly(c, [(500, 790), (440, 860), (560, 800)], fill=WHITE, stroke=INK, lw=7)
        text(c, "“EXPENSIVE", 750, 580, 58, INK); text(c, "DECISIONS”", 750, 660, 58, RED)
        badge(c, W / 2, 1500, "FOUNDER BLAMES NEW OWNERS", ph(t, 0.2, 0.25), fill=GOLD, size=52)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        man(c, 540, hip(0.9), 0.9, P(ra=(-60, -40), la=(60, 40)), outfit="tycoon", mouth="flat", brow="neutral")
        building(c, 200, GROUND, 220, 300, "SHUT", sign=GREY, k=0.0, t=t)
        building(c, 880, GROUND, 220, 300, "TO LET", sign=GREY, k=0.0, t=t)
        badge(c, W / 2, 1500, "OWNERS: HIGH STREET + BREXIT", ph(t, d * 0.4, 0.25), fill=GOLD, size=50)
