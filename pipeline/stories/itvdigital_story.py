
# ================= ITV DIGITAL story =================
_o = []
for _w in WORDS:
    _w = list(_w)
    if _w[0].lower().startswith("bard"): _w[0] = "barred."
    _w[0] = {"Loves": "Clubs", "Lester": "Leicester", "Pirates": "pirates", "Against": "against", "But": "So", "PayTV": "pay TV"}.get(_w[0], _w[0])
    if _o and _o[-1][0].lower() == "free" and _w[0].lower().startswith("view"): _o[-1][0] = "Freeview" + _w[0][4:]; _o[-1][2] = _w[2]; continue
    _o.append(_w)
WORDS[:] = _o
TVBLUE = (0.18, 0.32, 0.62)
def telly(c, x, y, s=1.0, on=True, label="", static=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -230, -170, 460, 340, 30, fill=(0.35, 0.28, 0.22), stroke=INK, lw=9)
    rrect(c, -190, -135, 330, 270, 20, fill=(0.55, 0.75, 0.45) if on else (0.25, 0.27, 0.3), stroke=INK, lw=7)
    if static > 0:
        import random as _r
        rr = _r.Random(int(t * 20))
        for j in range(60):
            rrect(c, -185 + rr.random() * 310, -130 + rr.random() * 255, 14, 6, 1, fill=WHITE, a=static)
    if label: text(c, label, -25, 20, 56, WHITE, stroke=INK, sw=8)
    for j in range(3): circle(c, 185, -90 + j * 70, 16, fill=GOLD, stroke=INK, w=5)
    line(c, [(-150, 170), (-180, 230)], 10); line(c, [(150, 170), (180, 230)], 10)
    c.restore()
def aerial(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    line(c, [(0, 0), (0, -300)], 12)
    for j in range(5): line(c, [(-110 + j * 10, -280 + j * 45), (110 - j * 10, -280 + j * 45)], 9)
    c.restore()
def football(c, x, y, r=50, spin=0.0):
    circle(c, x, y, r, fill=WHITE, stroke=INK, w=7)
    c.save(); c.translate(x, y); c.rotate(spin)
    pts = [(math.cos(a * 2 * math.pi / 5 - math.pi / 2) * r * 0.38, math.sin(a * 2 * math.pi / 5 - math.pi / 2) * r * 0.38) for a in range(5)]
    poly(c, pts, fill=INK)
    for (px, py) in pts: line(c, [(px, py), (px * 2.5, py * 2.5)], 4)
    c.restore()
def smartcard(c, x, y, s=1.0, rot=0.0, fake=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -130, -80, 260, 160, 16, fill=(0.85, 0.2, 0.2) if fake else TVBLUE, stroke=INK, lw=7)
    rrect(c, -95, -35, 60, 46, 6, fill=GOLD, stroke=INK, lw=4)
    if fake: text(c, "FAKE", 50, 20, 44, WHITE, stroke=INK, sw=6)
    c.restore()
def bigbn(c, x, y, txt, k, col=RED, size=120):
    if k > 0: text(c, txt, x, y, size * pop(k), col, stroke=INK, sw=12)
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "ITV DIGITAL'S FOOTBALL DEAL", W / 2, 215, 48, INK)
    sp_ = 22
    tot = tw(c, "£315M", 76) + tw(c, "FOR 1,000 FANS", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£315M", x, 298, 76, RED, align="left"); x += tw(c, "£315M", 76) + sp_
    text(c, "FOR 1,000 FANS", x, 298, 76, INK, align="left")
HL0 = {"barred", "oi", "nobody", "pirates", "cracked", "fake", "bust", "lost", "watching", "administration", "free"}
GOLDW0 = {"three", "hundred", "fifteen", "million", "pounds", "thousand", "ninety-eight", "nineteen", "years", "one",
          "two", "ninety-five", "four", "march", "freeview"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 12
SPIT_LI, SPIT_WORD, SPIT_BADGE = 5, "owing", "STILL OWED?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 10, "watching", "CHECK SOMEONE'S WATCHING"
LABELS = {"smug": "TOLD YOU", "facepalm": "OH NO", "wince": "OOF", "jaw": "1,000?!"}
PUNCHW = [(0, "million"), (2, "million"), (3, "thousand"), (4, "cracked"), (6, "lost"), (9, "Freeview")]
SPEC = [("hook", 0, None), ("launch", 1, None), ("deal", 2, None), ("viewers", 3, None), ("pirates", 4, None),
        ("spit", 5, None), ("court", 6, None), ("clubs", 7, None), ("sky", 8, None),
        ("fair", 9, None), ("moral", 10, None), ("bell", 11, None), ("cheeky", 12, None)]
def reactions():
    return [(W_(3, "viewers") + 0.05, W_(3, "viewers") + 1.1, "jaw", 895, 560),
            (W_(6, "lost") + 0.05, W_(6, "lost") + 1.1, "facepalm", 170, 560),
            (W_(7, "administration") + 0.1, W_(7, "administration") + 1.1, "wince", 895, 560)]
def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        telly(c, W / 2, 800, 1.3, label="")
        football(c, lerp(-80, W / 2 - 20, ease(clamp(t / 0.5))), lerp(400, 790, ease(clamp(t / 0.5))), 70, t * 9)
        if t > 0.5: hitshake(tm, s0 + 0.5, 16)
        for j in range(12):
            tt = 0.6 + j * 0.06
            if t > tt:
                k = ease(clamp((t - tt) / 0.5))
                note(c, lerp(W / 2, 140 + (j * 97) % 800, k), lerp(800, 1000 + (j % 4) * 70, k), 1.1, ang=math.sin(j) * 0.7 + k * 2)
        bigbn(c, W / 2, 1470, "£315M", ph(t, W_(0, "million") - s0, 0.3))
        tn = W_(0, "nobody") - s0
        if t > tn: stamp(c, "NOBODY WATCHED", W / 2, 520, clamp((t - tn) / 0.18), size=fit(c, "NOBODY WATCHED", 90, 900))
    elif name == "launch":
        floor(c)
        badge(c, 250, 470, "1998", ph(t, 0.05, 0.25), size=64)
        aerial(c, 820, 820, 1.0)
        for j in range(3):
            kk = clamp((t * 1.5 - j * 0.3) % 1.0)
            c.save(); c.arc(820, 540, 60 + kk * 160, -2.4, -0.7); setc(c, BLUE, 1 - kk); c.set_line_width(8); c.stroke(); c.restore()
        man(c, 200, hip(1.0), 1.0, P(ra=(-130, -60), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
        man(c, 500, hip(0.9), 0.9, P(ra=(-130, -60), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
        text(c, "CARLTON", 200, 1170, 40, INK); text(c, "GRANADA", 500, 1170, 40, INK)
        badge(c, W / 2, 1500, "PAY TV, VIA YOUR AERIAL", ph(t, d * 0.35, 0.25), fill=GOLD, size=fit(c, "PAY TV, VIA YOUR AERIAL", 64, 900))
    elif name == "deal":
        floor(c)
        man(c, 300, hip(1.0), 1.0, P(ra=(-90, -10), la=(30, 20)), outfit="tycoon", mouth="grin")
        k = ease(clamp((t - 0.2) / 0.6))
        for j in range(10):
            kk = ease(clamp((t - 0.2 - j * 0.07) / 0.5))
            if kk > 0: note(c, lerp(360, 760, kk), lerp(820, 700 + 30 * math.sin(j), kk) - 80 * math.sin(kk * math.pi), 1.0, ang=kk * 3)
        football(c, 800, 1060, 60, t * 2)
        bigbn(c, W / 2, 1470, "£315M", ph(t, W_(2, "million") - s0, 0.3))
        badge(c, W / 2, 470, "FOOTBALL LEAGUE RIGHTS", ph(t, 0.1, 0.25), fill=WHITE, size=fit(c, "FOOTBALL LEAGUE RIGHTS", 60, 900))
    elif name == "viewers":
        floor(c)
        badge(c, W / 2, 450, "FOREST v BRADFORD", ph(t, 0.05, 0.25), fill=WHITE, size=60)
        telly(c, 330, 830, 0.8, label="")
        football(c, 300, 820, 30, t * 3)
        man(c, 790, hip(0.8), 0.8, P(ra=(-40, -20), la=(40, 20)), mouth="flat", eyes="half")
        circle(c, 860, 650, 46, fill=WHITE, stroke=INK, w=6); text(c, "zzz", 860, 664, 36, INK)
        tv = W_(3, "thousand") - s0
        if t > tv:
            bigbn(c, W / 2, 1470, "1,000 VIEWERS", ph(t, tv, 0.3), size=fit(c, "1,000 VIEWERS", 120, 950)); hitshake(tm, s0 + tv, 16)
    elif name == "pirates":
        floor(c)
        man(c, 300, hip(1.0), 1.0, P(ra=(-140, -100), la=(30, 20)), mouth="grin", brow="sly", eyes="half")
        poly(c, [(220, 560), (380, 560), (300, 500)], fill=INK)   # tricorn hat
        circle(c, 300, 560 - 6, 1, fill=INK)
        smartcard(c, 520, 620, 0.8, -0.2)
        tk = W_(4, "cracked") - s0
        if t > tk:
            line(c, [(470, 560), (520, 620), (500, 680)], 6, RED); hitshake(tm, s0 + tk, 14)
        for j in range(14):
            kk = ease(clamp((t - d * 0.5 - j * 0.05) / 0.4))
            if kk > 0: smartcard(c, 620 + (j % 4) * 90, 760 + (j // 4) * 90, 0.45 * kk, 0.3 * math.sin(j), fake=True)
        badge(c, W / 2, 1500, "~100,000 FAKE CARDS", ph(t, W_(4, "thousand") - s0, 0.25), fill=RED, col=WHITE, size=fit(c, "~100,000 FAKE CARDS", 72, 900))
    elif name == "court":
        floor(c)
        hd = man(c, W / 2, hip(1.0), 1.0, P(ra=(-140, -150), la=(30, 20)), mouth="flat", brow="angry")
        hx, hy = hd["head"]; rrect(c, hx - 75, hy - 80, 150, 60, 28, fill=WHITE, stroke=INK, lw=6)   # wig
        rrect(c, 300, 820, 480, 300, 10, fill=(0.45, 0.3, 0.18), stroke=INK, lw=9)
        tg = W_(6, "writing") - s0
        if t > tg:
            c.save(); c.translate(820, 1000); c.rotate(0.1)
            rrect(c, -110, -140, 220, 280, 8, fill=WHITE, stroke=INK, lw=6); text(c, "GUARANTEE", 0, -90, 30, INK)
            text(c, "?", 0, 50, 140, RED); c.restore()
        tl = W_(6, "lost") - s0
        if t > tl: stamp(c, "LEAGUE LOST", W / 2, 1460, clamp((t - tl) / 0.18), size=100); hitshake(tm, s0 + tl, 16)
    elif name == "clubs":
        floor(c)
        for j, nm in enumerate(["BRADFORD", "BARNSLEY", "LEICESTER"]):
            x = 210 + j * 330
            kk = ease(clamp((t - 0.2 - j * 0.35) / 0.4))
            man(c, x, hip(0.8), 0.8, P(ra=(-30, -20), la=(30, 20)), mouth="frown", brow="worried", sweat=kk)
            if kk > 0: badge(c, x, 1180, nm, kk, fill=WHITE, size=40)
        ta = W_(7, "administration") - s0
        if t > ta: stamp(c, "ADMINISTRATION", W / 2, 1460, clamp((t - ta) / 0.18), size=fit(c, "ADMINISTRATION", 100, 900))
    elif name == "sky":
        floor(c)
        telly(c, W / 2, 800, 1.1, label="")
        football(c, W / 2 - 20, 800, 50, t * 3)
        bigbn(c, W / 2, 1470, "£95M / 4 YRS", ph(t, W_(8, "million") - s0, 0.3), size=fit(c, "£95M / 4 YRS", 120, 950))
        badge(c, W / 2, 470, "NEW DEAL", ph(t, 0.1, 0.25), fill=GOLD, size=70)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        aerial(c, 250, 1000, 0.9)
        telly(c, 680, 860, 0.9, label="")
        tf = W_(9, "Freeview") - s0
        if t > tf: stamp(c, "FREE!", 680, 850, clamp((t - tf) / 0.18), col=GREEN, size=120)
        badge(c, W / 2, 1500, "FREEVIEW, OCT 2002", ph(t, max(0.3, tf), 0.25), fill=GREEN, col=WHITE, size=fit(c, "FREEVIEW, OCT 2002", 70, 900))
