# -*- coding: utf-8 -*-
"""figure 위치 자동 탐지: 긴 수평 dark run(축/회로 rail)이 있는 행을 찾아
   band 로 묶고, 각 band 주변의 ink 범위로 figure bbox 추정 (150-DPI 좌표)."""
import numpy as np
from PIL import Image
from pathlib import Path

ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
SRC = ROOT / "temp" / "jonghap5_src"

def longest_run(row_bool):
    if not row_bool.any():
        return 0
    padded = np.concatenate(([0], row_bool.view(np.int8), [0]))
    idx = np.flatnonzero(np.diff(padded))
    return int((idx[1::2] - idx[0::2]).max())

for pg in [3, 4, 5, 6, 7]:
    a = np.array(Image.open(SRC / f"p-{pg}.png").convert("L")) < 110
    H, W = a.shape
    runs = np.array([longest_run(a[y]) for y in range(H)])
    rows_ink = a[:, 80:1160].any(axis=1)        # any ink in content cols
    axis_rows = np.flatnonzero(runs >= 230)      # long horizontal lines
    # group axis rows into bands (gap <= 45)
    bands = []
    if len(axis_rows):
        s = p = axis_rows[0]
        for r in axis_rows[1:]:
            if r - p <= 45:
                p = r
            else:
                bands.append((s, p)); s = p = r
        bands.append((s, p))
    print(f"=== page {pg} ===  raw axis-line bands (long horizontal runs):")
    for (s, p) in bands:
        xl, xr = np.flatnonzero(a[s:p + 1, :].any(axis=0))[[0, -1]]
        print(f"  line y:{s}-{p}  x:{xl}-{xr}")
