#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark glass dashboard, orange accent #ff8a3d,
risk matrix (gardens x pests/soil/drought/theft) as the hero, KPI
cards and preventive actions on the side.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#ff8a3d"
GARDENS = [("Rooftop Aurora", [8.0, 3.0, 7.5, 2.0], 5.47),
           ("Beco Verde", [5.5, 8.5, 4.0, 6.5], 6.17),
           ("Escola Girassol", [4.0, 2.5, 5.0, 3.5], 3.73),
           ("Praça Central", [6.5, 6.0, 6.0, 9.0], 6.60),
           ("Quintal Coletivo", [2.5, 2.0, 3.0, 1.5], 2.33)]
COLS = ["PESTS", "SOIL", "DROUGHT", "THEFT"]


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def heat(v):
    if v < 3:
        return (125, 216, 125)
    if v < 5.5:
        return (255, 210, 61)
    if v < 7.5:
        return (255, 138, 61)
    return (255, 77, 77)


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (21, 12, 5))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(21 + int(14 * y / H), 12 + int(6 * y / H), 5))
    d.ellipse([-200, -240, 440, 300], fill=hx(ACCENT) + (52,))
    d.ellipse([840, 440, 1380, 920], fill=(125, 216, 125, 38))
    # top bar pills
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 50), "ARA 1098 · Urban Agriculture Guardian", font=font(24, True), fill=(255, 243, 230))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(42, 20, 0) if i == 0 else (255, 226, 196))
    d.text((52, 116), "Risk matrix · preventive actions", font=font(30, True), fill=(255, 243, 230))
    # hero: risk matrix
    d.rounded_rectangle([48, 172, 742, 700], 32, fill=(255, 255, 255, 16), outline=(255, 255, 255, 50), width=2)
    x_name, x0, cw, ch, y0 = 72, 268, 92, 74, 238
    for j, lab in enumerate(COLS):
        d.text((x0 + j * (cw + 8) + 8, 206), lab, font=font(15, True), fill=(255, 207, 158))
    d.text((x0 + 4 * (cw + 8) + 4, 206), "SCORE", font=font(15, True), fill=(255, 207, 158))
    sel = int(t * len(GARDENS)) % len(GARDENS)
    for i, (name, vals, score) in enumerate(GARDENS):
        y = y0 + i * (ch + 12)
        d.rounded_rectangle([x_name, y, x_name + 184, y + ch], 16,
                            fill=(255, 255, 255, 26) if i == sel else (255, 255, 255, 14),
                            outline=hx(ACCENT) + (255,) if i == sel else (255, 255, 255, 30),
                            width=3 if i == sel else 1)
        words = name.split()
        d.text((x_name + 12, y + 14), words[0], font=font(19, True), fill=(255, 243, 230))
        d.text((x_name + 12, y + 40), " ".join(words[1:]), font=font(17), fill=(232, 195, 154))
        dom = max(range(4), key=lambda j: vals[j])
        for j, v in enumerate(vals):
            x = x0 + j * (cw + 8)
            d.rounded_rectangle([x, y, x + cw, y + ch], 16, fill=heat(v) + (235,),
                                outline=(255, 243, 230, 255) if j == dom else None,
                                width=4 if j == dom else 1)
            d.text((x + 26, y + 24), f"{v:.1f}", font=font(24, True), fill=(28, 15, 2))
        x = x0 + 4 * (cw + 8)
        d.rounded_rectangle([x, y, x + cw - 14, y + ch], 16, fill=(0, 0, 0, 90))
        d.text((x + 8, y + 24), f"{score:.2f}", font=font(22, True), fill=heat(score))
    # side KPI + actions
    cards = [("GARDENS", "5"), ("AVERAGE RISK", "4.86"), ("URGENT ACTIONS", "4")]
    for i, (lab, val) in enumerate(cards):
        y = 172 + i * 118
        d.rounded_rectangle([772, y, 1152, y + 100], 26, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
        d.text((800, y + 16), lab, font=font(17, True), fill=hx(ACCENT))
        d.text((800, y + 42), val, font=font(36, True), fill=(255, 255, 255))
    y = 172 + 3 * 118
    d.rounded_rectangle([772, y, 1152, y + 162], 26, fill=(255, 255, 255, 18), outline=hx(ACCENT) + (200,), width=2)
    d.text((800, y + 16), "PREVENTIVE ACTIONS", font=font(17, True), fill=hx(ACCENT))
    name, vals, _ = GARDENS[sel]
    d.text((800, y + 48), name, font=font(22, True), fill=(255, 243, 230))
    worst = COLS[max(range(4), key=lambda j: vals[j])]
    d.ellipse([800, y + 92, 824, y + 116], fill=heat(max(vals)))
    d.text((836, y + 90), f"{worst} {max(vals):.1f} — act first", font=font(20, True), fill=(255, 232, 214))
    d.rounded_rectangle([48, 718, 1152, 730], 6, fill=(255, 255, 255, 28))
    d.rounded_rectangle([48, 718, 48 + int(1104 * t), 730], 6, fill=hx(ACCENT))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.65).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=160, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
