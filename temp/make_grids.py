# -*- coding: utf-8 -*-
"""150-DPI 소스 페이지에 좌표 그리드 오버레이 → figure crop box 판독용."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
SRC = ROOT / "temp" / "jonghap5_src"
OUT = ROOT / "temp" / "jonghap5_grid"
OUT.mkdir(exist_ok=True)

for pg in [3, 4, 5, 6, 7]:
    im = Image.open(SRC / f"p-{pg}.png").convert("RGB")
    W, H = im.size
    d = ImageDraw.Draw(im)
    for x in range(0, W, 50):
        d.line([(x, 0), (x, H)], fill=(255, 0, 0) if x % 200 == 0 else (255, 205, 205), width=1)
    for y in range(0, H, 50):
        d.line([(0, y), (W, y)], fill=(0, 150, 0) if y % 200 == 0 else (205, 255, 205), width=1)
    for x in range(0, W, 200):
        d.text((x + 2, 2), str(x), fill=(0, 0, 255))
        d.text((x + 2, H - 14), str(x), fill=(0, 0, 255))
    for y in range(0, H, 200):
        d.text((2, y + 1), str(y), fill=(0, 0, 255))
    im.save(OUT / f"g-{pg}.png")
    print("page", pg, "size", W, H)
