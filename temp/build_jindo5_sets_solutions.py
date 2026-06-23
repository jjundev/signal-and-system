# -*- coding: utf-8 -*-
"""generated/진도고사5/ 기출-미러 해설 3세트 생성 — 종합과제5_sol.pdf 발췌.

전략(build_generated_solutions.py 계승): 수식 재전사 없이 종합과제5_sol.pdf 의
풀이 페이지(typeset 벡터)를 그대로 추출해 reportlab 표지(문항↔원본페이지 매핑표)
뒤에 pypdf 로 병합. 한 페이지에 여러 문항이 조판된 경우 인접 문항 풀이가 일부
동반될 수 있음(표지에 명시).

대응: 진도고사5_세트{1,2,3}_연습.pdf 와 원본 번호 기준 1:1.
산출물: generated/진도고사5/진도고사5_세트{1,2,3}_해설.pdf
의존성: reportlab, pypdf
"""
import sys
import unicodedata
from io import BytesIO
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader, PdfWriter

# ---------- 경로 ----------
ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
TEMP = ROOT / "temp"
OUT_DIR = ROOT / "generated" / "진도고사5"
OUT_DIR.mkdir(parents=True, exist_ok=True)
SRC5 = ROOT / "종합과제" / "종합과제5" / "종합과제5_sol.pdf"

sys.path.insert(0, str(TEMP))
from problib_5 import PROBLEMS as PROB

# ---------- 폰트 ----------
pdfmetrics.registerFont(TTFont("Malgun", r"C:\Windows\Fonts\malgun.ttf"))
pdfmetrics.registerFont(TTFont("MalgunBd", r"C:\Windows\Fonts\malgunbd.ttf"))


def _fix_glyphs(s):
    if not isinstance(s, str):
        return s
    decomposed = unicodedata.normalize("NFD", s)
    out = decomposed.replace("̃", "~").replace("̂", "^")
    out = "".join(ch for ch in out if not (0x0300 <= ord(ch) <= 0x036F))
    out = unicodedata.normalize("NFC", out)
    for k, v in [("−", "-"), ("∗", "*"), ("ℒ", "L"), ("ℱ", "F")]:
        out = out.replace(k, v)
    subs = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
            "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9"}
    sups = {"⁰": "0", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9"}
    for k, v in {**subs, **sups}.items():
        out = out.replace(k, v)
    return out


def _P(text, style):
    return Paragraph(_fix_glyphs(text), style)


# ---------- 스타일 ----------
STYLES = getSampleStyleSheet()
S_HEADER = ParagraphStyle("Header", parent=STYLES["Title"], fontName="MalgunBd",
                          fontSize=13, alignment=0, spaceAfter=4, leading=17)
S_NOTICE = ParagraphStyle("Notice", parent=STYLES["Normal"], fontName="Malgun",
                          fontSize=9.5, leading=13, alignment=0, textColor=HexColor("#222"),
                          borderColor=HexColor("#888"), borderWidth=0.5, borderPadding=6,
                          spaceAfter=8, backColor=HexColor("#f8f8f8"))
S_THEME = ParagraphStyle("Theme", parent=STYLES["Normal"], fontName="MalgunBd",
                         fontSize=11, spaceBefore=7, spaceAfter=2, leading=15,
                         textColor=HexColor("#1F3A93"))
S_MAP = ParagraphStyle("Map", parent=STYLES["Normal"], fontName="Malgun",
                       fontSize=10, leading=15, leftIndent=12, spaceAfter=1)
S_TOC_TITLE = ParagraphStyle("TOCTitle", parent=STYLES["Normal"], fontName="MalgunBd",
                             fontSize=12, spaceBefore=8, spaceAfter=4, leading=16)

# ---------- 문항 제목 (problib_5 재사용) ----------
TITLE5 = {n: PROB[n]["title"] for n in PROB}

# ---------- 기출 3블록 테마 라벨 ----------
T1 = "[1] 연속시간 LTI · ODE 시간응답 · 전달함수·극영점 · BIBO 안정성"
T2 = "[2] 샘플링 · DTFT · DT-LTI 차분시스템 · DFT"
T3 = "[3] DTFT 변조 · 제곱 · 곱 (anti-aliasing)"


def _rng(pages):
    if len(pages) == 1:
        return f"p.{pages[0]}"
    return f"pp.{pages[0]}–{pages[-1]}"


# =====================================================
# 세트 정의 — items: [(theme, src_num, [sol pages 1-indexed]), ...]
#   종합과제5_sol.pdf(34p) 매핑:
#   [1..19]→p1..p19, [20-23]→p20, [24,25]→p21, [26]→pp21-23,
#   [27,28,29]→p24, [30]→pp25-26, [31]→p26, [32]→pp27-28,
#   [33]→pp29-31, [34,35]→p32, [36,37]→p33, [38,39]→p34
# =====================================================
SETS = [
    {"out": "진도고사5_세트1_해설.pdf", "header": "진도고사 5 모의 — 세트 1",
     "subtitle": "1·2차 ODE 시간응답 / 전달함수 / BIBO·4차 안정성 / "
                 "샘플링·DT-LTI 차분시스템 / DTFT 변조",
     "items": [
        (T1, 1, [1]), (T1, 5, [5]), (T1, 6, [6]), (T1, 10, [10]),
        (T1, 13, [13]), (T1, 16, [16]),
        (T1, 21, [20]), (T1, 24, [21]), (T1, 25, [21]),
        (T2, 30, [25, 26]), (T2, 37, [33]), (T2, 38, [34]), (T2, 39, [34]),
        (T3, 32, [27, 28]),
     ]},
    {"out": "진도고사5_세트2_해설.pdf", "header": "진도고사 5 모의 — 세트 2",
     "subtitle": "ODE 시간응답 / 전달함수·회로 / BIBO·회로 / "
                 "역DTFT·DFT 정의·오차 / DTFT 제곱",
     "items": [
        (T1, 2, [2]), (T1, 7, [7]), (T1, 8, [8]), (T1, 11, [11]),
        (T1, 14, [14]), (T1, 18, [18]),
        (T1, 22, [20]), (T1, 23, [20]), (T1, 26, [21, 22, 23]),
        (T2, 31, [26]), (T2, 35, [32]), (T2, 36, [33]),
        (T3, 33, [29, 30, 31]),
     ]},
    {"out": "진도고사5_세트3_해설.pdf", "header": "진도고사 5 모의 — 세트 3",
     "subtitle": "ODE 시간응답 / 전달함수·회로 / BIBO 조건·극효과 / "
                 "DTFT 동기·정의 / DTFT 곱",
     "items": [
        (T1, 3, [3]), (T1, 4, [4]), (T1, 9, [9]), (T1, 12, [12]),
        (T1, 15, [15]), (T1, 17, [17]), (T1, 19, [19]),
        (T1, 20, [20]), (T1, 27, [24]),
        (T2, 28, [24]), (T2, 29, [24]),
        (T3, 34, [32]),
     ]},
]


def _build_cover_bytes(exam, uniq_pages):
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
        title=f"{exam['header']} 종합과제5 발췌 해설", author="신호및시스템")
    story = []
    header_tbl = Table(
        [[_P("Signals & Systems", S_HEADER),
          _P(f"{exam['header']} (종합과제5 발췌 — <font color='#c0392b'><b>해설</b></font>)", S_HEADER),
          _P("2026", S_HEADER)]],
        colWidths=[5.5 * cm, 9.5 * cm, 2.2 * cm])
    header_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (0, 0), "LEFT"), ("ALIGN", (1, 0), (1, 0), "CENTER"),
        ("ALIGN", (2, 0), (2, 0), "RIGHT"), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    story.append(header_tbl)
    story.append(Spacer(1, 0.25 * cm))
    story.append(_P(
        f"본 해설지는 <b>종합과제5</b>에서 발췌한 문항의 <b>모범답안</b>입니다 "
        f"({exam['subtitle']}). 원본 풀이(typeset 벡터)를 그대로 수록했습니다.",
        S_NOTICE))
    story.append(_P(
        "<b>표기 안내.</b> 각 문항은 종합과제5 원본의 번호·소문항 구조를 그대로 따릅니다. "
        "대응 시험지(<b>" + exam['out'].replace('_해설', '_연습') + "</b>)의 문항과 "
        "<font color='#1F3A93'><b>원본 번호 기준 1:1로 대응</b></font>합니다. "
        "한 페이지에 여러 문항이 함께 조판된 경우 인접 문항 풀이가 일부 동반될 수 있습니다.",
        S_NOTICE))
    story.append(Spacer(1, 0.3 * cm))
    story.append(_P("【수록 문항 ↔ 원본 풀이 페이지】", S_TOC_TITLE))
    cur = None
    for theme, num, pages in exam["items"]:
        if theme != cur:
            story.append(_P(theme, S_THEME))
            cur = theme
        title = TITLE5.get(num, "")
        story.append(_P(
            f"<b>[{num}]</b> {title} &nbsp;<font color='#666'>— 원본 {_rng(pages)}</font>",
            S_MAP))
    story.append(Spacer(1, 0.35 * cm))
    story.append(_P(
        f"<b>구성.</b> 표지 1면 + 원본 풀이 {len(uniq_pages)}면 "
        f"(중복 페이지 1회 수록, 오름차순 병합).", S_NOTICE))
    doc.build(story)
    buf.seek(0)
    return buf


def build_solution_pdf(exam):
    src_reader = PdfReader(str(SRC5))
    n_total = len(src_reader.pages)
    uniq = sorted({p for _, _, pages in exam["items"] for p in pages})
    for p in uniq:
        if p > n_total:
            raise ValueError(f"{exam['out']}: 페이지 {p} > 총 {n_total}p (종합과제5_sol.pdf)")
    cover_reader = PdfReader(_build_cover_bytes(exam, uniq))
    writer = PdfWriter()
    for p in cover_reader.pages:
        writer.add_page(p)
    for p in uniq:
        writer.add_page(src_reader.pages[p - 1])  # 1-index -> 0-index
    out_path = OUT_DIR / exam["out"]
    with open(out_path, "wb") as f:
        writer.write(f)
    return out_path, len(writer.pages), len(uniq)


def main():
    # 전 39문항이 정확히 1회씩 수록됐는지 검증
    used = [num for v in SETS for _, num, _ in v["items"]]
    assert sorted(used) == list(range(1, 40)), f"문항 분배 오류: {sorted(used)}"
    for exam in SETS:
        out, n_pages, n_sol = build_solution_pdf(exam)
        print(f"Generated: {out.name}  ({n_pages}p = 표지1 + 풀이{n_sol})")


if __name__ == "__main__":
    main()
