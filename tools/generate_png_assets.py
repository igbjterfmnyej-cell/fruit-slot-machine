from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "static" / "assets"
SIZE = 256


def font(size):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def canvas():
    return Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))


def save(name, draw_fn):
    img = canvas()
    draw = ImageDraw.Draw(img)
    draw_fn(draw)
    img.save(OUT / f"{name}.png")


def centered_text(draw, text, y, size, fill, stroke=(0, 0, 0, 255), stroke_width=2):
    fnt = font(size)
    box = draw.textbbox((0, 0), text, font=fnt, stroke_width=stroke_width)
    x = (SIZE - (box[2] - box[0])) / 2
    draw.text((x, y), text, font=fnt, fill=fill, stroke_fill=stroke, stroke_width=stroke_width)


def apple(draw):
    draw.line((118, 58, 136, 25, 157, 47), fill=(92, 55, 22, 255), width=14)
    draw.polygon([(155, 42), (206, 30), (224, 66), (173, 70)], fill=(66, 174, 73, 255))
    draw.ellipse((35, 67, 141, 218), fill=(232, 38, 46, 255), outline=(142, 18, 24, 255), width=10)
    draw.ellipse((115, 67, 221, 218), fill=(232, 38, 46, 255), outline=(142, 18, 24, 255), width=10)
    draw.ellipse((72, 92, 103, 123), fill=(255, 139, 145, 180))


def bar(draw):
    draw.rounded_rectangle((28, 77, 228, 179), radius=22, fill=(14, 14, 14, 255), outline=(244, 215, 91, 255), width=14)
    centered_text(draw, "BAR", 100, 58, (255, 255, 255, 255), stroke_width=3)


def bar_stack(draw):
    draw.rounded_rectangle((34, 25, 222, 86), radius=15, fill=(14, 14, 14, 255), outline=(244, 215, 91, 255), width=10)
    draw.rounded_rectangle((34, 170, 222, 231), radius=15, fill=(14, 14, 14, 255), outline=(244, 215, 91, 255), width=10)
    centered_text(draw, "BAR", 38, 36, (255, 255, 255, 255), stroke_width=2)
    centered_text(draw, "BAR", 183, 36, (255, 255, 255, 255), stroke_width=2)


def bell(draw):
    draw.rounded_rectangle((94, 20, 162, 61), radius=18, fill=(255, 228, 119, 255), outline=(157, 100, 18, 255), width=10)
    draw.pieslice((51, 38, 205, 208), 180, 360, fill=(255, 201, 40, 255), outline=(157, 100, 18, 255), width=12)
    draw.polygon([(50, 125), (206, 125), (224, 194), (32, 194)], fill=(255, 201, 40, 255), outline=(157, 100, 18, 255))
    draw.ellipse((108, 185, 148, 225), fill=(157, 100, 18, 255))
    draw.arc((75, 86, 182, 157), 195, 340, fill=(255, 241, 154, 255), width=10)


def diamond_bonus(draw):
    draw.polygon([(128, 12), (202, 69), (128, 145), (54, 69)], fill=(127, 240, 255, 255), outline=(255, 255, 255, 255))
    draw.line((54, 69, 202, 69), fill=(62, 166, 197, 255), width=4)
    draw.polygon([(86, 148), (128, 182), (86, 225), (44, 182)], fill=(159, 247, 255, 255), outline=(255, 255, 255, 255))
    draw.polygon([(170, 148), (212, 182), (170, 225), (128, 182)], fill=(159, 247, 255, 255), outline=(255, 255, 255, 255))


def double_star(draw):
    star(draw, 88, 92, 75, (255, 226, 77, 255))
    star(draw, 163, 154, 58, (255, 188, 50, 255))


def star(draw, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        radius = r if i % 2 == 0 else r * 0.42
        angle = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + math.cos(angle) * radius, cy + math.sin(angle) * radius))
    draw.polygon(pts, fill=fill, outline=(179, 110, 10, 255))


def full_power(draw):
    draw.ellipse((43, 43, 213, 213), fill=(50, 70, 216, 255), outline=(255, 244, 163, 255), width=12)
    star(draw, 128, 128, 82, (255, 216, 61, 255))
    centered_text(draw, "ALL", 107, 42, (139, 44, 9, 255), stroke=(255, 246, 190, 255), stroke_width=2)


def gold(draw):
    draw.rounded_rectangle((43, 130, 213, 197), radius=13, fill=(255, 202, 53, 255), outline=(158, 104, 16, 255), width=10)
    draw.rounded_rectangle((72, 72, 184, 137), radius=13, fill=(255, 224, 107, 255), outline=(158, 104, 16, 255), width=10)
    centered_text(draw, "G", 142, 36, (139, 44, 9, 255), stroke=(255, 234, 117, 255), stroke_width=1)


def mango(draw):
    draw.ellipse((35, 20, 205, 228), fill=(255, 197, 59, 255), outline=(215, 111, 25, 255), width=12)
    draw.arc((63, 38, 184, 218), 275, 96, fill=(255, 143, 33, 255), width=10)
    draw.ellipse((72, 76, 108, 102), fill=(255, 241, 168, 180))


def orange(draw):
    draw.line((128, 64, 140, 31, 158, 51), fill=(91, 53, 20, 255), width=12)
    draw.polygon([(155, 49), (205, 39), (221, 75), (172, 78)], fill=(67, 170, 69, 255))
    draw.ellipse((47, 65, 209, 227), fill=(255, 145, 28, 255), outline=(185, 77, 16, 255), width=12)
    draw.ellipse((88, 96, 124, 132), fill=(255, 208, 139, 170))


def seven(draw):
    draw.polygon([(55, 37), (203, 37), (130, 225), (75, 225), (132, 89), (55, 89)], fill=(232, 34, 42, 255), outline=(255, 240, 194, 255))
    draw.line((66, 51, 184, 51), fill=(255, 130, 136, 255), width=13)


def watermelon(draw):
    draw.pieslice((28, 68, 228, 238), 0, 180, fill=(45, 187, 84, 255), outline=(17, 105, 46, 255), width=12)
    draw.pieslice((58, 86, 198, 216), 0, 180, fill=(255, 77, 85, 255))
    draw.line((58, 151, 198, 151), fill=(255, 255, 255, 255), width=9)
    draw.ellipse((103, 165, 116, 190), fill=(59, 27, 24, 255))
    draw.ellipse((140, 166, 153, 191), fill=(59, 27, 24, 255))


def spade(draw):
    import math
    cx, cy = 128, 128
    pts_body = []
    for t in range(100):
        frac = t / 99.0
        angle = math.pi * 0.08 + frac * math.pi * 0.84
        r = 75 + 20 * math.sin(angle)
        x = cx + r * math.cos(angle - math.pi / 2)
        y = 30 + (1 - math.cos(angle - math.pi / 2)) * 80
        pts_body.append((x, y))
    pts_body = [(cx, 20)] + pts_body + [(cx, 180)]
    draw.polygon(pts_body, fill=(30, 30, 55, 255))
    draw.ellipse((55, 90, 135, 185), fill=(35, 35, 60, 255))
    draw.ellipse((121, 90, 201, 185), fill=(35, 35, 60, 255))
    draw.polygon([(cx, 20), (cx - 55, 130), (cx + 55, 130)], fill=(30, 30, 55, 255))
    draw.polygon([(105, 160), (151, 160), (148, 220), (108, 220)], fill=(35, 35, 60, 255))
    draw.ellipse((90, 210, 166, 232), fill=(35, 35, 60, 255))
    draw.ellipse((70, 100, 110, 140), fill=(100, 100, 150, 80))


def heart(draw):
    cx, cy = 128, 138
    draw.ellipse((40, 50, 134, 150), fill=(212, 42, 42, 255))
    draw.ellipse((122, 50, 216, 150), fill=(212, 42, 42, 255))
    draw.polygon([(40, 110), (cx, 220), (216, 110)], fill=(212, 42, 42, 255))
    draw.ellipse((40, 50, 134, 150), fill=(230, 60, 70, 255))
    draw.ellipse((122, 50, 216, 150), fill=(230, 60, 70, 255))
    draw.polygon([(48, 108), (cx, 215), (208, 108)], fill=(212, 42, 42, 255))
    draw.ellipse((58, 62, 108, 112), fill=(255, 140, 150, 120))


def club(draw):
    cx, cy = 128, 128
    draw.ellipse((80, 30, 176, 126), fill=(26, 92, 26, 255))
    draw.ellipse((35, 85, 131, 181), fill=(26, 92, 26, 255))
    draw.ellipse((125, 85, 221, 181), fill=(26, 92, 26, 255))
    draw.polygon([(105, 155), (151, 155), (148, 218), (108, 218)], fill=(26, 92, 26, 255))
    draw.ellipse((90, 208, 166, 232), fill=(26, 92, 26, 255))
    draw.ellipse((92, 42, 132, 82), fill=(80, 180, 80, 80))
    draw.ellipse((50, 97, 90, 137), fill=(80, 180, 80, 80))


def diamond_suit(draw):
    cx, cy = 128, 128
    pts = [(cx, 22), (228, cy), (cx, 234), (28, cy)]
    draw.polygon(pts, fill=(212, 42, 42, 255), outline=(107, 16, 16, 255), width=6)
    inner = [(cx, 40), (210, cy), (cx, 216), (46, cy)]
    draw.polygon(inner, fill=(230, 60, 70, 255))
    draw.polygon([(cx, 40), (210, cy), (cx, 216)], fill=(200, 35, 35, 255))
    draw.polygon([(90, 70), (130, 70), (110, 110)], fill=(255, 150, 150, 70))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    save("apple", apple)
    save("bar", bar)
    save("bar-stack", bar_stack)
    save("bell", bell)
    save("diamond-bonus", diamond_bonus)
    save("double-star", double_star)
    save("full-power", full_power)
    save("gold", gold)
    save("mango", mango)
    save("orange", orange)
    save("seven", seven)
    save("watermelon", watermelon)
    save("spade", spade)
    save("heart", heart)
    save("club", club)
    save("diamond", diamond_suit)


if __name__ == "__main__":
    main()
