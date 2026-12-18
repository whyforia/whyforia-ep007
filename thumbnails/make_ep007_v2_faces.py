"""ep007 thumbnail v2 (owner, 18 Dec 2026, 13:43: "work on the details like on the GTA 6 episode").
Same idea as the chosen A ("JUST ONE MORE." + SCREEN TIME 8 YEARS), redrawn with the detailed people08 faces:
old Dan (80) holds his phone in his hand; the phone's screen is blown up in a callout next to him, so nothing floats."""
import os, sys, math
sys.path.insert(0, "/home/claude/whyforia-ep008/graphics/motion")
sys.path.insert(0, "/home/claude/whyforia-ep005/thumbnails")
os.environ.setdefault("WHY_SCALE", "1")
import cairo
import people08 as P
from face08 import INK, hx, fs, stroke
from make_v2_research import ink_text, quote, YEL
from engine import text

W, H = 1920, 1080
WHITE = (1, 1, 1)
RED = hx("FF2E4D")
VAR = os.environ.get("VAR", "A")


def rrect(c, x, y, w, h, r):
    c.new_path(); c.move_to(x + r, y); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def background(c):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hx("FF5A5F")); g.add_color_stop_rgb(1, *hx("FFB347")); c.set_source(g); c.paint()
    cx, cy = 560, 640
    for k in range(24):
        a0 = k * 2 * math.pi / 24
        c.new_path(); c.move_to(cx, cy)
        c.line_to(cx + 3000 * math.cos(a0), cy + 3000 * math.sin(a0))
        c.line_to(cx + 3000 * math.cos(a0 + math.pi / 24), cy + 3000 * math.sin(a0 + math.pi / 24)); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.10); c.fill()
    g = cairo.RadialGradient(cx, cy, 0, cx, cy, 700)
    g.add_color_stop_rgba(0, 1, 1, 0.85, 0.35); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
    c.set_source(g); c.paint()


def screen_panel(c, x, y, w, h):
    """The phone's Screen Time page, blown up: status bar, header, week bars, the total in years."""
    c.save()
    rrect(c, x - 22, y - 22, w + 44, h + 44, 70); fs(c, INK, 10)                    # phone body
    rrect(c, x, y, w, h, 52); c.set_source_rgb(*hx("10131C")); c.fill()          # screen
    c.save(); rrect(c, x, y, w, h, 52); c.clip()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, 0.25, 0.4, 1, 0.25); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()
    c.restore()
    rrect(c, x + w / 2 - 70, y + 18, 140, 34, 17); c.set_source_rgb(*INK); c.fill()  # notch
    text(c, "2:47 AM", x + 40, y + 50, WHITE, align="left", face="Bebas Neue", size=34, bold=False)
    for k in range(4):                                                            # signal bars
        c.new_path(); c.rectangle(x + w - 120 + k * 14, y + 50 - 8 - k * 6, 9, 8 + k * 6); c.set_source_rgb(1, 1, 1); c.fill()
    rrect(c, x + w - 56, y + 30, 34, 18, 4); stroke(c, 3, WHITE)                   # battery, nearly empty
    c.new_path(); c.rectangle(x + w - 52, y + 34, 6, 10); c.set_source_rgb(*RED); c.fill()
    text(c, "SCREEN TIME", x + w / 2, y + 140, hx("AEB8D6"), align="center", face="Bebas Neue", size=62, bold=False)
    text(c, "DAILY AVERAGE  3H 36M", x + w / 2, y + 196, hx("7F8AAD"), align="center", face="Bebas Neue", size=36, bold=False)
    # week chart
    base = y + 360
    vals = [0.55, 0.7, 0.6, 0.85, 0.75, 1.0, 0.9]
    bw = (w - 120) / 7
    for i, v in enumerate(vals):
        bx = x + 60 + i * bw + bw * 0.18
        hh = 120 * v
        rrect(c, bx, base - hh, bw * 0.64, hh, 8); c.set_source_rgb(*hx("4C8DFF")); c.fill()
        text(c, "MTWTFSS"[i], bx + bw * 0.32, base + 34, hx("7F8AAD"), align="center", face="Bebas Neue", size=28, bold=False)
    c.new_path(); c.move_to(x + 50, base); c.line_to(x + w - 50, base); stroke(c, 2, hx("39405A"))
    text(c, "TOTAL SINCE 2026", x + w / 2, y + 470, hx("AEB8D6"), align="center", face="Bebas Neue", size=40, bold=False)
    ink_text(c, "8 YEARS", x + w / 2, y + 590, 150, RED, ink=10)
    c.restore()


def callout_tail(c, px, py, x, y0, y1):
    """A soft beam from the phone in his hand to the blown-up screen."""
    c.new_path(); c.move_to(px, py - 40); c.line_to(x, y0); c.line_to(x, y1); c.line_to(px, py + 40); c.close_path()
    c.set_source_rgba(1, 1, 1, 0.28); c.fill()


def main():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    background(c)
    sc = 1.85
    key = "dan80"
    Hh = P.CAST[key]["h"]
    x0, head_top = 520, 300
    y_feet = head_top + (Hh + 40) * sc
    top = -Hh + 135 + 150
    sh_ = 150
    hand_x, hand_y = x0 + (sh_ + 60) * sc, y_feet + (top - 40) * sc      # hand_up_small: right hand by the face
    sx, sy, sw, sh = 1200, 250, 540, 700
    P.person(c, key, x0, y_feet, sc, pose="hand_up_small", mood="oh", look=(0.55, -0.05), glow=(0.6, 0.85, 1.0))
    # the phone held upright in that hand: its lower half inside the fist, fingers wrapped round the sides
    skin = hx(P.CAST[key]["skin"])
    px, py = hand_x + 6, hand_y - 70
    callout_tail(c, px + 70, py - 40, sx - 22, sy + 200, sy + sh - 80)
    c.save(); c.translate(px, py); c.rotate(0.12); k = 1.25
    rrect(c, -58 * k, -110 * k, 116 * k, 210 * k, 18 * k); fs(c, INK, 6)
    rrect(c, -48 * k, -100 * k, 96 * k, 190 * k, 12 * k); c.set_source_rgb(*hx("10131C")); c.fill()
    for i, v in enumerate([0.5, 0.7, 0.6, 0.9, 0.8, 1.0, 0.85]):
        c.new_path(); c.rectangle((-40 + i * 12) * k, (-20 - 40 * v) * k, 8 * k, 40 * v * k); c.set_source_rgb(*hx("4C8DFF")); c.fill()
    c.new_path(); c.rectangle(-36 * k, 6 * k, 72 * k, 22 * k); c.set_source_rgb(*RED); c.fill()
    for yy in (30, 62):                                   # fingers over the front edge, thumb on the other side
        rrect(c, -70 * k, yy * k, 40 * k, 30 * k, 14 * k); fs(c, skin, 5)
    rrect(c, 34 * k, 40 * k, 34 * k, 44 * k, 14 * k); fs(c, skin, 5)
    c.restore()
    screen_panel(c, sx, sy, sw, sh)
    quote(c, [("JUST", WHITE), ("ONE", WHITE), ("MORE.", YEL)], 960, 150, 190, maxw=1500)
    return s


def held_phone(c, key, x0, y_feet, sc, k=1.1):
    Hh = P.CAST[key]["h"]; top = -Hh + 135 + 150
    hx_, hy_ = x0 + 210 * sc, y_feet + (top - 40) * sc
    skin = hx(P.CAST[key]["skin"])
    c.save(); c.translate(hx_ + 6, hy_ - 70); c.rotate(0.12)
    rrect(c, -58 * k, -110 * k, 116 * k, 210 * k, 18 * k); fs(c, INK, 6)
    rrect(c, -48 * k, -100 * k, 96 * k, 190 * k, 12 * k); c.set_source_rgb(*hx("10131C")); c.fill()
    for i, v in enumerate([0.5, 0.7, 0.6, 0.9, 0.8, 1.0, 0.85]):
        c.new_path(); c.rectangle((-40 + i * 12) * k, (-20 - 40 * v) * k, 8 * k, 40 * v * k); c.set_source_rgb(*hx("4C8DFF")); c.fill()
    for yy in (30, 62):
        rrect(c, -70 * k, yy * k, 40 * k, 30 * k, 14 * k); fs(c, skin, 5)
    rrect(c, 34 * k, 40 * k, 34 * k, 44 * k, 14 * k); fs(c, skin, 5)
    c.restore()


def block_arrow(c, x, y, w, h):
    c.new_path(); c.move_to(x, y - h * 0.22); c.line_to(x + w * 0.62, y - h * 0.22); c.line_to(x + w * 0.62, y - h * 0.5)
    c.line_to(x + w, y); c.line_to(x + w * 0.62, y + h * 0.5); c.line_to(x + w * 0.62, y + h * 0.22); c.line_to(x, y + h * 0.22)
    c.close_path(); fs(c, YEL, 10)


def main_b():
    """Variant B: the same man, 24 and 80, the same phone in his hand; the years between them."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    background(c)
    for i, (key, x0, mood, bg) in enumerate([("dan24", 470, "smile", "5BC0EB"), ("dan80", 1400, "oh", "3A3F5C")]):
        px = 60 + i * 960
        rrect(c, px, 250, 840, 790, 40); fs(c, hx(bg), 10)
        c.save(); rrect(c, px, 250, 840, 790, 40); c.clip()
        sc = 1.55; Hh = P.CAST[key]["h"]; y_feet = 330 + (Hh + 40) * sc
        P.person(c, key, x0 - 90, y_feet, sc, pose="hand_up_small", mood=mood, look=(0.5, 0.0), glow=(0.6, 0.85, 1.0))
        held_phone(c, key, x0 - 90, y_feet, sc)
        c.restore()
        ink_text(c, ["2026", "2082"][i], px + 420, 1010, 110, WHITE, ink=10)
    block_arrow(c, 860, 640, 200, 150)
    ink_text(c, "8 YEARS", 960, 560, 80, RED, ink=8)
    quote(c, [("JUST", WHITE), ("ONE", WHITE), ("MORE.", YEL)], 960, 190, 190, maxw=1500)
    return s


if __name__ == "__main__":
    out = "/home/claude/whyforia-ep007/thumbnails/v2"
    os.makedirs(out, exist_ok=True)
    s = main() if VAR == "A" else main_b()
    p = f"{out}/ep007_thumb_v2_{VAR}.png"
    s.write_to_png(p)
    print(p)
