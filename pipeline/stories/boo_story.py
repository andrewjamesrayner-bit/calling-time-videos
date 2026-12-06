# word fixups
_m = {"Momsden": "Malmsten", "leader": "later", "Bu": "Boo", "Boo.com.": "Boo.com.", "bard.": "barred.", "Malmstem": "Malmsten", "Malmston": "Malmsten", "Carnaby": "Carnaby"}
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

# ================= Boo.com story =================
PURPLE = (0.45, 0.25, 0.60)

def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "ONE WEBSITE. 18 MONTHS.", W / 2, 215, 44, INK)
    sp_ = 22
    tot = tw(c, "£80M", 76) + tw(c, "GONE", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£80M", x, 298, 76, RED, align="left"); x += tw(c, "£80M", 76) + sp_
    text(c, "GONE", x, 298, 76, INK, align="left")

HL0 = {"barred", "oi", "gone", "waited", "not", "bust", "visionary", "tea", "cake"}
GOLDW0 = {"eighty", "million", "pounds", "pounds.", "eighteen", "months", "nineteen", "ninety-nine", "forty", "percent", "ninety", "one",
          "two", "thousand", "twenty", "three", "hundred", "eight", "fifty"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 14
SPIT_LI, SPIT_WORD, SPIT_BADGE = 9, "250", "MILLIONS... FOR £250K?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 12, "tea", "KEEP IT SIMPLE"
LABELS = {"smug": "POSH", "facepalm": "OH NO", "wince": "OOF", "jaw": "BLIMEY"}
PUNCHW = [(0, "gone"), (3, "cake"), (4, "waited"), (5, "40"), (6, "not"), (7, "bust"), (8, "gone"), (10, "visionary")]

SPEC = [
    ("hook", 0, None), ("founders", 1, None), ("investors", 2, None), ("posh", 3, None),
    ("slow", 4, None), ("slash", 5, None), ("sales", 6, None), ("bust", 7, None),
    ("jobs", 8, None), ("spit", 9, "250"), ("quote", 10, None), ("fair", 11, None),
    ("moral", 12, None), ("bell", 13, None), ("cheeky", 14, None),
]

def reactions():
    return [
        (W_(3, "cake") + 0.1, W_(3, "cake") + 1.1, "smug", 895, 560),
        (W_(6, "not") + 0.1, W_(6, "not") + 1.1, "wince", 170, 560),
        (W_(8, "gone") + 0.05, W_(8, "gone") + 1.1, "facepalm", 895, 560),
    ]

def monitor(c, x, y, w=520, h=360, txt="", col=(0.85, 0.90, 0.98), bar=None):
    rrect(c, x - w / 2, y - h / 2, w, h, 16, fill=INK, stroke=INK, lw=8)
    rrect(c, x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 8, fill=col)
    if txt: text(c, txt, x, y - 40, 44, INK)
    if bar is not None:
        rrect(c, x - w / 2 + 50, y + 30, w - 100, 50, 10, fill=WHITE, stroke=INK, lw=6)
        if bar > 0.01: rrect(c, x - w / 2 + 56, y + 36, (w - 112) * bar, 38, 8, fill=GREEN)
    rrect(c, x - 30, y + h / 2, 60, 60, 4, fill=GREY, stroke=INK, lw=6)
    rrect(c, x - 120, y + h / 2 + 55, 240, 24, 8, fill=GREY, stroke=INK, lw=6)

def trainer(c, x, y, s=1.0, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    poly(c, [(-120, 0), (-120, -70), (-40, -90), (10, -60), (110, -30), (130, 0)], fill=WHITE, stroke=INK, lw=8)
    rrect(c, -125, -8, 260, 26, 10, fill=PURPLE, stroke=INK, lw=6)
    line(c, [(-60, -70), (-10, -40)], 6, PURPLE); line(c, [(-80, -60), (-30, -30)], 6, PURPLE)
    c.restore()

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        # action hook: a stack of cash gets sucked into a giant laptop screen
        monitor(c, 540, 620, 620, 420, "BOO.COM", col=(0.88, 0.80, 0.95))
        for j in range(10):
            k_ = clamp((t - 0.1 - j * 0.07) / 0.5)
            if 0 < k_ < 1:
                note(c, lerp(150 + j * 80, 540, ease(k_)), lerp(1000, 620, ease(k_)), lerp(1.4, 0.2, k_), k_ * 6)
        man(c, 880, hip(0.75), 0.75, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="scream" if t > 0.4 else "grin", brow="worried" if t > 0.4 else "raised")
        if t > 0.4: hitshake(tm, s0 + 0.45, 22)
        tg = W_(0, "gone") - s0
        if t > tg: stamp(c, "£80M GONE", W / 2, 1450, clamp((t - tg) / 0.18), size=100)
    elif name == "founders":
        floor(c)
        for j, x_ in enumerate((280, 540, 800)):
            man(c, x_, hip(0.8), 0.8, P(ra=(-60, -30), la=(60, 30)), outfit="tycoon", mouth="grin", brow="raised")
        badge(c, W / 2, 470, "3 SWEDES", ph(t, 0.1, 0.25), fill=BLUE, col=WHITE, size=64)
        tm_ = W_(1, "model") - s0
        if t > tm_: badge(c, 800, 600, "EX-MODEL", ph(t, tm_, 0.25), fill=GOLD, size=40)
        ts = W_(1, "sportswear") - s0
        if t > ts:
            trainer(c, 540, 1300, 1.2 * pop(clamp((t - ts) / 0.3)))
            badge(c, W / 2, 1530, "DESIGNER GEAR, ONLINE", ph(t, ts, 0.25), fill=WHITE, size=50)
    elif name == "investors":
        floor(c)
        labs = [("GOLDMAN SACHS", "Goldman"), ("JP MORGAN", "Morgan"), ("BENETTON FAMILY", "Benetton")]
        for j, (lab, wd) in enumerate(labs):
            tj = W_(2, wd) - s0
            if t > tj - 0.2:
                man(c, 220 + j * 320, hip(0.7), 0.7, P(ra=(-150, -60), la=(30, 20)), outfit="tycoon", mouth="grin")
                badge(c, 220 + j * 320, 560, lab, ph(t, tj - 0.2, 0.25), fill=GOLD, size=30)
        for j in range(8):
            k_ = ((t * 1.3 + j / 8) % 1)
            note(c, 200 + j * 95, lerp(300, 1100, k_), 0.9, k_ * 4)
    elif name == "posh":
        floor(c)
        building(c, 300, GROUND, 460, 520, "CARNABY ST", sign=PURPLE)
        tf = W_(3, "First") - s0
        if t > tf: plane(c, lerp(500, 1000, ease(clamp((t - tf) / 1.0))), 450, 1.0); badge(c, 780, 560, "FIRST CLASS", ph(t, tf, 0.25), size=44)
        tc = W_(3, "fruit") - s0
        if t > tc:
            circle(c, 760, 1000, 70, fill=(0.95, 0.75, 0.80), stroke=INK, w=7)  # cake
            rrect(c, 690, 1000, 140, 90, 10, fill=(0.95, 0.85, 0.60), stroke=INK, lw=7)
            circle(c, 900, 1060, 34, fill=RED, stroke=INK, w=6); circle(c, 960, 1070, 30, fill=GREEN, stroke=INK, w=6)
            badge(c, W / 2, 1520, "FREE CAKE!", ph(t, tc, 0.25), fill=GOLD, size=72)
    elif name == "slow":
        floor(c)
        tw8 = W_(4, "waited") - s0
        bar_ = 0.08 + 0.04 * math.sin(t * 2) if t < tw8 else 0.12
        monitor(c, 540, 620, 600, 400, "LOADING...", bar=bar_)
        old = t > tw8
        man(c, 870, hip(0.75), 0.75, P(ra=(-30, -20), la=(30, 20)), outfit="pensioner" if old else None,
            mouth="flat", brow="worried", eyes="half")
        if old:
            badge(c, W / 2, 1500, "STILL LOADING", ph(t, tw8, 0.25), fill=RED, col=WHITE, size=66)
            line(c, [(870 + 60, hip(0.75) - 160), (870 + 60, hip(0.75) + 150)], 8, INK)  # walking stick
        else:
            badge(c, W / 2, 1500, "SUPER-FAST PC REQUIRED", ph(t, W_(4, "super") - s0, 0.25), fill=GOLD, size=50)
    elif name == "slash":
        floor(c)
        tf = W_(5, "40") - s0
        rrect(c, 340, 470, 400, 300, 16, fill=WHITE, stroke=INK, lw=8)
        trainer(c, 540, 650, 1.1)
        if t > tf:
            stamp(c, "-40%", 540, 560, clamp((t - tf) / 0.18), size=120); hitshake(tm, s0 + tf + 0.1, 16)
        tn = W_(5, "90") - s0
        if t > tn: badge(c, W / 2, 1500, "90 JOBS CUT", ph(t, tn, 0.25), fill=RED, col=WHITE, size=72)
    elif name == "sales":
        floor(c)
        rrect(c, 180, 1080 - 120, 220, 120, 10, fill=GREEN, stroke=INK, lw=8)
        text(c, "£1M", 290, 900, 64, GREEN)
        badge(c, 290, 1180, "SALES / MONTH", ph(t, 0.1, 0.25), fill=WHITE, size=34)
        tn = W_(6, "spending") - s0
        if t > tn:
            hh = 700 * ease(clamp((t - tn) / 0.7))
            rrect(c, 640, 1080 - hh, 240, hh, 10, fill=RED, stroke=INK, lw=8)
            badge(c, 760, 1180, "SPENDING", ph(t, tn, 0.25), fill=WHITE, size=34)
            text(c, "?!", 760, max(380, 1040 - hh - 30), 90, RED)
    elif name == "bust":
        floor(c)
        tb = W_(7, "bust") - s0
        building(c, 300, GROUND, 460, 520, "BOO.COM", sign=PURPLE, k=ease(clamp((t - tb) / 0.8)) if t > tb else 0)
        badge(c, 230, 420, "MAY 2000", ph(t, 0.05, 0.25), size=54)
        tr = W_(7, "refused") - s0
        if t > tr:
            man(c, 830, hip(0.75), 0.75, P(ra=(-160, -100), la=(30, 20)), outfit="tycoon", mouth="frown", brow="angry")
            badge(c, 830, 560, "NO MORE £20M", ph(t, tr, 0.25), fill=RED, col=WHITE, size=40)
        if t > tb: stamp(c, "BUST", W / 2, 1450, clamp((t - tb) / 0.18), size=110); hitshake(tm, s0 + tb + 0.1, 20)
    elif name == "jobs":
        floor(c)
        counter(c, W / 2, 560, "", int(300 * clamp(t / 1.0)), " JOBS", 1.0, size=120, col=RED)
        for j in range(5):
            man(c, 180 + j * 180, hip(0.55), 0.55, P(ra=(-30, -20), la=(30, 20)), outfit="worker", mouth="frown", brow="worried")
            rrect(c, 180 + j * 180 - 40, hip(0.55) + 40, 80, 60, 6, fill=(0.80, 0.65, 0.45), stroke=INK, lw=5)  # box of stuff
        te = W_(8, "800") - s0
        if t > te: badge(c, W / 2, 1500, "£800 EACH", ph(t, te, 0.25), fill=GOLD, size=80)
    elif name == "quote":
        floor(c)
        man(c, 300, hip(0.85), 0.85, P(ra=(-150, -120), la=(40, 20)), outfit="tycoon", mouth="talk", talk=(t * 6) % 1, brow="raised")
        rrect(c, 430, 420, 560, 260, 30, fill=WHITE, stroke=INK, lw=8)
        poly(c, [(470, 670), (420, 760), (540, 680)], fill=WHITE, stroke=INK, lw=8)
        text(c, "\"TOO", 710, 500, 60, INK); text(c, "VISIONARY\"", 710, 590, 60, PURPLE)
        badge(c, W / 2, 1500, "THE FOUNDER", ph(t, 0.1, 0.25), fill=WHITE, size=56)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        man(c, 260, hip(0.8), 0.8, P(ra=(-120, -60), la=(40, 20)), mouth="talk", talk=(t * 6) % 1, brow="neutral")
        tl = W_(11, "legacy") - s0
        if t > tl:
            monitor(c, 720, 760, 440, 320, "ONLINE SHOP", col=(0.85, 0.95, 0.88))
            badge(c, W / 2, 1500, "SHAPED ONLINE SHOPPING", ph(t, tl, 0.25), fill=GREEN, col=WHITE, size=50)
        ta = W_(11, "ahead") - s0
        if t > ta: badge(c, W / 2, 1620, "JUST TOO EARLY", ph(t, ta, 0.25), fill=GOLD, size=50)
