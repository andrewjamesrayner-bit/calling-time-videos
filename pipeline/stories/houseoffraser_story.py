
# ================= HOUSE OF FRASER story =================
_o = []
for _w in WORDS:
    _w = list(_w)
    if _w[0].lower().startswith("bard"): _w[0] = "barred."
    if _o and _w[0][:1] in ".,%": _o[-1][0] += _w[0]; _o[-1][2] = _w[2]; continue
    _w[0] = {"Moody": "Moody's", "sports": "Sports", "direct": "Direct", "moved": "move"}.get(_w[0], _w[0])
    _o.append(_w)
WORDS[:] = _o
HGREEN = (0.10, 0.35, 0.28)
def bigbn(c, x, y, txt, k, col=RED, size=120):
    if k > 0: text(c, txt, x, y, size * pop(k), col, stroke=INK, sw=12)
def dept(c, x, base, s=1.0, shut=0.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    rrect(c, -300, -560, 600, 560, 8, fill=WHITE, stroke=INK, lw=9)
    poly(c, [(-330, -560), (330, -560), (0, -700)], fill=HGREEN, stroke=INK, lw=9)
    rrect(c, -260, -520, 520, 90, 8, fill=HGREEN, stroke=INK, lw=7)
    text(c, "HOUSE OF FRASER", 0, -475, 46, WHITE)
    for r in range(2):
        for q in range(3):
            rrect(c, -240 + q * 170, -400 + r * 130, 140, 90, 6, fill=(0.78, 0.88, 0.96), stroke=INK, lw=6)
    rrect(c, -70, -150, 140, 150, 4, fill=(0.78, 0.88, 0.96), stroke=INK, lw=6)
    if shut > 0:
        for j in range(3): rrect(c, -70, -150 + j * 50, 140 * shut, 42, 2, fill=GREY, stroke=INK, lw=4)
    c.restore()
def moneybag(c, x, y, s=1.0, label="£90M"):
    c.save(); c.translate(x, y); c.scale(s, s)
    circle(c, 0, 0, 110, fill=(0.85, 0.72, 0.45), stroke=INK, w=8)
    poly(c, [(-40, -100), (40, -100), (60, -150), (-60, -150)], fill=(0.85, 0.72, 0.45), stroke=INK, lw=8)
    text(c, label, 0, 10, 58, INK)
    c.restore()
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "169 YEARS. SOLD IN ONE DAY.", W / 2, 215, 46, INK)
    sp_ = 22
    a_, b_ = "SOLD FOR", "£90M"
    tot = tw(c, a_, 76) + tw(c, b_, 76) + sp_
    x = W / 2 - tot / 2
    text(c, a_, x, 298, 76, INK, align="left"); x += tw(c, a_, 76) + sp_
    text(c, b_, x, 298, 76, RED, align="left")
HL0 = {"barred", "oi", "sold", "walked", "default", "administrators", "cheeky", "rescuer", "park", "fairness"}
GOLDW0 = {"one", "hundred", "sixty-nine", "sixty", "nine", "ninety", "million", "pounds", "eighteen", "forty-nine", "twenty",
          "fifty-nine", "seventeen", "169", "£90", "1849", "2018", "59", "17,000", "£30", "11%", "10th", "thousand", "thirty", "eleven", "percent", "tenth"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 13
SPIT_LI, SPIT_WORD, SPIT_BADGE = 8, "169", "£90M?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 11, "park", "CHECK THE CAR PARK"
LABELS = {"smug": "SNEAKY", "facepalm": "OH NO", "wince": "OOF", "jaw": "WALKED?!"}
PUNCHW = [(0, "90"), (3, "walked"), (5, "default"), (7, "buys"), (9, "Cheeky")]
SPEC = [("hook", 0, None), ("founded", 1, None), ("size", 2, None), ("rescue", 3, None), ("rates", 4, None),
        ("default", 5, None), ("admin", 6, None), ("buy", 7, None), ("spit", 8, None), ("stake", 9, None),
        ("fair", 10, None), ("moral", 11, None), ("bell", 12, None), ("cheeky", 13, None)]
def reactions():
    return [(W_(3, "walked") + 0.05, W_(3, "walked") + 1.1, "jaw", 170, 560),
            (W_(5, "default") + 0.05, W_(5, "default") + 1.1, "facepalm", 170, 560),
            (W_(9, "Cheeky") + 0.05, W_(9, "Cheeky") + 1.0, "smug", 895, 560)]
def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        dept(c, W / 2, GROUND, 0.95)
        counter(c, W / 2, 470, "", 169, " YEARS", clamp(0.4 + t / 0.8), size=110, col=HGREEN)
        ts = W_(0, "Sold") - s0
        if t > ts: stamp(c, "SOLD", W / 2, 760, clamp((t - ts) / 0.18), size=150); hitshake(tm, s0 + ts, 18)
        tn = W_(0, "90") - s0
        if t > tn: bigbn(c, W / 2, 1460, "£90 MILLION", ph(t, tn, 0.3), size=fit(c, "£90 MILLION", 130, 950))
    elif name == "founded":
        floor(c)
        dept(c, W / 2, GROUND, 0.95)
        badge(c, W / 2, 1500, "FOUNDED 1849", ph(t, W_(1, "1849") - s0, 0.25), fill=GOLD, size=80)
        man(c, 140, hip(0.8), 0.8, P(ra=(-60, -30), la=(30, 20)), outfit="tycoon", mouth="grin")
    elif name == "size":
        floor(c)
        for j in range(3): dept(c, 200 + j * 340, GROUND, 0.52)
        counter(c, W / 2, 480, "", 59, " STORES", clamp(t / 0.9), size=110, col=HGREEN)
        tk = W_(2, "17") - s0
        if t > tk: counter(c, W / 2, 1460, "", 17000, " STAFF", clamp((t - tk) / 0.9), size=110, col=RED)
    elif name == "rescue":
        floor(c)
        dept(c, 330, GROUND, 0.8)
        tw_ = W_(3, "walked") - s0
        k = ease(clamp((t - tw_) / 1.0)) if t > tw_ else 0
        man(c, lerp(760, 1180, k), hip(1.0), 1.0, walkpose(t) if k > 0 else P(ra=(-150, -60), la=(30, 20)), outfit="tycoon", mouth="smirk")
        badge(c, W / 2, 470, "RESCUE DEAL", ph(t, 0.1, 0.25), fill=GREEN, col=WHITE, size=70)
        if t > tw_: stamp(c, "WALKED AWAY", W / 2, 1460, clamp((t - tw_) / 0.18), size=fit(c, "WALKED AWAY", 110, 900)); hitshake(tm, s0 + tw_, 16)
    elif name == "rates":
        floor(c)
        dept(c, W / 2, GROUND, 0.85)
        counter(c, W / 2, 470, "£", 30, "M", clamp(t / 1.2), size=140, col=RED)
        badge(c, W / 2, 1500, "BUSINESS RATES A YEAR", ph(t, 0.3, 0.25), fill=GOLD, size=fit(c, "BUSINESS RATES A YEAR", 66, 900))
    elif name == "default":
        floor(c)
        man(c, W / 2, hip(1.1), 1.1, P(ra=(-60, -30), la=(30, 20)), outfit="tycoon", mouth="flat", brow="worried", sweat=1)
        badge(c, W / 2, 470, "RATINGS AGENCY SAYS...", ph(t, 0.05, 0.25), fill=WHITE, size=fit(c, "RATINGS AGENCY SAYS...", 64, 900))
        td = W_(5, "default") - s0
        if t > td: stamp(c, "TECHNICAL DEFAULT", W / 2, 1460, clamp((t - td) / 0.18), size=fit(c, "TECHNICAL DEFAULT", 100, 920)); hitshake(tm, s0 + td, 16)
    elif name == "admin":
        floor(c)
        calendar(c, W / 2, 560, "10 AUG", ph(t, 0.05, 0.3))
        dept(c, W / 2, GROUND, 0.6)
        badge(c, W / 2, 1500, "EY CALLED IN", ph(t, W_(6, "Administrators") - s0, 0.25), fill=RED, col=WHITE, size=80)
    elif name == "buy":
        floor(c)
        dept(c, 330, GROUND, 0.8)
        k = ease(clamp(t / 0.5))
        man(c, lerp(1200, 820, k), hip(1.0), 1.0, walkpose(t) if k < 1 else P(ra=(-150, -60), la=(30, 20)), outfit="tycoon", mouth="grin", brow="sly")
        moneybag(c, lerp(1100, 700, k), 1000, 0.8)
        badge(c, W / 2, 470, "SAME DAY", ph(t, 0.1, 0.25), fill=GOLD, size=76)
        tb = W_(7, "buys") - s0
        if t > tb: stamp(c, "SOLD", 330, 700, clamp((t - tb) / 0.18), size=140); hitshake(tm, s0 + tb, 16)
        tn = W_(7, "90") - s0
        if t > tn: bigbn(c, W / 2, 1460, "£90M", ph(t, tn, 0.3), size=150)
    elif name == "stake":
        floor(c)
        man(c, 300, hip(1.0), 1.0, P(ra=(-150, -60), la=(30, 20)), outfit="tycoon", mouth="grin", brow="sly")
        cx, cy, r = 740, 880, 190
        circle(c, cx, cy, r, fill=WHITE, stroke=INK, w=9)
        a1 = 2 * math.pi * 0.11 * ease(clamp((t - 0.2) / 0.8))
        if a1 > 0:
            c.save(); c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + a1); c.close_path()
            setc(c, RED); c.fill_preserve(); setc(c, INK); c.set_line_width(7); c.stroke(); c.restore()
        badge(c, W / 2, 1300, "ALREADY OWNED 11%", ph(t, W_(9, "11") - s0, 0.25), fill=GOLD, size=fit(c, "ALREADY OWNED 11%", 70, 900))
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        for j in range(5):
            man(c, 140 + j * 200, hip(0.8), 0.8, walkpose(t + j * 0.3), outfit="worker", mouth="smile")
        badge(c, W / 2, 1500, "17,000 STAFF TRANSFER", ph(t, W_(10, "17") - s0, 0.25), fill=GREEN, col=WHITE, size=fit(c, "17,000 STAFF TRANSFER", 66, 900))
