
# ================= TED BAKER story =================
for _i, _w in enumerate(WORDS):
    if _w[0] == "space": _w[0] = "face"
    elif _w[0].lower().startswith("bard"): _w[0] = "barred."
    elif _w[0] == "But" and _i + 2 < len(WORDS) and WORDS[_i + 2][0].startswith("August"): _w[0] = "By"; WORDS[_i + 1][0] = "that"
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "TED BAKER: £211M DEAL,", W / 2, 215, 52, INK)
    sp_ = 22
    tot = tw(c, "UK SHOPS", 76) + tw(c, "GONE", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "UK SHOPS", x, 298, 76, INK, align="left"); x += tw(c, "UK SHOPS", 76) + sp_
    text(c, "GONE", x, 298, 76, RED, align="left")

HL = {"barred", "barred.", "oi", "down.", "petition.", "it.", "resigned.", "error.", "price.", "came.", "administration.", "closing.", "money."}
GOLDW = {"five", "hundred", "2024.", "twenty", "twenty-four.", "twenty-four,", "1988.", "nineteen", "eighty-eight.", "2018,", "eighteen,",
         "2019,", "nineteen,", "2022,", "twenty-two,", "two", "eleven", "million", "nine", "seventy-five", "975"}
CL = 16
SPIT_LI, SPIT_WORD, SPIT_BADGE = 10, "never", "NO CASH?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 14, "check", "CHECK THEY'VE GOT THE MONEY"
LABELS = {"smug": "BARGAIN", "facepalm": "OH NO", "wince": "OOF"}
PUNCHW = [(0, "down"), (4, "denied"), (5, "resigned"), (7, "error"), (8, "price"), (10, "came"), (11, "Administration"), (14, "money")]
TPINK = (0.55, 0.30, 0.45)

SPEC = [
    ("crash", 0, None),
    ("glasgow", 1, None),
    ("founder", 2, None),
    ("petition", 3, None),
    ("hug", 4, None),
    ("resign", 5, None),
    ("warning", 6, None),
    ("shares", 7, None),
    ("deal", 8, None),
    ("dutch", 9, None),
    ("cash", 10, None),
    ("spit", 10, "never"),
    ("admin", 11, None),
    ("closing", 12, None),
    ("fair", 13, None),
    ("moral", 14, None),
    ("bell", 15, None),
    ("cheeky", 16, None),
]

def reactions():
    return [
        (W_(6, "warning") + 0.05, W_(6, "warning") + 1.1, "wince", 895, 560),
        (W_(8, "Cut") + 0.0, W_(8, "Cut") + 1.1, "smug", 170, 560),
        (W_(12, "closing") + 0.0, W_(12, "closing") + 1.1, "facepalm", 895, 560),
    ]

def flower(c, x, y, r, col=(0.85, 0.35, 0.5)):
    for j in range(5):
        a = j * 2 * math.pi / 5
        circle(c, x + math.cos(a) * r, y + math.sin(a) * r, r * 0.75, fill=col, stroke=INK, w=4)
    circle(c, x, y, r * 0.6, fill=GOLD, stroke=INK, w=4)

def shirt(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-80, -100), (-30, -120), (30, -120), (80, -100), (130, -40), (90, -10), (70, -40), (70, 120), (-70, 120), (-70, -40), (-90, -10), (-130, -40)],
         fill=WHITE, stroke=INK, lw=7)
    for (fx, fy) in [(-30, -50), (30, 0), (-20, 60), (40, 80)]: flower(c, fx, fy, 12)
    c.restore()

def tstore(c, x, base, w=470, h=480, lit=1.0, name="TED BAKER"):
    building(c, x, base, w, h, name, sign=TPINK)
    if lit < 1:
        rrect(c, x, base - h, w, h, 10, fill=INK, a=0.6 * (1 - lit))

def story(c, name, t, d, li, s0, tm):
    if name == "crash":
        floor(c)
        # action hook: shop sign crashes down off the front
        tstore(c, 300, GROUND, 480, 520)
        k = clamp(t / 0.35)
        c.save(); c.translate(540, lerp(420, GROUND - 40, ease(k))); c.rotate(0.5 * k)
        rrect(c, -220, -45, 440, 90, 12, fill=TPINK, stroke=INK, lw=8); text(c, "TED BAKER", 0, 18, 52, WHITE); c.restore()
        if k >= 1: hitshake(tm, s0 + 0.35, 24)
        tf = W_(0, "Five") - s0
        if t > tf: badge(c, W / 2, 1500, "500 SHOPS WORLDWIDE", ph(t, tf, 0.25), fill=GOLD, size=62)
    elif name == "glasgow":
        floor(c)
        tstore(c, 300, GROUND, 400, 420, name="TED")
        badge(c, 200, 520, "1988", ph(t, W_(1, "nineteen") - s0, 0.25), size=70)
        badge(c, 860, 560, "GLASGOW", ph(t, W_(1, "Glasgow") - s0, 0.25), fill=WHITE, size=52, rot=0.06)
        shirt(c, 860, 820, 1.0)
    elif name == "founder":
        floor(c)
        man(c, 540, hip(1.1), 1.1, P(ra=(-150, -150), la=(150, 150)), outfit="tycoon", mouth="grin", brow="raised")
        # hands over face gag
        tp = W_(2, "photos") - s0
        if t > tp - 0.3:
            setc(c, WHITE, clamp(1 - (t - tp + 0.3) / 0.3)); c.paint()
        badge(c, W / 2, 1500, "NO PHOTOS!", ph(t, tp, 0.25), fill=GOLD, size=72)
    elif name == "petition":
        floor(c)
        rrect(c, 330, 420, 420, 560, 10, fill=WHITE, stroke=INK, lw=8)
        text(c, "PETITION", W / 2, 490, 54, INK)
        n = int(clamp(t / max(0.6, d * 0.8)) * 10)
        for j in range(n): line(c, [(380, 560 + j * 40), (380 + 120 + (j * 53) % 180, 556 + j * 40)], 6, BLUE)
        for j in range(3):
            man(c, 140 + j * 400 if j < 2 else 940, hip(0.55), 0.55, P(ra=(-140, -100), la=(30, 20)), outfit="worker", mouth="frown", brow="worried")
        badge(c, 200, 470, "2018", ph(t, 0.1, 0.25), size=60)
    elif name == "hug":
        floor(c)
        badge(c, W / 2, 470, "ALLEGED", ph(t, 0.05, 0.25), fill=WHITE, size=64)
        text(c, "\"FORCED HUGGING\"", W / 2, 700, 80, RED, stroke=INK, sw=10)
        td = W_(4, "denied") - s0
        man(c, 540, hip(0.95), 0.95, P(ra=(-60, 40), la=(60, -40)) if t > td else P(ra=(-30, -20), la=(30, 20)), outfit="tycoon",
            mouth="flat", brow="neutral")
        if t > td: stamp(c, "HE DENIED IT", W / 2, 1450, clamp((t - td) / 0.18), size=80, col=BLUE, rot=-0.06)
    elif name == "resign":
        floor(c)
        tr = W_(5, "resigned") - s0
        tstore(c, 600, GROUND, 400, 420)
        x_ = 300 - max(0, t - tr) * 300
        man(c, x_, hip(0.85), 0.85, walkpose(t) if t > tr else P(ra=(-30, -20), la=(30, 20)), outfit="tycoon", mouth="frown", brow="worried")
        box(c, x_ - 60, hip(0.85) - 40, 120, 70, "")
        badge(c, 200, 470, "MAR 2019", ph(t, 0.05, 0.25), size=60)
        if t > tr: stamp(c, "RESIGNED", W / 2, 1450, clamp((t - tr) / 0.18), size=100); hitshake(tm, s0 + tr + 0.1, 14)
    elif name == "warning":
        floor(c)
        poly(c, [(540, 380), (800, 820), (280, 820)], fill=GOLD, stroke=INK, lw=12)
        text(c, "!", 540, 760, 260, INK)
        badge(c, W / 2, 900, "PROFIT WARNING", ph(t, 0.1, 0.25), fill=RED, col=WHITE, size=64)
        tu = W_(6, "Unsold") - s0
        if t > tu:
            for j in range(4): shirt(c, 200 + j * 230, 1040 - (j % 2) * 30, 0.5)
            badge(c, W / 2, 1500, "STOCK WRITTEN DOWN", ph(t, tu, 0.25), fill=GOLD, size=58)
    elif name == "shares":
        floor(c)
        k = clamp(t / max(0.8, d * 0.7))
        line(c, [(160, 520), (160, 1060), (920, 1060)], 8, INK)
        pts = [(180 + j * 75, 560 + (j ** 1.8) * 13 * k) for j in range(10)]
        line(c, pts, 14, RED)
        tq = W_(7, "quit") - s0
        if t > tq: man(c, 820 + (t - tq) * 200, hip(0.5), 0.5, walkpose(t), outfit="tycoon", mouth="frown", brow="worried")
        te = W_(7, "error") - s0
        if t > te: stamp(c, "ACCOUNTING ERROR", W / 2, 1450, clamp((t - te) / 0.18), size=66, rot=-0.08); hitshake(tm, s0 + te + 0.1, 14)
    elif name == "deal":
        floor(c)
        badge(c, 200, 470, "2022", ph(t, 0.05, 0.25), size=60)
        counter(c, W / 2, 660, "£", int(211 * clamp((t - 0.3) / 1.2)), "M", 1.0, size=170, col=GREEN)
        man(c, 300, hip(0.85), 0.85, P(ra=(-90, -70), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
        man(c, 780, hip(0.85), 0.85, P(ra=(-30, -20), la=(90, 70)), mouth="smile", brow="neutral")
        badge(c, 300, 1050, "US BUYER", ph(t, 0.6, 0.25), fill=WHITE, size=44)
        tc = W_(8, "Cut") - s0
        if t > tc: stamp(c, "CUT PRICE", W / 2, 1450, clamp((t - tc) / 0.18), size=100, rot=-0.1)
    elif name == "dutch":
        floor(c)
        tstore(c, 120, GROUND, 360, 400, name="TED")
        tstore(c, 600, GROUND, 360, 400, name="TED")
        k = ease(clamp((t - 0.3) / 0.6))
        # key handed over
        circle(c, lerp(480, 600, k), 700, 26, fill=GOLD, stroke=INK, w=6); line(c, [(lerp(506, 626, k), 700), (lerp(560, 680, k), 700)], 10, GOLD)
        badge(c, W / 2, 1500, "DUTCH PARTNER", ph(t, W_(9, "Dutch") - s0, 0.25), fill=GOLD, size=66)
    elif name == "cash":
        floor(c)
        man(c, 540, hip(1.0), 1.0, P(ra=(-60, 40), la=(60, -40)), mouth="o", brow="worried")
        rrect(c, 380, 820, 320, 160, 14, fill=(0.55, 0.40, 0.25), stroke=INK, lw=8)
        text(c, "EMPTY", W / 2, 920, 56, WHITE)
        for j in range(3): circle(c, 420 + j * 120, 600 + math.sin(t * 5 + j) * 15, 10, fill=GREY, stroke=None)
    elif name == "admin":
        floor(c)
        ta = W_(11, "Administration") - s0
        tstore(c, 300, GROUND, 480, 520)
        badge(c, 220, 470, "MAR 2024", ph(t, 0.05, 0.25), size=60)
        if t > ta: stamp(c, "ADMINISTRATION", W / 2, 1450, clamp((t - ta) / 0.18), size=70, rot=-0.1); hitshake(tm, s0 + ta + 0.1, 18)
        tj = W_(11, "jobs") - s0
        if t > tj - 0.6: counter(c, W / 2, 1580, "", 975, " JOBS AT RISK", ph(t, tj - 0.6, 0.5), size=70, col=RED)
    elif name == "closing":
        floor(c)
        tg = W_(12, "closing") - s0
        for j in range(12):
            xx = 70 + (j % 4) * 245; yy = 760 + (j // 4) * 180
            off = t > tg - 0.6 + j * 0.05
            rrect(c, xx, yy - 150, 210, 150, 8, fill=(0.3, 0.3, 0.32) if off else WHITE, stroke=INK, lw=6)
            rrect(c, xx + 8, yy - 142, 194, 40, 5, fill=TPINK, stroke=INK, lw=4)
        badge(c, W / 2, 470, "AUG 2024", ph(t, 0.1, 0.25), size=64)
        if t > tg: stamp(c, "CLOSED", W / 2, 1450, clamp((t - tg) / 0.18), size=110); hitshake(tm, s0 + tg + 0.1, 16)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        rrect(c, 230, 620, 140, 260, 18, fill=INK)
        rrect(c, 245, 640, 110, 210, 10, fill=(0.75, 0.85, 0.95))
        shirt(c, 300, 750, 0.4)
        building(c, 520, GROUND, 440, 420, "DEPT STORE", sign=GREEN)
        shirt(c, 740, 900, 0.8)
        badge(c, W / 2, 1500, "THE BRAND LIVES ON", ph(t, d * 0.4, 0.25), fill=GREEN, col=WHITE, size=60)
