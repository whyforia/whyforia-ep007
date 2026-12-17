"""ep007 thumbnail sketches (17 Dec 2026). Title: "Your Phone Is Destroying Your Life. Here's the Whole Timeline."
Research (YouTube, 17 Dec 2026, 'your phone is destroying your life' / 'phone addiction'):
- the biggest recent ones show a PHONE SCREEN WITH A SCREEN-TIME READOUT held to camera (Maxwell Rhoe 4.1M),
  or a face + 2-3 huge words ('IT ACTUALLY WORKED' 1.58M, 'It worked' 1.26M, 'YOUR PHONE IS RUINING YOUR LIFE');
- animated hits: one cartoon face with exaggerated emotion + the phone (AsapSCIENCE 'COMPULSIVE PHONE USE?' 1.7M);
- shorts on the topic use an hourglass + phone ('YOUR LIFE IS SLIPPING AWAY').
Channel rules (15 Dec): bright saturated background, accusation in quotes 1-3 words, one fixed character's head
~45% of frame, one big object-metaphor, full frame.
The year count on the phone is a PLACEHOLDER until the fact sheet gives the real number."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import Char, INK, WHITE, hexc, mix, fillstroke, rgba, grad, glowc
from make_v2_research import canvas, quote, big, rays, DAN, MAYA, YEL, T, ink_text

OUT = os.path.join(os.path.dirname(__file__), "sketch")
os.makedirs(OUT, exist_ok=True)
RED = hexc("FF2E4D")
SCREEN = hexc("9FE8FF")
OLD_DAN = Char("dan", seed=1, skin=hexc("F1C9A5"), hair=hexc("F2F2F2"), hair_style="old", wrinkles=True, glasses=True,
               body=hexc("6C7A89"), hood=False)
YEARS = "8 YEARS"   # 3.6 h/day in phone apps (Sensor Tower, State of Mobile 2026) x 56 years (24->80) = 8.4 years; to confirm at the source


def big_phone(c, x, y, w, h, rot=0.0, lines=None):
    c.save(); c.translate(x, y); c.rotate(rot)
    glowc(c, 0, 0, w * 1.1, SCREEN, 0.45)
    rrect(c, -w / 2, -h / 2, w, h, w * 0.14); fillstroke(c, INK, 14)
    rrect(c, -w / 2 + 26, -h / 2 + 30, w - 52, h - 60, w * 0.09); fillstroke(c, hexc("10131C"), 4)
    if lines:
        for (s, size, col, yy) in lines:
            text(c, s, 0, yy, col, align="center", face="Bebas Neue", size=size, bold=False)
    c.restore()


def scene_screen_time(c):
    grad(c, hexc("FF5A5F"), hexc("FFB23F"))
    rays(c, 1350, 520, WHITE, 0.14)
    big_phone(c, 1420, 660, 480, 760, rot=0.06, lines=[
        ("SCREEN TIME", 64, hexc("9AA4B8"), -220),
        ("DAILY AVERAGE  3H 36M", 42, hexc("9AA4B8"), -150),
        ("8", 300, WHITE, 120),
        ("YEARS", 110, RED, 240),
    ])
    big(c, OLD_DAN, 470, 2560, 3.4, facing=1, action="phone", prop="phone", look=(0.9, 0.4), mouth="open",
        brow="up", fear=0.9, glow=SCREEN)


def scene_split(c):
    # left: 2026, young Dan on the sofa; right: 2080, old Dan, same pose, same phone
    c.save(); c.rectangle(0, 0, 960, 1080); c.clip()
    grad(c, hexc("4FC3FF"), hexc("8A5CFF")); rays(c, 480, 600, WHITE, 0.12)
    big(c, DAN, 520, 2350, 2.9, facing=1, action="phone", prop="phone", look=(0.8, 0.7), mouth="smile", glow=SCREEN)
    c.restore()
    c.save(); c.rectangle(960, 0, 960, 1080); c.clip()
    grad(c, hexc("3A3F5C"), hexc("7A2E5A"))
    big(c, OLD_DAN, 1440, 2350, 2.9, facing=1, action="phone", prop="phone", look=(0.8, 0.7), mouth="sad",
        brow="sad", glow=SCREEN)
    c.restore()
    c.set_source_rgb(*INK); c.rectangle(950, 0, 20, 1080); c.fill()
    ink_text(c, "2026", 300, 1010, 150, WHITE)
    ink_text(c, "2080", 1620, 1010, 150, YEL)


def hourglass(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sy in (-1, 1):
        rrect(c, -230, sy * 330 - 30, 460, 60, 20); fillstroke(c, hexc("8B5A2B"), 12)
    c.new_path(); c.move_to(-190, -300); c.line_to(190, -300); c.line_to(25, 0); c.line_to(190, 300)
    c.line_to(-190, 300); c.line_to(-25, 0); c.close_path()
    rgba(c, WHITE, 0.35); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    # little phones instead of sand
    for i, (px, py) in enumerate([(-90, 230), (0, 220), (90, 230), (-45, 160), (45, 160), (0, 100), (0, 40), (-120, -240), (110, -235)]):
        rrect(c, px - 22, py - 36, 44, 72, 10); fillstroke(c, INK, 5)
        rrect(c, px - 14, py - 28, 28, 56, 6); rgba(c, SCREEN, 1); c.fill()
    c.restore()


def scene_hourglass(c):
    grad(c, hexc("8A5CFF"), hexc("FF4FA3"))
    rays(c, 1400, 520, WHITE, 0.12)
    hourglass(c, 1420, 680, 1.0)
    big(c, OLD_DAN, 480, 2560, 3.4, facing=1, action="phone", prop="phone", look=(0.9, 0.3), mouth="open",
        brow="up", fear=0.9, glow=SCREEN)


SETS = [
    ("A_screen_time", scene_screen_time, [("\u201cJUST", WHITE), ("ONE", WHITE), ("MORE.\u201d", YEL)], (1390, 70), 150),
    ("B_2026_2080", scene_split, [("\u201cONE", WHITE), ("MORE", WHITE), ("MINUTE.\u201d", YEL)], (960, 90), 190),
    ("C_hourglass", scene_hourglass, [("\u201cIT'S", WHITE), ("JUST", WHITE), ("A", WHITE), ("PHONE.\u201d", YEL)], (1350, 60), 150),
]

if __name__ == "__main__":
    paths = []
    for name, scene, parts, (x, y), size in SETS:
        s, c = canvas()
        scene(c)
        quote(c, parts, x, y + size * 0.8, size, maxw=1000 if x > 1000 else 1700)
        p = os.path.join(OUT, f"ep007_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    W2, H2 = 640, 360
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * W2 + 40, H2 + 220)
    pc = cairo.Context(prev); pc.set_source_rgb(0.06, 0.06, 0.07); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * (W2 + 10), 10); pc.scale(W2 / 1280, H2 / 720)
        pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        # phone-size copy below
        pc.save(); pc.translate(10 + i * (W2 + 10), H2 + 30); pc.scale(320 / 1280, 180 / 720)
        pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "preview.png"))
    print("\n".join(paths))
