# word fixups
_m = {"Haudens.": "Howdens.", "shocks": "shops", "I'm": "Time,", "called": "culled", "shat": "chef", "bard.": "barred.", "your": "you're"}
_o = []
for _w in WORDS:
    _w = list(_w)
    if _o and (_w[0].startswith(",") or _w[0].startswith(".")) and len(_w[0]) > 1 and _w[0][1].isdigit():
        _o[-1] = [_o[-1][0] + _w[0], _o[-1][1], _w[2]]; continue
    _w[0] = _m.get(_w[0], _w[0])
    _o.append(_w)
WORDS[:] = _o

# ================= MFI story =================
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "FLAT-PACK GIANT", W / 2, 215, 56, INK)
    sp_ = 22
    tot = tw(c, "SOLD FOR", 76) + tw(c, "£1", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "SOLD FOR", x, 298, 76, INK, align="left"); x += tw(c, "SOLD FOR", 76) + sp_
    text(c, "£1", x, 298, 76, RED, align="left")

HL = {"barred", "barred.", "oi", "screws.", "meatballs.", "them.", "kitchen.", "administration.", "crunch.", "gone.", "furniture.", "missing.", "pound."}
GOLDW = {"one", "pound.", "£1", "£1.", "1964.", "nineteen", "sixty-four.", "2006,", "twenty", "seventy-four", "million", "pounds", "2008.",
         "thousand", "hundred", "eleven", "four", "thirty", "£74", "111", "1,400", "30,000", "quid"}
CL = 14
SPIT_LI, SPIT_WORD, SPIT_BADGE = 5, "rid", "THEY PAID £74M?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 12, "missing", "THERE'S ALWAYS A PIECE MISSING"
LABELS = {"smug": "BARGAIN", "facepalm": "OH NO", "wince": "OOF"}
PUNCHW = [(0, "pound"), (2, "screws"), (3, "meatballs"), (4, "pound"), (7, "administration"), (9, "gone"), (10, "furniture"), (12, "missing")]
MBLUE = (0.15, 0.30, 0.60)

SPEC = [
    ("hook", 0, None), ("giant", 1, None), ("kitchen", 2, None), ("rival", 3, None), ("sold", 4, None),
    ("spit", 5, "rid"), ("crash", 6, None), ("admin", 7, None), ("crunch", 8, None), ("closed", 9, None),
    ("waiting", 10, None), ("fair", 11, None), ("moral", 12, None), ("bell", 13, None), ("cheeky", 14, None),
]

def reactions():
    return [
        (W_(4, "pound", 0) + 0.3, W_(4, "pound", 0) + 1.4, "facepalm", 895, 560),
        (W_(7, "administration") + 0.1, W_(7, "administration") + 1.2, "wince", 170, 560),
        (W_(10, "furniture") + 0.05, W_(10, "furniture") + 1.1, "facepalm", 895, 560),
    ]

def flatbox(c, x, y, w=260, h=160, ang=0, label="FLAT-PACK"):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -w / 2, -h / 2, w, h, 6, fill=(0.80, 0.66, 0.45), stroke=INK, lw=7)
    line(c, [(-w / 2, 0), (w / 2, 0)], 4, (0.55, 0.42, 0.25))
    text(c, label, 0, -h / 4 + 10, 30, INK)
    c.restore()

def wardrobe(c, x, base, s=1.0, wonk=0.0):
    c.save(); c.translate(x, base); c.rotate(wonk); c.scale(s, s)
    rrect(c, -130, -420, 260, 420, 6, fill=(0.85, 0.72, 0.52), stroke=INK, lw=8)
    line(c, [(0, -410), (0, -10)], 6, INK)
    circle(c, -18, -220, 8, fill=INK, stroke=None); circle(c, 18, -220, 8, fill=INK, stroke=None)
    c.restore()

def screw(c, x, y, s=1.0, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    circle(c, 0, -30, 16, fill=GREY, stroke=INK, w=5)
    line(c, [(0, -14), (0, 40)], 10, GREY); line(c, [(-8, 0), (8, 8), (-8, 16), (8, 24)], 4, INK)
    c.restore()

def mstore(c, x, base, w=480, h=500, lit=1.0):
    building(c, x, base, w, h, "MFI", sign=MBLUE)
    if lit < 1: rrect(c, x - w / 2 if False else x, base - h, w, h, 0, fill=INK, a=(1 - lit) * 0.5)

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        # action hook: a shop gets slapped with a £1 price tag
        building(c, 300, GROUND, 480, 520, "MFI", sign=MBLUE)
        k = ease(clamp(t / 0.25))
        c.save(); c.translate(lerp(1300, 760, k), 560); c.rotate(-0.2 + 0.1 * math.sin(t * 6))
        rrect(c, -150, -90, 300, 180, 20, fill=GOLD, stroke=INK, lw=8)
        circle(c, -110, 0, 16, fill=WHITE, stroke=INK, w=5)
        text(c, "£1", 20, 35, 120, RED)
        c.restore()
        if k >= 1: hitshake(tm, s0 + 0.25, 22)
        man(c, 760, hip(0.8), 0.8, P(ra=(-150, -120), la=(150, 120)), mouth="scream", brow="worried")
    elif name == "giant":
        floor(c)
        building(c, 300, GROUND, 480, 520, "MFI", sign=MBLUE)
        badge(c, 230, 470, "EST. 1964", ph(t, W_(1, "founded") - s0, 0.25), size=56)
        for j in range(4):
            flatbox(c, 820, GROUND - 90 - j * 165, 260, 150, 0.04 * math.sin(t * 4 + j))
        badge(c, W / 2, 1500, "FLAT-PACK GIANT", ph(t, W_(1, "giant") - s0, 0.25), fill=GOLD, size=70)
    elif name == "kitchen":
        floor(c)
        ts = W_(2, "screws") - s0
        wonk = 0 if t < ts else 0.12 * math.sin((t - ts) * 9) * clamp(1.2 - (t - ts))
        wardrobe(c, 640, GROUND, 1.0, wonk + (0.18 if t > ts + 0.6 else 0))
        man(c, 330, hip(0.9), 0.9, P(ra=(-60, -30), la=(80, 40)), mouth="o" if t > ts else "grin", brow="worried" if t > ts else "raised")
        if t > ts:
            for j in range(3): screw(c, 250 + j * 90, 1000, 0.9, j)
            badge(c, W / 2, 1500, "SCREWS NOT INCLUDED", ph(t, ts, 0.25), fill=RED, col=WHITE, size=56)
            text(c, "?", 640, 560, 160, RED)
    elif name == "rival":
        floor(c)
        building(c, 280, GROUND, 420, 460, "MFI", sign=MBLUE)
        tm_ = W_(3, "meatballs") - s0
        k = ease(clamp(t / 0.5))
        building(c, lerp(1100, 620, k), GROUND, 420, 600, "RIVAL", sign=(0.95, 0.80, 0.15))
        if t > tm_:
            for j in range(7):
                circle(c, 600 + (j * 73) % 380, 380 + ((t - tm_) * 700 + j * 90) % 700, 26, fill=(0.55, 0.32, 0.18), stroke=INK, w=5)
            badge(c, W / 2, 1500, "MEATBALLS", ph(t, tm_, 0.25), fill=GOLD, size=72)
    elif name == "sold":
        floor(c)
        tp = W_(4, "pound") - s0
        building(c, 300, GROUND, 480, 520, "MFI", sign=MBLUE)
        badge(c, 240, 470, "2006", ph(t, 0.05, 0.25), size=60)
        line(c, [(160, 520), (160, 820), (460, 820)], 6, INK)
        line(c, [(180, 560), (260, 640), (340, 700), (440, 800)], 10, RED)
        man(c, 820, hip(0.8), 0.8, P(ra=(-150, -60), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
        if t > tp:
            coin(c, 700, lerp(700, 860, ease(clamp((t - tp) / 0.4))), 50, spin=t * 8)
            stamp(c, "SOLD: £1", W / 2, 1450, clamp((t - tp) / 0.18), size=100); hitshake(tm, s0 + tp + 0.1, 18)
    elif name == "crash":
        floor(c)
        tc = W_(6, "crashed") - s0
        for j in range(3):
            hx = 220 + j * 320
            k = ease(clamp((t - tc - j * 0.1) / 0.3)) if t > tc else 0
            c.save(); c.translate(hx, GROUND); c.rotate(k * (0.5 if j % 2 else -0.5))
            poly(c, [(-110, 0), (-110, -200), (0, -300), (110, -200), (110, 0)], fill=WHITE, stroke=INK, lw=8)
            rrect(c, -30, -110, 60, 110, 4, fill=RED)
            c.restore()
        if t > tc:
            hitshake(tm, s0 + tc + 0.2, 20)
            badge(c, W / 2, 1500, "HOUSING CRASH", ph(t, tc, 0.25), fill=RED, col=WHITE, size=70)
        tn = W_(6, "kitchen") - s0
        if t > tn: badge(c, W / 2, 520, "NEW KITCHEN? NO THANKS", ph(t, tn, 0.25), fill=WHITE, size=50)
    elif name == "admin":
        floor(c)
        ta = W_(7, "administration") - s0
        building(c, 300, GROUND, 480, 520, "MFI", sign=MBLUE)
        badge(c, 230, 470, "NOV 2008", ph(t, 0.05, 0.25), size=58)
        if t > ta: stamp(c, "ADMINISTRATION", W / 2, 1450, clamp((t - ta) / 0.18), size=70, rot=-0.1); hitshake(tm, s0 + ta + 0.1, 18)
    elif name == "crunch":
        floor(c)
        for j in range(5):
            x_ = 140 + j * 200
            k = ease(clamp((t - 0.3 - j * 0.15) / 0.3))
            c.save(); c.translate(x_, GROUND); c.rotate(k * 1.4)
            rrect(c, -60, -260, 120, 260, 4, fill=LGREY, stroke=INK, lw=6)
            c.restore()
        badge(c, W / 2, 560, "FIRST BIG CASUALTY", ph(t, 0.2, 0.25), fill=GOLD, size=64)
        badge(c, W / 2, 1500, "CREDIT CRUNCH", ph(t, W_(8, "crunch") - s0, 0.25), fill=RED, col=WHITE, size=70)
    elif name == "closed":
        floor(c)
        counter(c, W / 2, 560, "", int(111 * clamp(t / 0.9)), " SHOPS", 1.0, size=120, col=MBLUE)
        tj = W_(9, "jobs") - s0
        for j in range(5):
            man(c, 140 + j * 200, hip(0.55), 0.55, P(ra=(-40, -20), la=(40, 20)), mouth="frown" if t > tj else "flat", brow="worried")
        if t > tj:
            stamp(c, "1,400 JOBS GONE", W / 2, 1450, clamp((t - tj) / 0.18), size=76); hitshake(tm, s0 + tj + 0.1, 16)
    elif name == "waiting":
        floor(c)
        counter(c, W / 2, 520, "", int(30000 * clamp(t / 0.9)), "", 1.0, size=130, col=RED)
        badge(c, W / 2, 640, "CUSTOMERS STILL WAITING", ph(t, 0.3, 0.25), fill=WHITE, size=48)
        for j in range(4):
            x_ = 180 + j * 240
            man(c, x_, hip(0.6), 0.6, P(ra=(-30, -20), la=(30, 20), head=math.sin(t * 2 + j) * 6), mouth="flat", brow="worried")
            flatbox(c, x_ + 60, GROUND - 40, 120, 70, 0, "")
        tf = W_(10, "furniture") - s0
        if t > tf: text(c, "?", 540, 900 - 30 * math.sin(t * 6), 140, RED)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        building(c, 540, GROUND, 480, 440, "TRADE KITCHENS", sign=GREEN)
        th = W_(11, "Howdens") - s0
        if t > th: badge(c, W / 2, 1500, "STILL GOING", ph(t, th, 0.25), fill=GREEN, col=WHITE, size=70)
