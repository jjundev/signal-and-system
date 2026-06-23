# -*- coding: utf-8 -*-
"""종합과제5 figure 들을 300-DPI 소스 렌더에서 crop.
박스 좌표는 150-DPI(1241x1754) 기준; 스크립트가 ×2 하여 300-DPI(2482x3508)에서 자른다."""
from pathlib import Path
from PIL import Image

ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
HI = ROOT / "temp" / "jonghap5_hi"
OUT = ROOT / "temp" / "figs_jonghap5"
OUT.mkdir(exist_ok=True)

# name -> (page, x0, y0, x1, y1)  in 150-DPI coords
BOXES = {
    "c18":  (3, 110, 698, 905, 968),   # bottom rail y=940
    "c19":  (3, 110, 1180, 905, 1440),  # bottom rail y=1415
    "c26":  (4, 110, 1002, 1085, 1300), # bottom rail y=1287
    "s30":  (5, 255, 595, 705, 770),    # X(f) axis y=715
    "s31":  (5, 108, 882, 1140, 1108),  # Ω-axis y=1033
    "s32":  (5, 108, 1272, 1140, 1470), # Ω-axis y=1411
    "s33":  (6, 108, 210, 1140, 428),   # Ω-axis y=361
    "s34":  (6, 108, 712, 1140, 1150),  # X(Ω) y=860, Y(Ω) y=1082
    "s39":  (7, 108, 650, 1140, 882),   # Ω-axis y=796
}

cache = {}
for name, (pg, x0, y0, x1, y1) in BOXES.items():
    if pg not in cache:
        cache[pg] = Image.open(HI / f"h-{pg}.png").convert("RGB")
    im = cache[pg]
    crop = im.crop((x0 * 2, y0 * 2, x1 * 2, y1 * 2))
    crop.save(OUT / f"{name}.png")
    print(f"{name}: page{pg}  {crop.size[0]}x{crop.size[1]}px")
