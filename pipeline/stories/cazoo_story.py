
# ================= CAZOO story =================
_o = []
for _w in WORDS:
    _w = list(_w)
    if _w[0].lower().startswith("bard"): _w[0] = "barred."
    _w[0] = re.sub(r'(?i)^(kazoo|cazu|ka-zoo|cazzoo)', 'Cazoo', _w[0])
    _w[0] = re.sub(r"^(Zu|Zoo)\S*", "Zoopla", _w[0]).replace("Eberton", "Everton").replace("Lovefilm", "LoveFilm")
    if _o and (_w[0].startswith(".") or _w[0].startswith("%")): _o[-1][0] += _w[0]; _o[-1][2] = _w[2]; continue
    _o.append(_w)
WORDS[:] = _o
TEAL = (0.10, 0.55, 0.60)
def bigbn(c, x, y, txt, k, col=RED, size=120):
    if k > 0: text(c, txt, x, y, size * pop(k), col, stroke=INK, sw=12)
def house(c, x, base, s=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    rrect(c, -150, -260, 300, 260, 4, fill=WHITE, stroke=INK, lw=8)
    poly(c, [(-180, -260), (0, -400), (180, -260)], fill=RED, stroke=INK, lw=8)
    rrect(c, -40, -130, 80, 130, 4, fill=GOLD, stroke=INK, lw=6)
    c.restore()
def phone(c, x, y, s=1.0, label="BUY"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -170, 180, 340, 24, fill=INK)
    rrect(c, -75, -145, 150, 280, 12, fill=WHITE)
    rrect(c, -55, 40, 110, 60, 12, fill=TEAL); text(c, label, 0, 82, 36, WHITE)
    c.restore()
def shirt(c, x, y, col, label, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-60, -90), (-130, -50), (-105, 0), (-70, -20), (-70, 100), (70, 100), (70, -20), (105, 0), (130, -50), (60, -90), (25, -70), (-25, -70)], fill=col, stroke=INK, lw=6)
    text(c, label, 0, 25, 30, WHITE, stroke=INK, sw=5)
    c.restore()
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "A CAR WEBSITE WORTH", W / 2, 215, 50, INK)
    sp_ = 22
    tot = tw(c, "$7BN", 76) + tw(c, "...THEN BUST", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "$7BN", x, 298, 76, RED, align="left"); x += tw(c, "$7BN", 76) + sp_
    text(c, "...THEN BUST", x, 298, 76, INK, align="left")
HL0 = {"barred", "oi", "gone", "fishing", "losses", "down", "administration", "owed", "haywire", "profit", "soared"}
GOLDW0 = {"seven", "billion", "dollars", "three", "years", "twenty", "eighteen", "twenty-one", "twenty-two", "twenty-three", "twenty-four",
          "one", "point", "pounds", "hundred", "four", "million", "ninety-eight", "percent", "two", "fifty-nine", "may"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 12
SPIT_LI, SPIT_WORD, SPIT_BADGE = 8, "pounds", "£259M OWED?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 10, "profit", "SELL FOR A PROFIT"
LABELS = {"smug": "TOLD YOU", "facepalm": "FISHING?!", "wince": "OOF", "jaw": "HOW MUCH?!"}
PUNCHW = [(0, "gone"), (3, "billion"), (4, "fishing"), (5, "Losses"), (6, "percent"), (7, "Administration")]
SPEC = [("hook", 0, None), ("founder", 1, None), ("idea", 2, None), ("float", 3, None), ("sponsors", 4, None),
        ("losses", 5, None), ("shares", 6, None), ("admin", 7, None), ("spit", 8, None),
        ("fair", 9, None), ("moral", 10, None), ("bell", 11, None), ("cheeky", 12, None)]
def reactions():
    return [(W_(4, "fishing") + 0.05, W_(4, "fishing") + 1.1, "facepalm", 170, 560),
            (W_(5, "million") + 0.05, W_(5, "million") + 1.1, "jaw", 895, 560),
            (W_(6, "percent") + 0.1, W_(6, "percent") + 1.1, "wince", 895, 560)]
def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        k = clamp(t / 1.2)
        car(c, lerp(-250, 1350, k), GROUND - 90, 1.3)
        bigbn(c, W / 2, 700, "$7BN", ph(t, 0.05, 0.3), col=GREEN, size=170)
        hitshake(tm, s0 + 0.3, 16)
        tg = W_(0, "gone") - s0
        if t > tg: stamp(c, "GONE", W / 2, 1460, clamp((t - tg) / 0.18), size=130); hitshake(tm, s0 + tg, 20)
    elif name == "founder":
        floor(c)
        badge(c, 250, 470, "2018", ph(t, 0.05, 0.25), size=64)
        man(c, 330, hip(1.0), 1.0, P(ra=(-150, -110), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
        tz = W_(1, "Zoopla") - s0; tl = W_(1, "Love") - s0
        badge(c, 760, 650, "PROPERTY SITE", ph(t, tz, 0.25), fill=GOLD, size=46, rot=0.05)
        badge(c, 760, 820, "DVD RENTALS", ph(t, tl, 0.25), fill=GOLD, size=46, rot=-0.05)
        badge(c, W / 2, 1500, "SERIAL FOUNDER", ph(t, d * 0.6, 0.25), fill=TEAL, col=WHITE, size=72)
    elif name == "idea":
        floor(c)
        phone(c, 200, 700, 1.0)
        house(c, 820, GROUND, 0.9)
        td = W_(2, "drive") - s0
        k = ease(clamp((t - 0.6) / max(0.5, td - 0.6)))
        car(c, lerp(260, 600, k), GROUND - 60, 0.8)
        if t > td: badge(c, W / 2, 1500, "DELIVERED!", ph(t, td, 0.25), fill=GREEN, col=WHITE, size=80)
    elif name == "float":
        floor(c)
        badge(c, 250, 470, "2021", ph(t, 0.05, 0.25), size=64)
        building(c, 300, GROUND, 480, 520, "NEW YORK", sign=(0.12, 0.2, 0.42), k=0.0, t=t)
        td = W_(3, "billion") - s0
        if t > td:
            counter(c, W / 2, 1460, "$", int(7 * clamp((t - td) / 0.5)), "BN", 1.0, size=150, col=GREEN); hitshake(tm, s0 + td, 16)
        for j in range(8):
            if t > td + j * 0.06: note(c, 200 + (j * 131) % 700, lerp(380, 520 + (j % 3) * 80, ease(clamp((t - td - j * 0.06) / 0.5))), 1.0, ang=j)
    elif name == "sponsors":
        floor(c)
        te = W_(4, "Everton") - s0; ta = W_(4, "Villa") - s0; tdz = W_(4, "Darts") - s0; tsn = W_(4, "Snooker") - s0; tf = W_(4, "fishing") - s0
        if t > te: shirt(c, 220, 560, (0.15, 0.3, 0.7), "SPONSOR", pop(ph(t, te, 0.25)))
        if t > ta: shirt(c, 520, 560, (0.5, 0.1, 0.25), "SPONSOR", pop(ph(t, ta, 0.25)))
        if t > tdz:
            k = pop(ph(t, tdz, 0.25)); circle(c, 830, 560, 110 * k, fill=INK, stroke=INK, w=6); circle(c, 830, 560, 70 * k, fill=RED, stroke=None); circle(c, 830, 560, 25 * k, fill=GREEN, stroke=None)
        if t > tsn:
            k = pop(ph(t, tsn, 0.25))
            for j, col in enumerate((RED, RED, INK, (0.1, 0.4, 0.8))): circle(c, 250 + j * 70, 900, 32 * k, fill=col, stroke=INK, w=4)
        if t > tf:
            k = ease(clamp((t - tf) / 0.4))
            man(c, 760, hip(0.75), 0.75, P(ra=(-130, -80), la=(30, 20)), mouth="grin")
            line(c, [(800, 760), (1000, 560)], 7, INK); line(c, [(1000, 560), (1000, lerp(560, 1080, k))], 3, INK)
            stamp(c, "EVEN FISHING", W / 2, 1460, clamp((t - tf) / 0.18), size=96)
    elif name == "losses":
        floor(c)
        badge(c, 250, 470, "2022", ph(t, 0.05, 0.25), size=64)
        ts = W_(5, "Sales") - s0; tl = W_(5, "Losses") - s0
        if t > ts: badge(c, W / 2, 700, "SALES £1.3BN", ph(t, ts, 0.25), fill=GREEN, col=WHITE, size=80)
        if t > tl:
            counter(c, W / 2, 1000, "-£", int(704 * clamp((t - tl) / 0.8)), "M", 1.0, size=140)
            if t > tl + 0.8: hitshake(tm, s0 + tl + 0.8, 18)
    elif name == "shares":
        floor(c)
        rrect(c, 140, 500, 800, 560, 16, fill=WHITE, stroke=INK, lw=8)
        k = ease(clamp(t / 1.2))
        pts = [(200, 560), (420, 600), (600, lerp(600, 900, k)), (880, lerp(600, 1020, k))]
        line(c, pts, 14, RED)
        tp = W_(6, "percent") - s0
        if t > tp: bigbn(c, W / 2, 1460, "-98%", ph(t, tp, 0.3), size=160); hitshake(tm, s0 + tp, 18)
    elif name == "admin":
        floor(c)
        badge(c, 250, 470, "MAY 2024", ph(t, 0.05, 0.25), size=58)
        car(c, W / 2, GROUND - 90, 1.4)
        ta = W_(7, "Administration") - s0
        if t > ta:
            stamp(c, "ADMINISTRATION", W / 2, 1460, clamp((t - ta) / 0.18), size=fit(c, "ADMINISTRATION", 100, 920)); hitshake(tm, s0 + ta, 20)
            rrect(c, 360, 640, 360, 150, 10, fill=WHITE, stroke=INK, lw=7); text(c, "FOR SALE", 540, 735, 58, RED)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        tr = W_(9, "rates") - s0
        if t > tr:
            k = ease(clamp((t - tr) / 0.5)); line(c, [(200, 1000), (420, lerp(1000, 640, k))], 16, RED)
            text(c, "INTEREST RATES", 310, 1080, 40, INK)
        th = W_(9, "haywire") - s0
        if t > th:
            car(c, 760 + 30 * math.sin(t * 20), 900, 0.8)
            badge(c, W / 2, 1500, "USED CAR MARKET CHAOS", ph(t, th, 0.25), fill=GOLD, size=fit(c, "USED CAR MARKET CHAOS", 60, 900))
