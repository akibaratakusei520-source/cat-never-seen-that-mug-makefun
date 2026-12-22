"""Fresh drawing: a grey cat pleading innocence next to a fallen mug."""
import math
from PIL import Image, ImageDraw, ImageFont

img = Image.new("RGB", (1024, 1024), (238, 244, 240))
d = ImageDraw.Draw(img, "RGBA")

# mint kitchen wall with tile lines
for y in range(0, 680, 86):
    d.line([(0, y), (1024, y)], fill=(214, 228, 220), width=3)
for x in range(0, 1024, 128):
    d.line([(x, 0), (x, 680)], fill=(214, 228, 220), width=3)
# window with curtains, top left
d.rectangle([64, 56, 384, 404], fill=(255, 246, 214), outline=(150, 120, 88), width=12)
d.polygon([(64, 56), (150, 56), (118, 404), (64, 404)], fill=(232, 140, 120))
d.polygon([(384, 56), (298, 56), (330, 404), (384, 404)], fill=(232, 140, 120))
d.ellipse([176, 110, 272, 206], fill=(255, 206, 92))
# bunting across the top right
pts = [(470, 70), (600, 118), (730, 128), (860, 112), (990, 66)]
d.line(pts, fill=(150, 120, 88), width=5)
cols = [(232, 140, 120), (250, 196, 92), (120, 180, 170), (150, 160, 220)]
for i in range(9):
    x = 500 + i * 58
    y = 88 + 34 * math.sin(i / 8 * math.pi)
    d.polygon([(x, y), (x + 42, y + 4), (x + 20, y + 52)], fill=cols[i % 4])

# wooden counter
d.rectangle([0, 680, 1024, 1024], fill=(196, 146, 96))
d.rectangle([0, 680, 1024, 704], fill=(214, 166, 112))
for y in range(748, 1024, 58):
    d.line([(0, y), (1024, y)], fill=(172, 122, 76), width=4)

# coffee spill: one long glossy tongue reaching toward the cat
spill = [(210, 828), (360, 786), (540, 800), (668, 848), (690, 896),
         (560, 938), (360, 946), (226, 910), (178, 866)]
d.polygon(spill, fill=(88, 50, 30))
d.polygon([(x + 12, y + 8) for x, y in spill], fill=(112, 66, 38))
for cx, cy, rx in [(360, 852, 110), (540, 884, 76)]:
    d.ellipse([cx - rx, cy - 16, cx + rx, cy + 16], fill=(148, 94, 56, 165))
for cx, cy, r in [(140, 812, 12), (722, 918, 10), (620, 962, 8)]:
    d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(100, 58, 34))

def print_paw(cx, cy, s):
    d.ellipse([cx - s, cy - 0.7 * s, cx + s, cy + 0.7 * s], fill=(58, 32, 20))
    for dx, dy in [(-1.1, -0.9), (-0.38, -1.2), (0.38, -1.2), (1.1, -0.9)]:
        d.ellipse([cx + dx * s - 0.32 * s, cy + dy * s - 0.32 * s,
                   cx + dx * s + 0.32 * s, cy + dy * s + 0.32 * s], fill=(58, 32, 20))
print_paw(596, 876, 28)
print_paw(478, 908, 22)

# fallen teal mug, handle snapped upward, mouth toward the spill
d.rounded_rectangle([168, 646, 372, 796], radius=36, fill=(64, 150, 156),
                    outline=(40, 104, 112), width=6)
d.ellipse([332, 654, 404, 788], fill=(36, 92, 100))
d.ellipse([346, 668, 392, 774], fill=(70, 40, 26))
d.arc([176, 588, 316, 706], start=182, end=352, fill=(40, 104, 112), width=24)
d.rectangle([222, 646, 252, 796], fill=(250, 244, 226))
d.ellipse([272, 692, 322, 742], fill=(250, 244, 226))
d.polygon([(386, 742), (420, 806), (444, 806), (400, 730)], fill=(88, 50, 30))
# steam curls still rising from the spill
for sx in (300, 420):
    for t in range(40):
        x = sx + 16 * math.sin(t / 6.0); y = 780 - t * 3.4
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 255, 255, 120))

# ---------- grey tabby, seated like a statue of innocence ----------
GREY = (150, 158, 170)
DGREY = (106, 114, 128)
CREAM = (250, 248, 242)
INK = (44, 44, 52)

# tail wrapped tight around the base, tip tucked away from the spill
d.arc([588, 676, 1016, 1024], start=298, end=92, fill=DGREY, width=60)
d.arc([588, 676, 1016, 1024], start=298, end=92, fill=GREY, width=42)
for a in range(318, 438, 30):
    x = 802 + 214 * math.cos(math.radians(a)); y = 850 + 174 * math.sin(math.radians(a))
    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=DGREY)

# seated body and pale chest
d.ellipse([600, 462, 964, 942], fill=GREY, outline=DGREY, width=6)
d.ellipse([684, 596, 880, 932], fill=CREAM)
for y in range(552, 856, 64):
    d.arc([606, y, 724, y + 92], start=95, end=205, fill=DGREY, width=13)
    d.arc([840, y, 958, y + 92], start=-25, end=85, fill=DGREY, width=13)

# front legs pressed together, spotless white paws
for lx in (712, 806):
    d.rounded_rectangle([lx, 696, lx + 58, 916], radius=26, fill=GREY, outline=DGREY, width=5)
    d.ellipse([lx - 6, 882, lx + 64, 938], fill=CREAM, outline=DGREY, width=5)
    for tx in (lx + 17, lx + 33):
        d.line([(tx, 900), (tx, 924)], fill=DGREY, width=4)
d.ellipse([596, 878, 706, 940], fill=GREY, outline=DGREY, width=5)
d.ellipse([616, 894, 688, 932], fill=CREAM)

# head
d.ellipse([612, 210, 952, 546], fill=GREY, outline=DGREY, width=6)
for ex, flip in [(640, 1), (924, -1)]:
    d.polygon([(ex, 296), (ex + 16 * flip, 160), (ex + 120 * flip, 244)],
              fill=GREY, outline=DGREY, width=6)
    d.polygon([(ex + 24 * flip, 278), (ex + 34 * flip, 202), (ex + 94 * flip, 246)],
              fill=(244, 178, 186))
for dx in (-54, 0, 54):
    d.line([(782 + dx, 226), (782 + dx, 288)], fill=DGREY, width=13)
d.ellipse([682, 388, 882, 538], fill=CREAM)

# enormous eyes rolled up and to the side, away from the evidence
for ex in (710, 854):
    d.ellipse([ex - 48, 316, ex + 48, 412], fill=(255, 255, 255), outline=INK, width=5)
    d.ellipse([ex - 4, 322, ex + 44, 384], fill=(70, 120, 190))
    d.ellipse([ex + 10, 330, ex + 34, 376], fill=INK)
    d.ellipse([ex + 14, 332, ex + 28, 348], fill=(255, 255, 255))
d.arc([656, 282, 764, 344], start=195, end=330, fill=DGREY, width=10)
d.arc([800, 282, 908, 344], start=210, end=345, fill=DGREY, width=10)

# nose, small mouth, blush, whiskers
d.polygon([(764, 434), (800, 434), (782, 456)], fill=(232, 128, 140), outline=INK, width=3)
d.arc([738, 444, 782, 488], start=15, end=150, fill=INK, width=6)
d.arc([782, 444, 826, 488], start=30, end=165, fill=INK, width=6)
for bx in (666, 898):
    d.ellipse([bx - 34, 424, bx + 34, 464], fill=(246, 164, 150, 150))
for wy, tilt in [(426, -24), (448, 0), (470, 24)]:
    d.line([(694, wy), (562, wy + tilt)], fill=(110, 110, 118), width=5)
    d.line([(870, wy), (1004, wy + tilt)], fill=(110, 110, 118), width=5)

# halo, slightly crooked
d.ellipse([684, 104, 888, 158], outline=(250, 196, 64), width=16)
d.ellipse([684, 104, 888, 158], outline=(255, 228, 140), width=6)
# three sparkle stars of pure innocence
for cx, cy, s in [(596, 250, 20), (962, 300, 16), (640, 420, 13)]:
    d.polygon([(cx, cy - s), (cx + s // 4, cy - s // 4), (cx + s, cy),
               (cx + s // 4, cy + s // 4), (cx, cy + s), (cx - s // 4, cy + s // 4),
               (cx - s, cy), (cx - s // 4, cy - s // 4)], fill=(250, 206, 92))

try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
except OSError:
    font = ImageFont.load_default()
text = "Never seen that mug."
box = d.textbbox((0, 0), text, font=font)
tw = box[2] - box[0]
d.rounded_rectangle([512 - tw // 2 - 34, 928, 512 + tw // 2 + 34, 1002],
                    radius=30, fill=(255, 252, 244, 238), outline=(150, 120, 88), width=5)
d.text((512 - tw // 2, 942), text, font=font, fill=(70, 74, 84))

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
