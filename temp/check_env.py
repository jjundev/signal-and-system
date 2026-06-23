# 제출 PDF 생성 전 환경/폰트 글리프 점검
import os
try:
    import reportlab
    print("reportlab:", reportlab.Version)
except Exception as e:
    print("reportlab MISSING:", e)

fonts = {
    "malgun":   r"C:\Windows\Fonts\malgun.ttf",
    "malgunbd": r"C:\Windows\Fonts\malgunbd.ttf",
}
for k, p in fonts.items():
    print(f"{k} exists:", os.path.exists(p), p)

# 본문에 실제 쓰일 수학 기호 글리프가 Malgun에 있는지 확인
try:
    from fontTools.ttLib import TTFont
    f = TTFont(fonts["malgun"])
    cmap = f.getBestCmap()
    tests = "√∠πΩ≈±²³½→↑·×−∞Σδθ°✓‑—…⁻"
    print("--- glyph coverage (malgun.ttf) ---")
    miss = []
    for ch in tests:
        ok = ord(ch) in cmap
        if not ok: miss.append(ch)
        print(f"  U+{ord(ch):04X} {ch} -> {'OK' if ok else 'MISSING'}")
    print("MISSING:", miss)
except Exception as e:
    print("fontTools not available:", e)
