# word fixups
_m = {"him": "them", "Bearings,": "Barings,", "boss's": "bosses", "Bearings.": "Barings.", "Bearings": "Barings", "Bearing's": "Barings'", "Lisen.": "Leeson.", "Leason.": "Leeson.", "Leesen.": "Leeson.", "Leeson": "Leeson", "Coby.": "Kobe.", "Kobe": "Kobe", "bard.": "barred."}
_o = []
for _w in WORDS:
    _w = list(_w); _w[0] = _m.get(_w[0], _w[0]); _o.append(_w)
WORDS[:] = _o

# ================= Barings story =================
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "ONE TRADER. 233-YEAR-OLD BANK.", W / 2, 215, 44, INK)
    sp_ = 22
    tot = tw(c, "£827M", 76) + tw(c, "GONE", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£827M", x, 298, 76, RED, align="left"); x += tw(c, "£827M", 76) + sp_
    text(c, "GONE", x, 298, 76, INK, align="left")

HL0 = {"barred", "barred.", "oi", "gone.", "posh.", "hidden.", "homework.", "tanks.", "again.", "capital.", "sorry.", "pound.", "jail.", "a."}
GOLDW0 = {"eight", "hundred", "and", "twenty-seven", "million", "pounds,", "pounds.", "pounds", "seventeen", "sixty-two.", "nineteen", "ninety-three,",
         "ninety-five.", "ten", "tenth", "eight,", "eight.", "two", "thirty-three", "years", "one", "six", "half"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 15
SPIT_LI, SPIT_WORD, SPIT_BADGE = 10, "pound", "THE LOT FOR £1?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 13, "himself", "DON'T MARK YOUR OWN HOMEWORK"
LABELS = {"smug": "POSH", "facepalm": "OH NO", "wince": "OOF", "jaw": "BLIMEY"}
PUNCHW = [(0, "gone"), (4, "888"), (5, "homework"), (6, "tanks"), (7, "again"), (9, "gone"), (11, "jail"), (13, "himself")]
NAVY = (0.10, 0.18, 0.38)

SPEC = [
    ("hook", 0, None), ("bank", 1, None), ("sent", 2, None), ("profit", 3, None),
    ("error", 4, None), ("homework", 5, None), ("kobe", 6, None), ("double", 7, None), ("losses", 8, None),
    ("fled", 9, None), ("spit", 10, "pound"), ("jail", 11, None), ("fair", 12, None),
    ("moral", 13, None), ("bell", 14, None), ("cheeky", 15, None),
]

def reactions():
    return [
        (W_(5, "homework") + 0.1, W_(5, "homework") + 1.1, "smug", 895, 560),
        (W_(8, "capital") + 0.1, W_(8, "capital") + 1.2, "jaw", 170, 560),
        (W_(9, "gone") + 0.05, W_(9, "gone") + 1.1, "facepalm", 895, 560),
    ]

def screen(c, x, y, w=420, h=300, up=True, t=0, label=""):
    rrect(c, x - w / 2, y - h / 2, w, h, 16, fill=INK, stroke=INK, lw=8)
    rrect(c, x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 8, fill=(0.08, 0.16, 0.12))
    pts = []
    for j in range(9):
        v = math.sin(j * 1.3 + t * 2) * 30 + (j * 18 if up else -j * 22)
        pts.append((x - w / 2 + 40 + j * (w - 80) / 8, y + 40 - v * (0.8 if up else 1)))
    line(c, pts, 8, GREEN if up else RED)
    if label: text(c, label, x, y - h / 2 + 50, 34, WHITE)
    rrect(c, x - 20, y + h / 2, 40, 50, 4, fill=GREY, stroke=INK, lw=6)

def ledger(c, x, y, s=1.0, txt="88888", ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -170, -220, 340, 440, 14, fill=WHITE, stroke=INK, lw=8)
    text(c, "ERROR A/C", 0, -160, 40, INK)
    text(c, txt, 0, -80, 64, RED)
    for j in range(5): line(c, [(-130, -10 + j * 45), (130, -10 + j * 45)], 4, GREY)
    c.restore()

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        # action hook: a grand bank building cracks and sinks the instant the trader hits a key
        building(c, 300, GROUND, 480, 560, "BARINGS", sign=NAVY, k=ease(clamp((t - 0.3) / 0.9)))
        man(c, 840, hip(0.8), 0.8, P(ra=(-60, -100), la=(150, 120)), outfit="tycoon", mouth="scream" if t > 0.3 else "grin", brow="worried" if t > 0.3 else "raised")
        if t > 0.3: hitshake(tm, s0 + 0.35, 24)
        tg = W_(0, "gone") - s0
        if t > tg: stamp(c, "£827M GONE", W / 2, 1450, clamp((t - tg) / 0.18), size=100)
    elif name == "bank":
        floor(c)
        building(c, 300, GROUND, 480, 560, "BARINGS", sign=NAVY)
        badge(c, 240, 470, "EST. 1762", ph(t, W_(1, "Founded") - s0, 0.25), size=56)
        badge(c, W / 2, 1500, "BRITAIN'S OLDEST MERCHANT BANK", ph(t, W_(1, "oldest") - s0, 0.25), fill=GOLD, size=44)
    elif name == "posh":
        pub_bg(c)
        hd = man(c, 540, 975, 1.25, P(ra=(-100, -60), la=(40, 20)), outfit="tycoon", mouth="smirk", brow="raised", eyes="half")
        c.save(); c.translate(hd["head"][0], hd["head"][1] - 70 * 1.25)
        rrect(c, -55, -110, 110, 100, 6, fill=INK); rrect(c, -85, -18, 170, 18, 6, fill=INK); c.restore()  # top hat
        circle(c, hd["head"][0] + 30, hd["head"][1] - 5, 18, fill=None, stroke=GOLD, w=5)  # monocle
        bar_front(c)
        tq = W_(2, "Queen") - s0
        if t > tq: badge(c, W / 2, 1520, "EVEN THE QUEEN BANKED HERE", ph(t, tq, 0.25), fill=GOLD, size=50)
    elif name == "sent":
        floor(c)
        k = ease(clamp(t / 1.2))
        plane(c, lerp(150, 950, k), 520 - 120 * math.sin(k * math.pi), 1.2)
        badge(c, 220, 820, "WATFORD", ph(t, 0.05, 0.25), size=48)
        badge(c, 860, 820, "SINGAPORE", ph(t, 0.9, 0.25), fill=GOLD, size=48)
        tn = W_(2, "Nick") - s0
        if t > tn:
            man(c, 540, hip(0.9), 0.9, P(ra=(-60, -30), la=(60, 30)), outfit="tycoon", mouth="grin", brow="raised")
            badge(c, W / 2, 1500, "NICK LEESON", ph(t, tn, 0.25), fill=WHITE, size=72)
    elif name == "profit":
        floor(c)
        screen(c, 540, 600, 520, 340, up=True, t=t, label="1993")
        counter(c, W / 2, 920, "£", int(10 * clamp(t / 0.9)), "M", 1.0, size=130, col=GREEN)
        badge(c, W / 2, 1500, "10% OF THE BANK'S PROFITS", ph(t, W_(3, "tenth") - s0, 0.25), fill=GOLD, size=54)
        to = W_(3, "seemed") - s0
        if t > to: text(c, "?", 860, 500, 160, RED)
    elif name == "error":
        floor(c)
        te = W_(4, "error") - s0
        ledger(c, 540, 700, 1.3 * pop(clamp((t - te + 0.2) / 0.3)), ang=-0.05)
        for j in range(6):
            k_ = ((t * 1.2 + j / 6) % 1)
            note(c, lerp(120, 480, k_), 520 + j * 60, 0.8, -k_ * 2)
        badge(c, W / 2, 1500, "SECRET ACCOUNT 88888", ph(t, W_(4, "888") - s0, 0.25), fill=RED, col=WHITE, size=60)
    elif name == "homework":
        floor(c)
        man(c, 330, hip(0.85), 0.85, P(ra=(-60, -30), la=(60, 30)), outfit="tycoon", mouth="grin", brow="raised")
        man(c, 760, hip(0.85), 0.85, P(ra=(-60, -30), la=(60, 30)), outfit="tycoon", mouth="smirk", brow="one")
        badge(c, 330, 560, "TRADER", ph(t, 0.1, 0.25), size=48)
        badge(c, 760, 560, "CHECKER", ph(t, W_(5, "back") - s0, 0.25), size=48)
        th = W_(5, "homework") - s0
        if t > th:
            stamp(c, "SAME BLOKE", W / 2, 1450, clamp((t - th) / 0.18), size=72); hitshake(tm, s0 + th + 0.1, 16)
            rrect(c, 640, 680, 180, 230, 8, fill=WHITE, stroke=INK, lw=6); text(c, "A+", 730, 810, 90, GREEN)
    elif name == "kobe":
        floor(c)
        sh_ = 16 * math.sin(t * 40) * clamp(t / 0.3)
        c.save(); c.translate(sh_, 0)
        screen(c, 540, 640, 560, 360, up=False, t=t, label="NIKKEI")
        c.restore()
        badge(c, 230, 400, "JAN 1995", ph(t, 0.05, 0.25), size=54)
        hitshake(tm, s0 + 0.5, 22)
        tt_ = W_(6, "tanks") - s0
        if t > tt_: badge(c, W / 2, 1500, "MARKET TANKS", ph(t, tt_, 0.25), fill=RED, col=WHITE, size=72)
    elif name == "double":
        floor(c)
        ta = W_(7, "again") - s0
        n_ = 1 if t < 0.6 else (2 if t < ta else 4)
        for j in range(n_):
            c.save(); c.translate(540 + (j - (n_ - 1) / 2) * 200, 780); c.rotate(0.1 * math.sin(t * 7 + j))
            rrect(c, -80, -120, 160, 240, 14, fill=WHITE, stroke=INK, lw=7); text(c, "BET", 0, 10, 50, RED); c.restore()
        man(c, 540, hip(0.65), 0.65, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="teeth", brow="worried", sweat=1)
        badge(c, W / 2, 1500, "DOUBLE OR NOTHING", ph(t, 0.3, 0.25), fill=GOLD, size=64)
    elif name == "losses":
        floor(c)
        counter(c, W / 2, 620, "£", int(827 * clamp(t / 1.4)), "M", 1.0, size=170, col=RED)
        badge(c, W / 2, 760, "LOSSES", ph(t, 0.1, 0.25), fill=WHITE, size=56)
        tc = W_(8, "capital") - s0
        if t > tc: stamp(c, "MORE THAN IT HAD", W / 2, 1450, clamp((t - tc) / 0.18), size=62); hitshake(tm, s0 + tc + 0.1, 18)
    elif name == "fled":
        floor(c)
        tg = W_(9, "gone") - s0
        building(c, 120, GROUND, 440, 520, "BARINGS", sign=NAVY, k=ease(clamp((t - tg) / 0.8)) if t > tg else 0)
        k = ease(clamp(t / 1.0))
        man(c, lerp(620, 1000, k), hip(0.7), 0.7, walkpose(t, 18, 30), outfit="tycoon", mouth="o", brow="worried")
        c.save(); c.translate(760, 620); c.rotate(-0.1)
        rrect(c, -120, -60, 240, 120, 6, fill=WHITE, stroke=INK, lw=6); text(c, "SORRY", 0, 10, 50, INK); c.restore()
        if t > tg: badge(c, W / 2, 1500, "233 YEARS, GONE", ph(t, tg, 0.25), fill=RED, col=WHITE, size=70)
    elif name == "jail":
        floor(c)
        man(c, 540, hip(0.9), 0.9, P(ra=(-30, -20), la=(30, 20)), mouth="frown", brow="worried")
        tj = W_(11, "six") - s0
        bars(c, clamp((t - 0.2) / 0.4))
        if t > tj: badge(c, W / 2, 1500, "6½ YEARS", ph(t, tj, 0.25), fill=GOLD, size=80)
        if 0.2 < t < 0.7: hitshake(tm, s0 + 0.55, 18)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        tp = W_(12, "profited") - s0; ti = W_(12, "inquiry") - s0
        man(c, 260, hip(0.8), 0.8, P(ra=(-120, -60), la=(40, 20)), mouth="talk", talk=(t * 6) % 1, brow="neutral")
        if t > tp - 0.6: badge(c, 300, 860, "NO PERSONAL PROFIT", ph(t, tp - 0.6, 0.25), fill=GREEN, col=WHITE, size=40)
        if t > ti:
            building(c, 600, GROUND, 400, 460, "THE BOSSES", sign=NAVY)
            badge(c, W / 2, 1500, "INQUIRY: WARNING SIGNS MISSED", ph(t, ti, 0.25), fill=RED, col=WHITE, size=46)
