
# ================= ROYAL MAIL story =================
_o = []
for _w in WORDS:
    _w = list(_w)
    if _w[0].lower().startswith("bard"): _w[0] = "barred."
    if _o and (_w[0].startswith(".") or _w[0].startswith("%")): _o[-1][0] += _w[0]; _o[-1][2] = _w[2]; continue
    _w[0] = {"Dave": "day", "Trading.": "trading.", "had": "hit"}.get(_w[0], _w[0])
    if _w[0] == "in" and _o and _o[-1][0] == "froth": _w[0] = "and"
    _o.append(_w)
WORDS[:] = _o
PRED = (0.82, 0.10, 0.12)
def postbox(c, x, base, s=1.0, k=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    rrect(c, -130, -520, 260, 520, 40, fill=PRED, stroke=INK, lw=9)
    c.arc(0, -470, 130, math.pi, 0); setc(c, PRED); c.fill_preserve(); setc(c, INK); c.set_line_width(9); c.stroke()
    rrect(c, -90, -400, 180, 26, 8, fill=INK)
    rrect(c, -70, -320, 140, 90, 8, fill=WHITE, stroke=INK, lw=6); text(c, "POST", 0, -262, 40, INK)
    rrect(c, -150, -20, 300, 30, 6, fill=INK)
    c.restore()
def pstamp(c, x, y, s, label, col=PRED, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -110, -140, 220, 280, 4, fill=WHITE, stroke=INK, lw=6)
    for j in range(9):
        for (px, py) in ((-110 + j * 27.5, -140), (-110 + j * 27.5, 140)): circle(c, px, py, 7, fill=BG, stroke=None)
    rrect(c, -85, -115, 170, 230, 4, fill=col)
    text(c, label, 0, 20, 64 if len(label) < 5 else 46, WHITE, stroke=INK, sw=8)
    c.restore()
def chart(c, k, up=0.6, col=GREEN):
    rrect(c, 140, 500, 800, 560, 16, fill=WHITE, stroke=INK, lw=8)
    pts = [(200, 960), (420, 930), (600, lerp(930, 930 - 380 * up, ease(clamp(k * 1.3)))), (880, lerp(930, 900 - 420 * up, ease(k)))]
    line(c, pts[:2 + int(k > 0.05) + int(k > 0.5)], 14, col)
def bigbn(c, x, y, txt, k, col=RED, size=120):
    if k > 0: text(c, txt, x, y, size * pop(k), col, stroke=INK, sw=12)
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "ROYAL MAIL SALE MISSED", W / 2, 215, 50, INK)
    sp_ = 22
    tot = tw(c, "£750M", 76) + tw(c, "ON DAY ONE", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£750M", x, 298, 76, RED, align="left"); x += tw(c, "£750M", 76) + sp_
    text(c, "ON DAY ONE", x, 298, 76, INK, align="left")
HL0 = {"barred", "oi", "missed", "froth", "speculation", "better", "loved", "stamps", "up", "shot"}
GOLDW0 = {"seven", "hundred", "fifty", "million", "pounds", "sixty", "percent", "three", "thirty", "pence", "two", "billion",
          "twenty-four", "thirty-eight", "five", "six", "fifteen", "months", "october", "twenty", "thirteen", "one", "point"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 12
SPIT_LI, SPIT_WORD, SPIT_BADGE = 5, "owners", "£750M TO THEM?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 10, "price", "PUT THE PRICE UP"
LABELS = {"smug": "TOLD YOU", "facepalm": "OH NO", "wince": "OOF", "jaw": "HOW MUCH?!"}
PUNCHW = [(0, "million"), (2, "pence"), (3, "times"), (4, "shot"), (6, "pence"), (8, "froth")]
SPEC = [("hook", 0, None), ("sale", 1, None), ("price", 2, None), ("demand", 3, None), ("jump", 4, None),
        ("spit", 5, None), ("peak", 6, None), ("nao", 7, None), ("froth", 8, None),
        ("fair", 9, None), ("moral", 10, None), ("bell", 11, None), ("cheeky", 12, None)]
def reactions():
    return [(W_(3, "times") + 0.05, W_(3, "times") + 1.1, "jaw", 895, 560),
            (W_(4, "percent") + 0.05, W_(4, "percent") + 1.1, "facepalm", 170, 560),
            (W_(7, "value") + 0.1, W_(7, "value") + 1.1, "wince", 895, 560)]
def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        postbox(c, 300, GROUND, 1.0)
        for j in range(16):
            tt = 0.05 + j * 0.05
            if t > tt:
                k = ease(clamp((t - tt) / 0.5))
                note(c, lerp(330, 200 + (j * 113) % 760, k), lerp(720, 420 + (j % 5) * 90, k), 1.2, ang=math.sin(j) * 0.7 + k * 2)
        hitshake(tm, s0 + 0.3, 16)
        tb = W_(0, "million") - s0
        bigbn(c, W / 2, 1460, "£750M", ph(t, tb, 0.3))
        tm_ = W_(0, "missed") - s0
        if t > tm_: stamp(c, "MISSED", 780, 980, clamp((t - tm_) / 0.18), size=90)
    elif name == "sale":
        floor(c)
        badge(c, 250, 470, "OCT 2013", ph(t, 0.05, 0.25), size=58)
        man(c, 260, hip(1.0), 1.0, P(ra=(-100, -40), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
        rrect(c, 160, 560, 200, 70, 10, fill=(0.12, 0.2, 0.42), stroke=INK, lw=6); text(c, "GOV", 260, 597, 44, WHITE)
        k = ease(clamp((t - 0.3) / 0.8))
        cx, cy, r = 760, 780, 200
        circle(c, cx, cy, r, fill=WHITE, stroke=INK, w=9)
        c.move_to(cx, cy); c.arc(cx, cy, r - 5, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.6 * k); c.close_path(); setc(c, PRED); c.fill()
        circle(c, cx, cy, r, stroke=INK, w=9)
        if k > 0.5: text(c, "60%", cx, cy + 25, 90, WHITE, stroke=INK, sw=10)
        badge(c, W / 2, 1500, "SOLD OFF", ph(t, d * 0.5, 0.25), fill=GOLD, size=80)
    elif name == "price":
        floor(c)
        tp = W_(2, "pence") - s0
        pstamp(c, W / 2, 760, pop(ph(t, max(0.05, tp - 0.3), 0.3)), "330p", rot=-0.05)
        if t > tp: hitshake(tm, s0 + tp, 14)
        tb = W_(2, "billion") - s0
        badge(c, W / 2, 1500, "≈ £2BN RAISED", ph(t, tb, 0.25), fill=GREEN, col=WHITE, size=72)
    elif name == "demand":
        floor(c)
        for j in range(7):
            kk = ease(clamp((t - 0.05 - j * 0.08) / 0.3))
            man(c, lerp(1250, 140 + j * 135, kk), hip(0.62), 0.62, walkpose(t + j) if kk < 1 else P(ra=(-160, -130), la=(160, 130)), outfit="tycoon", mouth="grin")
        tt = W_(3, "times") - s0
        if t > tt:
            stamp(c, "24x DEMAND", W / 2, 1460, clamp((t - tt) / 0.18), size=100); hitshake(tm, s0 + tt, 16)
        badge(c, W / 2, 480, "BIG INVESTORS", ph(t, 0.2, 0.25), fill=GOLD, size=64)
    elif name == "jump":
        floor(c)
        badge(c, 250, 450, "DAY ONE", ph(t, 0.05, 0.25), size=58)
        ts = W_(4, "shot") - s0
        chart(c, clamp((t - ts) / 0.6) if t > ts else 0, up=0.7)
        tp = W_(4, "percent") - s0
        if t > tp: bigbn(c, W / 2, 1460, "+38%", ph(t, tp, 0.3), col=GREEN, size=150); hitshake(tm, s0 + tp, 18)
    elif name == "peak":
        floor(c)
        chart(c, clamp(t / 1.0), up=1.0)
        badge(c, 250, 450, "5 MONTHS LATER", ph(t, 0.05, 0.25), size=52)
        tp = W_(6, "pence") - s0
        if t > tp: bigbn(c, W / 2, 1460, "615p", ph(t, tp, 0.3), col=GREEN, size=150)
    elif name == "nao":
        floor(c)
        c.save(); c.translate(W / 2, 780); c.rotate(-0.04)
        rrect(c, -290, -320, 580, 640, 18, fill=WHITE, stroke=INK, lw=9)
        text(c, "AUDITORS'", 0, -240, 50, INK); text(c, "REPORT", 0, -180, 50, INK)
        for j in range(5): line(c, [(-220, -90 + j * 70), (220, -90 + j * 70)], 6, GREY)
        c.restore()
        tv = W_(7, "better") - s0
        if t > tv: stamp(c, "COULD DO BETTER", W / 2, 1460, clamp((t - tv) / 0.18), size=fit(c, "COULD DO BETTER", 86, 900))
    elif name == "froth":
        pub_bg(c)
        tf = W_(8, "froth") - s0
        k = ease(clamp((t - tf) / 0.6)) if t > tf else 0
        pint(c, W / 2, 900, 2.0, 0.6)
        for j in range(12):
            circle(c, W / 2 - 120 + (j % 6) * 48, 640 - k * (60 + (j // 6) * 70) - 20 * math.sin(j + t * 4), 40 + 10 * (j % 3), fill=WHITE, stroke=INK, w=5)
        badge(c, W / 2, 1500, "'FROTH & SPECULATION'", ph(t, tf, 0.25), fill=GOLD, size=fit(c, "'FROTH & SPECULATION'", 64, 900))
        badge(c, W / 2, 450, "THE MINISTER SAID", ph(t, 0.1, 0.25), fill=WHITE, size=56)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        postbox(c, 280, GROUND, 0.8)
        for j in range(3):
            kk = ease(clamp((t - 0.4 - j * 0.25) / 0.4))
            if kk > 0: pstamp(c, 640 + j * 120, 820 - j * 40, 0.55 * kk, "1st", rot=0.1 * j)
        badge(c, W / 2, 1500, "GOV KEPT A £1.7BN STAKE", ph(t, d * 0.45, 0.25), fill=GOLD, size=fit(c, "GOV KEPT A £1.7BN STAKE", 60, 900))
