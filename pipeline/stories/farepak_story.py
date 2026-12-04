# word fixups
_m = {"FairPak,": "Farepak.", "FairPak.": "Farepak.", "FairPak": "Farepak", "Farepack.": "Farepak.", "Farepack": "Farepak", "Fairpack.": "Farepak.", "Fairpack": "Farepak", "Fare": "Fare", "bard.": "barred."}
_m.update({"Mint's": "Mince", "droning": "drowning", "Fierpach": "Farepak", "I'm": "Time,", "round?": "round."})
_o = []
for _w in WORDS:
    _w = list(_w)
    if _o and _o[-1][0] == "Sair" and _w[0].startswith("Pack"):
        _o[-1] = ["Farepak.", _o[-1][1], _w[2]]; continue
    if _w[0] == "typical" and _o and _o[-1][0] == "And": _o[-1][0] = "A"
    _w[0] = _m.get(_w[0], _w[0]); _o.append(_w)
WORDS[:] = _o

# ================= Farepak story =================
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "CHRISTMAS SAVINGS CLUB", W / 2, 215, 50, INK)
    sp_ = 22
    tot = tw(c, "£37M", 76) + tw(c, "GONE", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£37M", x, 298, 76, RED, align="left"); x += tw(c, "£37M", 76) + sp_
    text(c, "GONE", x, 298, 76, INK, align="left")

HL0 = {"barred", "barred.", "oi", "cancelled.", "round.", "road.", "away.", "debt.", "collapsed.", "out.", "christmas.", "turkey.", "jar.", "account."}
GOLDW0 = {"two", "thousand", "six.", "and", "twenty-five", "one", "hundred", "sixteen", "thirty-seven", "million", "pounds.", "four", "quid.", "half.", "half"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 14
SPIT_LI, SPIT_WORD, SPIT_BADGE = 7, "million", "£37 MILLION?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 12, "jar", "KEEP IT IN ITS OWN JAR"
LABELS = {"smug": "TIDY", "facepalm": "OH NO", "wince": "OOF", "jaw": "BLIMEY"}
PUNCHW = [(0, "cancelled"), (2, "round"), (3, "road"), (5, "debt"), (6, "hamper"), (9, "Christmas"), (11, "turkey"), (12, "jar")]
FRED = (0.70, 0.12, 0.14)

SPEC = [
    ("hook", 0, None), ("club", 1, None), ("hamper", 2, None), ("agents", 3, None), ("sweep", 4, None),
    ("debt", 5, None), ("collapse", 6, None), ("spit", 7, "million"), ("saver", 8, None), ("nochristmas", 9, None),
    ("fair", 10, None), ("half", 11, None), ("moral", 12, None), ("bell", 13, None), ("cheeky", 14, None),
]

def reactions():
    return [
        (W_(6, "hamper") + 0.2, W_(6, "hamper") + 1.3, "wince", 895, 560),
        (W_(9, "Christmas") + 0.2, W_(9, "Christmas") + 1.3, "facepalm", 170, 560),
        (W_(11, "turkey") + 0.05, W_(11, "turkey") + 1.1, "jaw", 895, 560),
    ]

def tree(c, x, base, s=1.0, lit=True, t=0):
    c.save(); c.translate(x, base); c.scale(s, s)
    rrect(c, -30, -80, 60, 80, 4, fill=(0.45, 0.30, 0.18), stroke=INK, lw=6)
    for j, (w_, y_) in enumerate([(260, -80), (210, -200), (150, -310)]):
        poly(c, [(-w_ / 2, y_), (0, y_ - 170), (w_ / 2, y_)], fill=GREEN, stroke=INK, lw=7)
    if lit:
        for j in range(9):
            on = (int(t * 4) + j) % 2
            circle(c, -90 + (j * 47) % 180, -110 - (j * 61) % 300, 14, fill=GOLD if on else RED, stroke=INK, w=4)
        star(c, 0, -490, 34, GOLD)
    c.restore()

def hamper(c, x, base, s=1.0, empty=False, lid=0.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    if not empty:
        circle(c, -60, -190, 40, fill=(0.55, 0.32, 0.18), stroke=INK, w=6)   # pudding
        rrect(c, 10, -260, 50, 110, 8, fill=FRED, stroke=INK, lw=6)           # bottle
        rrect(c, -110, -200, 70, 40, 10, fill=GOLD, stroke=INK, lw=5)         # cracker
    poly(c, [(-160, -170), (160, -170), (130, 0), (-130, 0)], fill=(0.82, 0.64, 0.36), stroke=INK, lw=8)
    for j in range(4): line(c, [(-140 + j * 10, -130 + j * 35), (140 - j * 10, -130 + j * 35)], 4, (0.55, 0.40, 0.20))
    c.save(); c.translate(-160, -170); c.rotate(-lid * 1.2)
    rrect(c, 0, -26, 320, 26, 6, fill=(0.82, 0.64, 0.36), stroke=INK, lw=7); c.restore()
    c.restore()

def turkey(c, x, y, s=1.0, half=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    if half:
        c.save(); c.rectangle(-200, -200, 200, 400); c.clip()
    c.save(); c.scale(1.3, 1); circle(c, 0, 0, 110, fill=(0.80, 0.52, 0.25), stroke=INK, w=8); c.restore()
    for sx in (-1, 1):
        line(c, [(sx * 110, 40), (sx * 190, 90)], 26, (0.80, 0.52, 0.25)); circle(c, sx * 195, 95, 22, fill=WHITE, stroke=INK, w=5)
    if half:
        c.restore(); line(c, [(0, -120), (0, 120)], 8, INK)
    c.restore()

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        # action hook: a Christmas tree gets a huge CANCELLED stamp slammed on it
        tree(c, 540, GROUND, 1.25, lit=t < 0.35, t=t)
        k = clamp((t - 0.25) / 0.15)
        if k > 0: stamp(c, "CANCELLED", W / 2, 720, k, size=130, rot=-0.2); hitshake(tm, s0 + 0.35, 24)
        man(c, 870, hip(0.75), 0.75, P(ra=(-150, -120), la=(150, 120)), mouth="scream", brow="worried")
        badge(c, 230, 520, "2006", ph(t, 0.5, 0.25), size=60)
    elif name == "club":
        floor(c)
        jar(c, 540, GROUND - 40, clamp(t / max(0.5, d - 0.3)), label="XMAS", col=GREEN)
        for j in range(5):
            tt_ = t - 0.25 - j * 0.35
            if tt_ > 0 and tt_ < 0.5: coin(c, 540, lerp(380, 700, ease(tt_ / 0.5)), 40, spin=t * 9)
        badge(c, W / 2, 1500, "EVERY WEEK, ALL YEAR", ph(t, W_(1, "week") - s0, 0.25), fill=GOLD, size=60)
        man(c, 200, hip(0.7), 0.7, P(ra=(-80, -40), la=(40, 20)), mouth="grin", brow="raised")
    elif name == "hamper":
        floor(c)
        tr = W_(2, "round") - s0
        hamper(c, 540, GROUND - 20, 1.6, lid=ease(clamp(t / 0.5)))
        badge(c, 230, 480, "NOVEMBER", ph(t, 0.05, 0.25), size=56)
        if t > tr:
            for j in range(5):
                k_ = clamp((t - tr - j * 0.08) / 0.5)
                circle(c, 540 + (j - 2) * 120 * k_, 700 - 260 * math.sin(k_ * math.pi * 0.8), 34, fill=(0.55, 0.32, 0.18), stroke=INK, w=5)
            badge(c, W / 2, 1500, "MINCE PIES ALL ROUND", ph(t, tr, 0.25), fill=RED, col=WHITE, size=58)
    elif name == "agents":
        floor(c)
        counter(c, W / 2, 540, "", int(25000 * clamp(t / 0.9)), " AGENTS", 1.0, size=110, col=FRED)
        for j in range(3):
            x_ = 230 + j * 310
            man(c, x_, hip(0.65), 0.65, P(ra=(-60, -30), la=(70, 40)), mouth="grin", brow="raised")
            note(c, x_ + 90, hip(0.65) + 10, 0.9, 0.2 * math.sin(t * 5 + j))
        tr = W_(3, "mate") - s0
        if t > tr: badge(c, W / 2, 1500, "YOUR MATE DOWN THE ROAD", ph(t, tr, 0.25), fill=GOLD, size=52)
    elif name == "sweep":
        floor(c)
        jar(c, 260, GROUND - 40, 0.8 * (1 - ease(clamp((t - 0.8) / 0.8))), label="SAVINGS", col=GREEN)
        building(c, 600, GROUND, 420, 560, "GROUP|BANK ACCOUNT", sign=INK)
        for j in range(6):
            k_ = ((t - 0.8) * 1.6 + j / 6) % 1
            if t > 0.8: note(c, lerp(320, 760, k_), 640 - 140 * math.sin(k_ * math.pi), 0.8, k_ * 3)
        ts = W_(4, "swept") - s0
        if t > ts: badge(c, W / 2, 1500, "SWEPT AWAY. DAILY.", ph(t, ts, 0.25), fill=RED, col=WHITE, size=60)
    elif name == "debt":
        floor(c)
        lvl = lerp(GROUND, 640, ease(clamp(t / 1.3)))
        building(c, 330, GROUND, 420, 520, "PARENT CO.", sign=FRED)
        rrect(c, 40, lvl, W - 80, GROUND - lvl, 0, fill=(0.35, 0.55, 0.85), a=0.6)
        for j in range(6): circle(c, 100 + j * 170, lvl + 10 * math.sin(t * 6 + j), 30, fill=(0.35, 0.55, 0.85), stroke=None, a=0.6)
        tdb = W_(5, "debt") - s0
        if t > tdb: badge(c, W / 2, 1500, "DROWNING IN DEBT", ph(t, tdb, 0.25), fill=RED, col=WHITE, size=66)
    elif name == "collapse":
        floor(c)
        tc = W_(6, "collapsed") - s0
        building(c, 300, GROUND, 480, 520, "FAREPAK", sign=FRED, k=ease(clamp((t - tc) / 0.8)) if t > tc else 0)
        badge(c, 230, 470, "OCT 2006", ph(t, 0.05, 0.25), size=58)
        if t > tc: hitshake(tm, s0 + tc + 0.15, 20)
        th = W_(6, "hamper") - s0
        if t > th:
            hamper(c, 800, GROUND - 10, 0.8, empty=True)
            stamp(c, "NOT ONE HAMPER", W / 2, 1450, clamp((t - th) / 0.18), size=70)
    elif name == "saver":
        floor(c)
        counter(c, W / 2, 540, "£", int(400 * clamp(t / 0.9)), "", 1.0, size=150, col=RED)
        badge(c, W / 2, 660, "LOST BY A TYPICAL SAVER", ph(t, 0.3, 0.25), fill=WHITE, size=46)
        man(c, 540, hip(0.95), 0.95, P(ra=(-25, -150), la=(25, 150)), mouth="frown", brow="worried", eyes="closed")
        jar(c, 860, GROUND - 20, 0.0, label="XMAS", col=GREEN)
    elif name == "nochristmas":
        floor(c)
        items = [("NO HAMPER", "hamper"), ("NO VOUCHERS", "vouchers"), ("NO CHRISTMAS", "Christmas")]
        for j, (lab, wd) in enumerate(items):
            tj = W_(9, wd) - s0
            if t > tj: stamp(c, lab, W / 2, 520 + j * 170, clamp((t - tj) / 0.15), size=80, rot=-0.1 + j * 0.08)
        tree(c, 540, GROUND, 0.7, lit=False)
        tx = W_(9, "Christmas") - s0
        if t > tx: hitshake(tm, s0 + tx + 0.1, 18)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        tj = W_(10, "judge") - s0; tb = W_(10, "bank", 0) - s0; tsd = W_(10, "staff") - s0
        man(c, 250, hip(0.85), 0.85, P(ra=(-120, -60), la=(40, 20)), mouth="talk" if t > tj else "flat", talk=(t * 6) % 1, brow="neutral")
        if t > tj: badge(c, 300, 900, "DIRECTORS CLEARED", ph(t, tj + 0.6, 0.25), fill=GREEN, col=WHITE, size=44)
        if t > tb:
            building(c, 600, GROUND, 400, 460, "THE BANK", sign=INK)
            badge(c, 800, 560, "PARTLY TO BLAME", ph(t, tb, 0.25), fill=RED, col=WHITE, size=40)
        if t > tsd: badge(c, W / 2, 1500, "BANK: 'WE ACTED APPROPRIATELY'", ph(t, tsd, 0.25), fill=WHITE, size=40)
    elif name == "half":
        floor(c)
        tt_ = W_(11, "turkey") - s0
        turkey(c, 540, 800, 1.4, half=t > tt_)
        badge(c, W / 2, 520, "BACK: ABOUT HALF", ph(t, W_(11, "half") - s0, 0.25), fill=GOLD, size=64)
        if t > tt_: badge(c, W / 2, 1500, "HALF A TURKEY", ph(t, tt_, 0.25), fill=RED, col=WHITE, size=70); hitshake(tm, s0 + tt_ + 0.1, 14)
