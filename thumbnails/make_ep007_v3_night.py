"""ep007 thumbnails v3 for the new title "8 YEARS | An Animated Short Film" (owner, 25 Dec 2026).
Research (25 Dec): the top "An Animated Short Film" videos (DISCIPLINE 7.8M, 1 MINUTE 1.5M, DOPAMINE 709k) all use
night + one light source on the face, one simple character big, one story object, 1-2 white words with a full stop,
text that does NOT repeat the title. Three variants:
  A "JUST ONE MORE."   Dan 24 in bed at 3:47 AM, face lit by the phone, red eyes, bags under the eyes
  B "WHERE DID IT GO?"  Dan 80 alone in the dark, the same phone, a framed photo of himself at 24
  C "5 MINUTES."        one face split down the middle, 24 on the left, 80 on the right, the phone between them
"""
import os, sys, math
sys.path.insert(0, "/home/claude/whyforia-ep008/graphics/motion")
sys.path.insert(0, "/home/claude/whyforia-ep005/thumbnails")
os.environ.setdefault("WHY_SCALE", "1")
import cairo
import people08 as P
from face08 import INK, hx, fs, stroke
from make_v2_research import ink_text
from engine import text

W, H = 1920, 1080
WHITE = (1, 1, 1)
RED = hx("FF2E4D")
GLOW = (0.55, 0.8, 1.0)
TAU = 2 * math.pi


def rrect(c, x, y, w, h, r):
    c.new_path(); c.move_to(x + r, y); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def night(c, top="0E1430", bottom="05070F"):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hx(top)); g.add_color_stop_rgb(1, *hx(bottom)); c.set_source(g); c.paint()


def light_pool(c, x, y, r, col=GLOW, a=0.45):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.paint()


def bust(c, key, x, y, s, mood="flat", look=(0.0, 0.25), tired=False, clip_half=None):
    """Head and shoulders of a cast member, front on, the face lit from below by the phone."""
    Pc = P.CAST[key]
    c.save(); c.translate(x, y); c.scale(s, s)
    if clip_half is not None:                       # -1 keeps the left half, +1 the right half
        c.new_path(); c.rectangle(0 if clip_half > 0 else -2000, -2000, 2000, 6000); c.clip()
    shirt, hood = hx(Pc["shirt"]), hx(Pc.get("hood") or Pc["shirt"])
    # shoulders / hoodie
    c.new_path(); c.move_to(-60, 120); c.curve_to(-260, 150, -330, 230, -350, 560); c.line_to(350, 560)
    c.curve_to(330, 230, 260, 150, 60, 120); c.close_path(); fs(c, shirt, 9)
    c.new_path(); c.move_to(-120, 140); c.curve_to(-60, 220, 60, 220, 120, 140); stroke(c, 8, hood)   # hood rim
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * 34, 196); c.line_to(sx * 38, 300); stroke(c, 5, WHITE)
        c.new_path(); c.arc(sx * 38, 306, 7, 0, TAU); c.set_source_rgb(*WHITE); c.fill()
    c.new_path(); c.rectangle(-36, 96, 72, 60); fs(c, hx(Pc["skin"]), 7)                      # neck
    P.head(c, Pc, mood=mood, look=look, glow=GLOW)
    if tired:                                                                                  # bags + red eyes
        for sx in (-1, 1):
            for k, a in ((0, 0.55), (10, 0.3)):
                c.new_path(); c.arc(sx * 41, 6 + k, 22, 0.35, math.pi - 0.35); stroke(c, 4, hx("5B3A6E"), a)
            for dx in (-14, 12):
                c.new_path(); c.move_to(sx * 41 + dx, -2); c.line_to(sx * 41 + dx * 0.5, 2); stroke(c, 1.8, RED, 0.8)
    c.restore()


def phone_back(c, x, y, k, skin):
    """Phone held up to the face: we see its back and the light from its screen spilling round the edges."""
    light_pool(c, x, y - 200 * k, 360 * k, a=0.55)
    c.save(); c.translate(x, y)
    rrect(c, -70 * k, -130 * k, 140 * k, 250 * k, 24 * k); fs(c, hx("1C1F2B"), 6)
    rrect(c, -50 * k, -112 * k, 46 * k, 46 * k, 12 * k); fs(c, hx("2E3344"), 4)               # camera bump
    for (cx, cy) in ((-36, -98), (-18, -80)):
        c.new_path(); c.arc(cx * k, cy * k, 8 * k, 0, TAU); fs(c, hx("0B0D14"), 3)
    c.new_path(); c.move_to(-66 * k, -126 * k); c.line_to(66 * k, -126 * k); stroke(c, 5 * k, GLOW, 0.9)  # screen light rim
    for yy in (20, 56):                                       # fingers wrapped round the front edge
        rrect(c, -92 * k, yy * k, 44 * k, 30 * k, 14 * k); fs(c, skin, 5)
    rrect(c, 48 * k, 30 * k, 40 * k, 52 * k, 16 * k); fs(c, skin, 5)                       # thumb
    rrect(c, -80 * k, 90 * k, 160 * k, 110 * k, 40 * k); fs(c, skin, 5)                     # palm under it
    c.restore()


def title(c, s, x=80, y=170, size=200):
    ink_text(c, s, x, y, size, WHITE, ink=12, align="left")


def var_a():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    night(c, "141A3A", "07091A")
    # window with the night city behind, a pillow, the headboard
    rrect(c, 1330, 120, 470, 360, 10); fs(c, hx("1D2550"), 8)
    c.save(); rrect(c, 1330, 120, 470, 360, 10); c.clip()
    for bx, bh in ((1360, 150), (1430, 220), (1500, 120), (1600, 250), (1690, 170)):
        c.new_path(); c.rectangle(bx, 480 - bh, 60, bh); c.set_source_rgb(*hx("0B1030")); c.fill()
        for wy in range(int(480 - bh + 20), 470, 34):
            c.new_path(); c.rectangle(bx + 12, wy, 12, 14); c.set_source_rgba(*hx("FFD27A"), 0.6); c.fill()
    c.restore()
    rrect(c, 1330, 120, 470, 360, 10); stroke(c, 8)
    c.new_path(); c.move_to(1565, 120); c.line_to(1565, 480); stroke(c, 8)
    rrect(c, 380, 300, 1040, 420, 60); fs(c, hx("3C2A20"), 8)                                  # headboard
    rrect(c, 470, 400, 860, 260, 110); fs(c, hx("D9DEF2"), 8)                                  # pillow
    bust(c, "dan24", 900, 540, 2.15, mood="flat", look=(0.0, 0.45), tired=True)
    c.new_path(); c.move_to(200, 930); c.curve_to(600, 880, 1200, 880, 1600, 930); c.line_to(1700, 1080); c.line_to(120, 1080)
    c.close_path(); fs(c, hx("3A4A8C"), 9)                                                     # duvet up to the chest
    phone_back(c, 900, 1050, 1.2, hx(P.CAST["dan24"]["skin"]))
    # bedside clock
    rrect(c, 1470, 640, 360, 170, 24); fs(c, hx("15161C"), 8)
    ink_text(c, "3:47", 1650, 770, 130, RED, ink=0)
    light_pool(c, 1650, 725, 280, col=(1.0, 0.18, 0.3), a=0.22)
    rrect(c, 1430, 810, 440, 30, 6); fs(c, hx("3B2C22"), 7)
    title(c, "JUST ONE MORE.", size=165, y=150)
    return s


def var_b():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    night(c, "1A1C24", "07080C")
    # side table with a framed photo of him at 24, lit faintly by the phone
    rrect(c, 1300, 780, 520, 40, 8); fs(c, hx("3B2C22"), 8)
    rrect(c, 1340, 820, 30, 260, 6); fs(c, hx("2C211A"), 6); rrect(c, 1750, 820, 30, 260, 6); fs(c, hx("2C211A"), 6)
    rrect(c, 1420, 470, 300, 310, 14); fs(c, hx("8A6A44"), 8)
    rrect(c, 1450, 500, 240, 250, 6); c.set_source_rgb(*hx("8FD3FF")); c.fill()
    c.save(); rrect(c, 1450, 500, 240, 250, 6); c.clip()
    bust(c, "dan24", 1570, 610, 0.42, mood="grin", look=(0, 0.1))
    c.restore()
    rrect(c, 1450, 500, 240, 250, 6); stroke(c, 6)
    light_pool(c, 1570, 620, 260, a=0.12)
    bust(c, "dan80", 780, 545, 2.15, mood="sad", look=(0.0, 0.35))
    phone_back(c, 780, 1055, 1.2, hx(P.CAST["dan80"]["skin"]))
    title(c, "WHERE DID IT GO?", size=170)
    return s


def var_c():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    night(c, "16183A", "06070F")
    bust(c, "dan24", 960, 480, 2.15, mood="smile", look=(0.0, 0.4), clip_half=-1)
    bust(c, "dan80", 960, 480, 2.15, mood="sad", look=(0.0, 0.4), clip_half=1)
    c.new_path(); c.move_to(960, 0); c.line_to(960, 1080); stroke(c, 8, INK)                   # the seam
    phone_back(c, 960, 1000, 1.2, hx(P.CAST["dan24"]["skin"]))
    ink_text(c, "2026", 300, 600, 130, WHITE, ink=10)
    ink_text(c, "2082", 1620, 600, 130, WHITE, ink=10)
    pass  # no text at the top (owner, 25 Dec 16:32)
    return s


if __name__ == "__main__":
    out = "/home/claude/whyforia-ep007/thumbnails/v3"
    os.makedirs(out, exist_ok=True)
    for name, fn in (("A_just_one_more", var_a), ("B_where_did_it_go", var_b), ("C_5_minutes", var_c)):
        p = f"{out}/ep007_thumb_v3_{name}.png"
        fn().write_to_png(p)
        print(p)
