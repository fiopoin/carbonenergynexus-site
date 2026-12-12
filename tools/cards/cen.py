# Carbon Energy Nexus: "The Element". A lab journal page over a faint hexagon lattice. The big number sits in a
# periodic table tile, versus is a reaction (A -> B), the timeline is a chain of bonded rings, the question an equilibrium.
import math
from PIL import Image, ImageDraw
from .common import *

R = "."
SERIF, SERIFB, SANS, SANSM, SANSB = (f"{R}/tools/fonts/{n}.ttf" for n in
    ("SourceSerif4-SemiBold", "SourceSerif4-Bold", "IBMPlexSans-Regular", "IBMPlexSans-Medium", "IBMPlexSans-SemiBold"))
LOGO = {True: logo_crop(f"{R}/brand/cen-lockup-white-1200.png"), False: logo_crop(f"{R}/brand/cen-lockup-light-1200.png")}
MARK = {True: logo_crop(f"{R}/brand/cen-mark-white-400.png"), False: logo_crop(f"{R}/brand/cen-mark-dark-400.png")}
G, VOLT, EMBER, AQ, WAT, NEXUS = (26, 34, 38), (242, 193, 78), (228, 87, 46), (43, 138, 158), (95, 184, 230), (31, 122, 140)
PAGE = {
 "morning": dict(bg=(244, 246, 245), lat=(226, 232, 230), ink=G, mute=(92, 104, 108), acc=EMBER, acc2=NEXUS, tile=(255, 255, 255), dark=False, label="Morning"),
 "midday":  dict(bg=(250, 243, 228), lat=(236, 226, 204), ink=G, mute=(110, 100, 86), acc=NEXUS, acc2=EMBER, tile=(255, 252, 244), dark=False, label="Midday"),
 "evening": dict(bg=(14, 58, 68), lat=(22, 72, 84), ink=(238, 242, 241), mute=(160, 196, 202), acc=VOLT, acc2=WAT, tile=(20, 74, 86), dark=True, label="Evening"),
}
M = 84

def hexagon(cx, cy, r, rot=30):
    return [(cx + r * math.cos(math.radians(rot + 60 * k)), cy + r * math.sin(math.radians(rot + 60 * k))) for k in range(6)]

def lattice(dr, W, H, c):
    r = 46; w = r * math.sqrt(3)
    for row in range(-1, int(H / (1.5 * r)) + 2):
        for col in range(-1, int(W / w) + 2):
            cx = col * w + (w / 2 if row % 2 else 0); cy = row * 1.5 * r
            dr.polygon(hexagon(cx, cy, r), outline=c, width=2)

def tile(dr, x, y, w, h, T, top_l, top_r, center, bottom, color, cf=None):
    dr.rectangle((x, y, x + w, y + h), fill=T["tile"], outline=color, width=6)
    dr.rectangle((x, y, x + w, y + 18), fill=color)
    sf = font(SANSB, max(22, int(w * 0.06)))
    dr.text((x + 24, y + 36), top_l, font=sf, fill=T["mute"])
    dr.text((x + w - 24, y + 36), top_r, font=sf, fill=color, anchor="ra")
    sz = int(h * 0.42)
    while dr.textlength(center, font=font(SERIFB, sz)) > w - 48 and sz > 40: sz -= 6
    dr.text((x + w / 2, y + h * 0.5), center, font=cf or font(SERIFB, sz), fill=T["ink"], anchor="mm")
    lf = font(SANSM, max(24, int(w * 0.055)))
    ls = wrap(dr, bottom, lf, w - 48)[:2]
    yy = y + h - 28 - len(ls) * int(lf.size * 1.2)
    for l in ls: dr.text((x + w / 2, yy), l, font=lf, fill=T["ink"], anchor="ma"); yy += int(lf.size * 1.2)

def frame(d, slot, W, H, kicker):
    T = PAGE[slot]; im = Image.new("RGB", (W, H), T["bg"]); dr = ImageDraw.Draw(im)
    lattice(dr, W, H, T["lat"])
    dr.rectangle((M - 20, M - 20, W - M + 20, M + 116), fill=T["bg"])
    paste_w(im, LOGO[T["dark"]], M, M, 380)
    dr.text((W - M, M + 6), f"No. {d['edition']}", font=font(SERIFB, 40), fill=T["acc"], anchor="ra")
    dr.text((W - M, M + 58), kicker, font=font(SANSB, 26), fill=T["mute"], anchor="ra")
    return im, dr, T, M + 160

def footer(im, dr, d, T, W, H):
    y = H - M - 96
    dr.rectangle((M - 20, y - 20, W - M + 20, H - M + 20), fill=T["bg"])
    dr.line((M, y, W - M, y), fill=T["mute"], width=2)
    dr.text((M, y + 24), d["date_long"], font=font(SANS, 28), fill=T["mute"])
    dr.text((M, y + 62), "carbonenergynexus.com", font=font(SANSB, 36), fill=T["ink"])
    mk = MARK[T["dark"]].resize((112, 112), Image.LANCZOS); im.paste(mk, (W - M - 112, y + 6), mk)

def panel(dr, T, x0, y0, x1, y1):
    dr.rectangle((x0, y0, x1, y1), fill=T["bg"])

def _card(fmt, d, s, slot, W, H, pad):
    im, dr, T, y = frame(d, slot, W, H, s.get("kicker", "")); y += pad
    IW = W - 2 * M; ink, mute, acc, acc2 = T["ink"], T["mute"], T["acc"], T["acc2"]
    start = y
    if fmt == "number":
        tile(dr, M, y, IW, 520, T, f"No. {d['edition']}", T["label"], s["stat"]["value"], "", acc)
        y += 560
        panel(dr, T, M - 10, y - 10, W - M + 10, y + 300)
        y = block(dr, M, y, s["stat"]["label"], font(SANSM, 40), ink, IW, 1.25, 3) + 20
        y = block(dr, M, y, s["headline"], fit(dr, s["headline"], SERIFB, (60, 54), IW, 2), mute, IW, 1.12)
    elif fmt == "versus":
        v = s["versus"]; hf = fit(dr, s["headline"], SERIFB, (78, 70, 62), IW, 3)
        panel(dr, T, M - 10, y - 10, W - M + 10, y + len(wrap(dr, s["headline"], hf, IW)) * int(hf.size * 1.1) + 70)
        y = block(dr, M, y, s["headline"], hf, ink, IW, 1.1) + 26
        dr.text((M, y), v["title"], font=font(SANSB, 28), fill=mute); y += 60
        tw = (IW - 120) // 2
        tile(dr, M, y, tw, tw, T, "A", v.get("tag_a", "before"), v["a"]["value"], v["a"]["label"], acc2)
        tile(dr, W - M - tw, y, tw, tw, T, "B", v.get("tag_b", "after"), v["b"]["value"], v["b"]["label"], acc)
        ax = M + tw + 18; ay = y + tw // 2
        if v.get("arrow", True):
            dr.line((ax, ay, ax + 84, ay), fill=ink, width=5)
            dr.polygon([(ax + 84, ay), (ax + 62, ay - 14), (ax + 62, ay + 14)], fill=ink)
        else:
            vf = font(SANSB, 40); vw = dr.textlength("vs", font=vf)
            dr.text((ax + 42 - vw / 2, ay - 26), "vs", font=vf, fill=ink)
        y += tw + 40
        if v.get("note"):
            panel(dr, T, M - 10, y - 10, W - M + 10, y + 140)
            y = block(dr, M, y, v["note"], font(SANS, 34), mute, IW, 1.3, 3)
    elif fmt == "timeline":
        hf = fit(dr, s["headline"], SERIFB, (78, 70, 62), IW, 2)
        panel(dr, T, M - 10, y - 10, W - M + 10, H - M - 130)
        y = block(dr, M, y, s["headline"], hf, ink, IW, 1.1) + 50
        cx = M + 46; prev = None
        cols = (EMBER, NEXUS, VOLT, WAT)
        for i, it in enumerate(s["timeline"][:4]):
            cy = y + 40
            if prev:
                dr.line((cx - 7, prev + 40, cx - 7, cy - 40), fill=mute, width=4)
                dr.line((cx + 7, prev + 40, cx + 7, cy - 40), fill=mute, width=4)
            dr.polygon(hexagon(cx, cy, 44), fill=T["tile"], outline=cols[i % 4], width=6)
            dr.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=cols[i % 4])
            dr.text((M + 120, y), it["when"], font=font(SANSB, 30), fill=acc)
            yy = block(dr, M + 120, y + 42, it["what"], font(SERIF, 40 - 4 * s.get("_t", 0)), ink, IW - 120, 1.2, 2)
            prev = cy; y = max(cy + 70, yy + 30)
    elif fmt == "question":
        q = s["question"]; qf = fit(dr, q["ask"], SERIFB, (74, 66, 60, 54, 48), IW, 4 if s.get("_t", 0) < 2 else 3)
        panel(dr, T, M - 10, y - 10, W - M + 10, y + len(wrap(dr, q["ask"], qf, IW)) * int(qf.size * 1.1) + 30)
        y = block(dr, M, y, q["ask"], qf, ink, IW, 1.1) + 40
        t = s.get("_t", 0); tw = (IW - 120) // 2; th = 380 - 70 * t
        for x, letter, ans, col in ((M, "A", q["a"], acc2), (W - M - tw, "B", q["b"], acc)):
            dr.rectangle((x, y, x + tw, y + th), fill=T["tile"], outline=col, width=6)
            dr.rectangle((x, y, x + tw, y + 18), fill=col)
            dr.text((x + tw / 2, y + 120 - 25 * t), letter, font=font(SERIFB, 150 - 35 * t), fill=col, anchor="mm")
            ls = wrap(dr, ans, font(SANSB, 32), tw - 40)[:3]; yy = y + 220 - 60 * t
            for l in ls: dr.text((x + tw / 2, yy), l, font=font(SANSB, 32), fill=ink, anchor="ma"); yy += 42
        ax = M + tw + 20; ay = y + th // 2
        for dy, dirn in ((-10, 1), (10, -1)):
            x0, x1 = ax, ax + 80
            dr.line((x0, ay + dy, x1, ay + dy), fill=ink, width=4)
            if dirn == 1: dr.polygon([(x1, ay + dy), (x1 - 16, ay + dy - 12), (x1 - 16, ay + dy)], fill=ink)
            else: dr.polygon([(x0, ay + dy), (x0 + 16, ay + dy + 12), (x0 + 16, ay + dy)], fill=ink)
        y += th + 30
        panel(dr, T, M - 10, y - 10, W - M + 10, y + 130)
        y = block(dr, M, y, q["fact"], font(SANS, 30), mute, IW, 1.3, 2)
        dr.text((M, y + 10), "Which way does it go? A or B in the comments.", font=font(SANSB, 32), fill=acc); y += 60
    footer(im, dr, d, T, W, H)
    return im, y

def card(fmt, d, s, slot, W=1080, H=1350):
    for t in (0, 1, 2):
        st = dict(s, _t=t)
        im, end = _card(fmt, d, st, slot, W, H, 0)
        if end <= LIMIT(fmt, H): break
    limit = LIMIT(fmt, H); spare = limit - end
    if spare > 60: im, end = _card(fmt, d, st, slot, W, H, int(spare * PADK(fmt)))
    return im if end <= limit else None

def LIMIT(fmt, H): return H - M - 130
def PADK(fmt): return 0.45
