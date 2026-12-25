"""ep007 thumbnails v5 (owner, 25 Dec 2026, 20:07: same style, a different scene). Scenes straight from the script:
  G  c1  "She's walking!": the baby's first steps towards Dan, Maya thrilled, Dan on the sofa lit by his phone
  H  g3  hospital, 2079: Maya old in the bed looking at him, Dan old beside her, lit by his phone    "LOOK UP."
  K  a0/a2: Dan at 24 on his bed with the phone at night; his shadow on the wall is an old hunched man   "JUST ONE MORE."
"""
import os, sys, math
sys.path.insert(0, "/home/claude/whyforia-ep007/thumbnails")
sys.path.insert(0, "/home/claude/whyforia-ep008/graphics/motion")
os.environ.setdefault("WHY_SCALE", "1")
import make_ep007_v3_night as N
import cairo
import people08 as P
import scenes_ep008 as S
from face08 import INK, hx, fs, stroke

W, H = N.W, N.H
TAU = 2 * math.pi
WHITE = (1, 1, 1)
YEL = hx("FFD23F")
MOOD_DAN, MOOD_MAYA = os.environ.get("MD", "flat"), os.environ.get("MM", "grin")
BABY_GIRL = dict(P.CAST["leo1"], shirt="FF9EC4", pants="FF9EC4")


def room(c, wall="2A2F6E", floor="3A2A4A"):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx(wall)); g.add_color_stop_rgb(1, *hx("12143A"))
    c.set_source(g); c.paint()
    c.new_path(); c.rectangle(0, 860, W, 220); c.set_source_rgb(*hx(floor)); c.fill()
    c.new_path(); c.move_to(0, 860); c.line_to(W, 860); stroke(c, 6)


def lamp(c, x, y, fy=860):
    N.light_pool(c, x, y + 120, 520, col=(1.0, 0.82, 0.5), a=0.4)
    c.new_path(); c.move_to(x, y + 40); c.line_to(x, fy - 8); stroke(c, 10, hx("3B2C22"))
    c.save(); c.translate(x, fy - 8); c.scale(1, 0.3); c.new_path(); c.arc(0, 0, 60, 0, TAU); c.restore()
    fs(c, hx("3B2C22"), 6)                                                              # base standing on the floor
    c.new_path(); c.move_to(x - 90, y + 50); c.line_to(x - 55, y - 60); c.line_to(x + 55, y - 60); c.line_to(x + 90, y + 50)
    c.close_path(); fs(c, hx("FFE0A0"), 7)


def slim_bust(c, key, x, y, s, mood="flat", look=(0.0, 0.2), glow=None):
    """A young, slim bust: narrow shoulders that slope, a slim neck, a fitted hoodie (N.bust is too wide)."""
    Pc = P.CAST[key]
    shirt = hx(Pc["shirt"])
    c.save(); c.translate(x, y); c.scale(s, s)
    w = 140 if Pc.get("female") else 160
    c.new_path(); c.move_to(-34, 120); c.curve_to(-90, 150, -w, 165, -w - 12, 250); c.line_to(-w - 20, 600)
    c.line_to(w + 20, 600); c.line_to(w + 12, 250); c.curve_to(w, 165, 90, 150, 34, 120); c.close_path()
    fs(c, shirt, 8)
    c.new_path(); c.move_to(-70, 150); c.curve_to(-35, 205, 35, 205, 70, 150); stroke(c, 7, hx(Pc.get("hood") or Pc["shirt"]))
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * 22, 192); c.line_to(sx * 25, 280); stroke(c, 4, WHITE)
    c.new_path(); c.rectangle(-28 if Pc.get("female") else -32, 92, 56 if Pc.get("female") else 64, 64)
    fs(c, hx(Pc["skin"]), 7)
    P.head(c, Pc, mood=mood, look=look, glow=glow)
    c.restore()


def toddler(c, x, y, k=1.0):
    """A one-year-old girl taking her first steps (feet at x, y): big round head, short chubby body and limbs,
    both arms reaching out to the left (towards Dad), leaning forward a little."""
    pink, skin = hx("FF9EC4"), hx("F3C9A5")
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-0.06)
    for sx in (-1, 1):                                                       # stubby legs + little socks
        N.rrect(c, sx * 34 - 24, -120, 48, 100, 22); fs(c, pink, 6)
        c.new_path(); c.save(); c.translate(sx * 34 - 8, -14); c.scale(1.5, 1.0); c.arc(0, 0, 22, 0, TAU); c.restore()
        fs(c, WHITE, 6)
    # arms: one from each shoulder, raised out for balance like a toddler's first steps; the left one
    # (nearer Dad) reaches further towards him. Drawn before the body so the shoulders sit under the onesie.
    for sx, ang, ln in ((-1, 0.5, 120), (1, 0.35, 105)):
        c.save(); c.translate(sx * 52, -248); c.rotate(-sx * ang if sx > 0 else math.pi + ang)
        N.rrect(c, 0, -19, ln, 38, 19); fs(c, pink, 6)
        c.new_path(); c.arc(ln + 12, 0, 21, 0, TAU); fs(c, skin, 5)
        c.restore()
    # onesie body: round, wider at the bottom (nappy)
    c.new_path(); c.move_to(-60, -270); c.curve_to(-95, -200, -100, -130, -78, -100)
    c.line_to(78, -100); c.curve_to(100, -130, 95, -200, 60, -270); c.close_path(); fs(c, pink, 7)
    c.new_path(); c.arc(0, -205, 13, 0, TAU); c.set_source_rgb(*WHITE); c.fill()            # a heart-ish button
    c.restore()
    S.baby_face(c, x - 10 * k, y - 360 * k, 105 * k, mood="happy", bow=True)


def couch(c, x, sy, w, fy):
    """Sofa facing us whose seat cushion top is at sy and whose base stands on the floor fy (so a seated person's
    feet, at sy + 0.30*H*s, land on the same floor)."""
    col = hx("4E5A9E")
    N.rrect(c, x - w / 2, sy - 260, w, 300, 40); fs(c, hx("3F4A8A"), 8)                 # back
    N.rrect(c, x - w / 2 + 20, sy - 10, w - 40, fy - sy - 20, 18); fs(c, hx("44508F"), 8)  # base under the cushion
    N.rrect(c, x - w / 2 + 30, sy - 20, w - 60, 70, 24); fs(c, hx("6371B8"), 8)          # seat cushion
    for sd in (-1, 1):
        N.rrect(c, x + sd * (w / 2) - 45, sy - 140, 90, fy - sy + 120, 30); fs(c, col, 8)  # arms down to the floor


def var_g():
    """Rethought again (owner, 20:38): no sofa (a front-view sitter reads as standing). Everyone on the floor of
    the living room: Dan standing on the left, eyes down on his phone, smiling at it; the toddler taking her first
    steps towards him, arms out; Maya on the right clapping. Full-body ep. 008 cast: young, slim."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    fy = 1030
    z = 1.17
    c.save(); c.translate(-960 * (z - 1), -fy * (z - 1)); c.scale(z, z)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx("323A86")); g.add_color_stop_rgb(1, *hx("1D2056"))
    c.set_source(g); c.paint()
    c.new_path(); c.rectangle(0, fy - 40, W, 200); c.set_source_rgb(*hx("4A3B5E")); c.fill()
    c.new_path(); c.move_to(0, fy - 40); c.line_to(W, fy - 40); stroke(c, 6)
    N.rrect(c, 1000, 330, 330, 260, 10); fs(c, hx("16204A"), 8)                        # window, night outside
    c.new_path(); c.arc(1260, 395, 28, 0, TAU); c.set_source_rgb(*hx("FFF3C4")); c.fill()
    c.new_path(); c.move_to(1165, 330); c.line_to(1165, 590); stroke(c, 8)
    N.rrect(c, 1000, 330, 330, 260, 10); stroke(c, 8)
    lamp(c, 1690, 560, fy - 20)
    c.save(); c.translate(960, fy - 5); c.scale(1, 0.22)                                # round rug under the baby
    c.new_path(); c.arc(0, 0, 330, 0, TAU); c.restore(); fs(c, hx("C9A0DC"), 7)
    for (bx, by, col, ch) in ((1180, fy - 30, "FFD23F", "A"), (1250, fy - 22, "3DDC97", "B")):   # toy blocks
        N.rrect(c, bx - 30, by - 60, 60, 60, 6); fs(c, hx(col), 5)
    N.light_pool(c, 450, fy - 0.68 * 1150 + 150, 190, a=0.45)                         # the phone light round his face
    P.person(c, "dan24", 430, fy, 0.68, pose="phone", mood=MOOD_DAN, look=(0.4, 1.7))
    toddler(c, 930, fy, 0.8)                                                           # first steps, towards Dad
    c.save(); c.translate(1470, 0); c.scale(-1, 1)                                     # mirrored: she points left, at the baby
    P.person(c, "maya24", 0, fy, 0.66, pose="point_down", mood=MOOD_MAYA, look=(1.3, 0.6))
    c.restore()
    c.restore()
    N.ink_text(c, "\u201cSHE'S WALKING!\u201d", 960, 170, 165, WHITE, ink=13, align="center")
    return s


def var_h():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx("2E4A7A")); g.add_color_stop_rgb(1, *hx("101A33"))
    c.set_source(g); c.paint()
    N.rrect(c, 1380, 130, 420, 300, 10); fs(c, hx("1B2350"), 8)                       # hospital window at night
    c.new_path(); c.arc(1660, 220, 40, 0, TAU); c.set_source_rgb(*hx("FFF3C4")); c.fill()
    N.rrect(c, 120, 260, 260, 170, 14); fs(c, hx("15161C"), 7)                          # heart monitor with a trace
    c.new_path(); c.move_to(140, 350)
    for x, y in ((190, 350), (210, 300), (230, 390), (250, 350), (360, 350)):
        c.line_to(x, y)
    stroke(c, 6, hx("3DDC97"))
    # her bed: pillow and blanket, Maya old, head on the pillow, looking at him
    N.rrect(c, 160, 620, 900, 460, 40); fs(c, hx("D9E3F2"), 8)
    N.rrect(c, 220, 560, 420, 200, 90); fs(c, WHITE, 8)
    old_maya = dict(P.CAST["mom"])
    c.save(); c.translate(430, 640); c.scale(1.25, 1.25); c.rotate(-0.25); P.head(c, old_maya, mood="sad", look=(1.4, 0.2)); c.restore()
    c.new_path(); c.move_to(160, 820); c.curve_to(500, 760, 800, 760, 1060, 820); c.line_to(1060, 1080); c.line_to(160, 1080)
    c.close_path(); fs(c, hx("8FB3E8"), 8)
    # Dan old in a chair beside her, lit by the phone, looking down
    N.bust(c, "dan80", 1390, 640, 1.75, mood="flat", look=(0.0, 0.7), tired=True)
    N.phone_back(c, 1390, 1010, 1.0, hx(P.CAST["dan80"]["skin"]))
    N.ink_text(c, "LOOK UP.", 960, 210, 230, WHITE, ink=14, align="center")
    return s


def var_k():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    room(c, wall="3B3F8A", floor="2B2238")
    # the shadow on the wall: Dan at 80, much bigger, the same phone
    sh = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); sc = cairo.Context(sh)
    N.bust(sc, "dan80", 1250, 470, 2.4, mood="sad", look=(0, 0.6))
    c.save(); c.set_source_rgba(0.04, 0.04, 0.16, 0.8); c.mask_surface(sh, 0, 0); c.restore()
    N.rrect(c, 260, 760, 1100, 360, 40); fs(c, hx("4E5A9E"), 8)                           # his bed
    N.rrect(c, 330, 640, 520, 170, 80); fs(c, hx("D9DEF2"), 8)                            # pillow
    N.light_pool(c, 700, 720, 380, a=0.5)
    N.bust(c, "dan24", 700, 640, 1.6, mood="flat", look=(0.0, 0.7), tired=True)
    N.phone_back(c, 700, 1040, 1.0, hx(P.CAST["dan24"]["skin"]))
    N.ink_text(c, "JUST ONE MORE.", 960, 180, 190, WHITE, ink=14, align="center")
    return s


if __name__ == "__main__":
    out = "/home/claude/whyforia-ep007/thumbnails/v5"
    os.makedirs(out, exist_ok=True)
    for n, f in (("G_shes_walking", var_g), ("H_look_up", var_h), ("K_shadow", var_k)):
        f().write_to_png(f"{out}/ep007_thumb_v5_{n}.png"); print(n)
