"""ep007 thumbnails v4 (owner, 25 Dec 2026, 20:05: "altceva" after seeing C and B side by side).
Research (25 Dec): what gets clicked now on "wasted my life / phone": the same man at three ages with a
draining clock over each ("Stop Wasting Your Life", 1.07M), a huge old face close-up ("I wasted 33 years", 855k),
DOPAMINE (709k): face lit by the phone. Words only from the script: "ONE MORE MINUTE." (a2), "JUST ONE MORE." (e8).
  D  three ages 24 / 50 / 80, each lit by his phone, a red clock over each draining      "ONE MORE MINUTE."
  E  huge face of Dan at 80, red tired eyes, a tear, the phone glow from below              "JUST ONE MORE."
  F  a big hourglass whose sand is tiny glowing phones, Dan at 80 watching it run out      "ONE MORE MINUTE."
"""
import os, sys, math, random
sys.path.insert(0, "/home/claude/whyforia-ep007/thumbnails")
import make_ep007_v3_night as N
import cairo
import people08 as P
from face08 import INK, hx, fs, stroke

W, H = N.W, N.H
TAU = 2 * math.pi
RED = hx("FF2E4D")
WHITE = (1, 1, 1)


def bg(c, top="2B2470", bottom="0C0A2A"):
    g = cairo.RadialGradient(W / 2, H * 0.55, 100, W / 2, H * 0.55, 1200)
    g.add_color_stop_rgb(0, *hx(top)); g.add_color_stop_rgb(1, *hx(bottom)); c.set_source(g); c.paint()


def clock(c, x, y, r, left):
    """A clock face whose remaining time (red wedge) is `left` of a full turn."""
    c.new_path(); c.arc(x, y, r, 0, TAU); fs(c, hx("F3EFE6"), 7)
    if left > 0:
        c.new_path(); c.move_to(x, y); c.arc(x, y, r - 10, -math.pi / 2, -math.pi / 2 + TAU * left); c.close_path()
        c.set_source_rgb(*RED); c.fill()
    for k in range(12):
        a = k * TAU / 12
        c.new_path(); c.move_to(x + (r - 4) * math.cos(a), y + (r - 4) * math.sin(a))
        c.line_to(x + (r - 16) * math.cos(a), y + (r - 16) * math.sin(a)); stroke(c, 4)
    c.new_path(); c.arc(x, y, 8, 0, TAU); c.set_source_rgb(*INK); c.fill()


def var_d():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    bg(c, "35307F", "0E0B30")
    for i, (key, x, left) in enumerate((("dan24", 330, 0.95), ("dan50", 960, 0.5), ("dan80", 1590, 0.08))):
        N.light_pool(c, x, 820, 380, a=0.45)
        N.bust(c, key, x, 660, 1.22, mood="flat" if i < 2 else "sad", look=(0.0, 0.6), tired=(i > 0))
        N.phone_back(c, x, 1040, 0.8, hx(P.CAST[key]["skin"]))
        clock(c, x, 330, 78, left)
    for x in (645, 1275):                                                   # arrows between the ages
        c.new_path(); c.move_to(x - 40, 560); c.line_to(x + 20, 560); c.line_to(x + 20, 530); c.line_to(x + 60, 580)
        c.line_to(x + 20, 630); c.line_to(x + 20, 600); c.line_to(x - 40, 600); c.close_path(); fs(c, hx("FFD23F"), 6)
    N.ink_text(c, "ONE MORE MINUTE.", 960, 190, 210, WHITE, ink=14, align="center")
    return s


def var_e():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    bg(c, "2C2A6E", "0B0A26")
    N.light_pool(c, 1150, 900, 700, a=0.5)
    N.bust(c, "dan80", 1150, 520, 3.1, mood="sad", look=(0.0, 0.7), tired=True)
    x0 = 1150 + 41 * 3.1                                                    # one tear on his left cheek
    c.new_path(); c.move_to(x0, 600); c.curve_to(x0 - 10, 680, x0 + 10, 730, x0, 790); stroke(c, 14, hx("9FD8FF"))
    c.new_path(); c.arc(x0, 800, 17, 0, TAU); c.set_source_rgb(*hx("9FD8FF")); c.fill()
    N.phone_back(c, 1150, 1120, 1.5, hx(P.CAST["dan80"]["skin"]))
    N.ink_text(c, "JUST", 360, 420, 230, WHITE, ink=14, align="center")
    N.ink_text(c, "ONE", 360, 640, 230, WHITE, ink=14, align="center")
    N.ink_text(c, "MORE.", 360, 860, 230, hx("FFD23F"), ink=14, align="center")
    return s


def var_f():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    bg(c, "3A2C78", "0E0A2C")
    hx0, hy0 = 560, 560
    N.light_pool(c, hx0, hy0, 520, a=0.35)
    # glass bulbs
    def bulb(sign):
        c.new_path(); c.move_to(hx0 - 230, hy0 - sign * 400); c.line_to(hx0 + 230, hy0 - sign * 400)
        c.curve_to(hx0 + 230, hy0 - sign * 170, hx0 + 30, hy0 - sign * 60, hx0 + 22, hy0)
        c.line_to(hx0 - 22, hy0); c.curve_to(hx0 - 30, hy0 - sign * 60, hx0 - 230, hy0 - sign * 170, hx0 - 230, hy0 - sign * 400)
        c.close_path()
    r = random.Random(3)
    cols = ["3A86FF", "FF6B6B", "3DDC97", "FFD23F", "C77DFF", "FF9F1C"]
    c.save(); bulb(1); c.clip()                                             # top: little left
    for i in range(16):
        x, y = hx0 + r.uniform(-60, 60), hy0 - r.uniform(70, 150)
        N.rrect(c, x - 16, y - 26, 32, 52, 7); fs(c, hx(cols[i % 6]), 3)
    c.restore()
    c.save(); bulb(-1); c.clip()                                            # bottom: almost full
    for i in range(110):
        x, y = hx0 + r.uniform(-215, 215), hy0 + r.uniform(140, 395)
        c.save(); c.translate(x, y); c.rotate(r.uniform(-0.6, 0.6))
        N.rrect(c, -16, -26, 32, 52, 7); fs(c, hx(cols[i % 6]), 3); c.restore()
    c.restore()
    for k in range(6):                                                      # phones falling through the neck
        N.rrect(c, hx0 - 10, hy0 - 20 + k * 26, 20, 30, 5); fs(c, hx(cols[k % 6]), 3)
    for sign in (1, -1):
        bulb(sign); c.set_source_rgba(0.8, 0.9, 1, 0.12); c.fill_preserve(); stroke(c, 9)
        N.rrect(c, hx0 - 280, hy0 - sign * 400 - (30 if sign > 0 else -0) - (0 if sign > 0 else 0), 560, 40, 12)
        fs(c, hx("6B4A2E"), 8)
    N.bust(c, "dan80", 1400, 560, 2.2, mood="sad", look=(-1.4, 0.2), tired=True)
    N.ink_text(c, "ONE MORE MINUTE.", 1400, 175, 150, WHITE, ink=12, align="center")
    return s


if __name__ == "__main__":
    out = "/home/claude/whyforia-ep007/thumbnails/v4"
    os.makedirs(out, exist_ok=True)
    for n, f in (("D_three_ages", var_d), ("E_old_face", var_e), ("F_hourglass", var_f)):
        f().write_to_png(f"{out}/ep007_thumb_v4_{n}.png"); print(n)
