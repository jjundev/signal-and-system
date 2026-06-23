# -*- coding: utf-8 -*-
"""
generated/ 종합과제1·2 해설 6종 생성 (종합과제1·2 발췌, 버전별 1:1).

전략(build_generated_solutions.py 계승): 수식 재전사 없이 종합과제N_sol.pdf 의
풀이 페이지(typeset vector)를 그대로 추출해 reportlab 표지(버전 매핑표 포함) 뒤에
pypdf 로 병합. 페이지 공유 시 인접 문항 풀이가 일부 동반될 수 있음(표지에 명시).

문항 제목: temp/problib_1,2.py 의 src["title"] 재사용.
산출물:
  종합과제/generated/종합과제1/종합과제{1,1_2,1_3}_해설.pdf
  종합과제/generated/종합과제2/종합과제{2,2_2,2_3}_해설.pdf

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
GEN_DIR = ROOT / "종합과제" / "generated"
OUT_DIRS = {"1": GEN_DIR / "종합과제1", "2": GEN_DIR / "종합과제2"}
for d in OUT_DIRS.values():
    d.mkdir(parents=True, exist_ok=True)
SRC1 = ROOT / "종합과제" / "종합과제1" / "종합과제1_sol.pdf"
SRC2 = ROOT / "종합과제" / "종합과제2" / "종합과제2_sol.pdf"

# ---------- 문항 제목 (problib 재사용) ----------
sys.path.insert(0, str(TEMP))
from problib_1 import PROBLEMS as P1
from problib_2 import PROBLEMS as P2
TITLE1 = {n: P1[n]["title"] for n in P1}
TITLE2 = {n: P2[n]["title"] for n in P2}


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
    for k, v in [("−", "-"), ("∗", "*"), ("ℒ", "L"), ("ℱ", "F"), ("⁄", "/")]:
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


# ---------- 테마 (연습과 동일) ----------
A1 = "A. 신호·시스템 기본 개념"
B1 = "B. 복소수 (직교형 ↔ Euler형)"
C1 = "C. 에너지·전력 · 정현파"
D1 = "D. 신호 변환 · 스케치"
E1 = "E. 임펄스 함수 · LTI 판별"
A2 = "A. LTI 입출력 관계 · zero-state"
B2 = "B. 단위계단·임펄스 분해 · 시스템 응답"
C2 = "C. 합성곱 (합성곱합·합성곱적분)"
D2 = "D. 정현파 · 선스펙트럼"
E2 = "E. LTI 주파수응답 · 출력"


def _rng(pages):
    if len(pages) == 1:
        return f"p.{pages[0]}"
    return f"pp.{pages[0]}-{pages[-1]}"


# =====================================================
# 시험지별 정의  (items: [(theme, src_num, [pages 1-indexed]), ...])
#   pages = 종합과제N_sol.pdf 내 풀이 페이지(1-index).
# =====================================================
EXAMS = [
    # ---------- 종합과제1 (← Homework 1, sol 20p) ----------
    {"out": "종합과제1_해설.pdf", "hw": "1", "header": "종합과제 1", "src": SRC1, "titles": TITLE1,
     "subtitle": "복소수 연산 · 에너지/전력 · 정현파 (개념 포함)",
     "items": [
        (A1, 1, [1]), (A1, 6, [3]),
        (B1, 3, [1]), (B1, 4, [2]), (B1, 5, [2]),
        (C1, 10, [4]), (C1, 19, [20]),
     ]},
    {"out": "종합과제1_2_해설.pdf", "hw": "1", "header": "종합과제 1-2", "src": SRC1, "titles": TITLE1,
     "subtitle": "신호 변환·스케치 (반전·스케일·합성·표본화)",
     "items": [
        (A1, 7, [3]), (A1, 17, [18]),
        (D1, 11, [5]), (D1, 12, [6]), (D1, 13, [7]), (D1, 14, [8]),
     ]},
    {"out": "종합과제1_3_해설.pdf", "hw": "1", "header": "종합과제 1-3", "src": SRC1, "titles": TITLE1,
     "subtitle": "임펄스 함수 · 시스템 성질(선형성·시불변성)",
     "items": [
        (A1, 2, [1]), (A1, 8, [3]), (A1, 9, [3]), (A1, 18, [19]),
        (E1, 15, [9, 10]), (E1, 16, [11, 12, 13, 14, 15, 16, 17]),
     ]},

    # ---------- 종합과제2 (← Homework 2, sol 38p) ----------
    {"out": "종합과제2_해설.pdf", "hw": "2", "header": "종합과제 2", "src": SRC2, "titles": TITLE2,
     "subtitle": "LTI 입출력 · 계단/임펄스 분해 · 시스템 응답",
     "items": [
        (A2, 1, [1]), (A2, 3, [1]),
        (B2, 5, [3]), (B2, 6, [4]), (B2, 7, [5]), (B2, 8, [6]), (B2, 9, [7]), (B2, 10, [8]),
     ]},
    {"out": "종합과제2_2_해설.pdf", "hw": "2", "header": "종합과제 2-2", "src": SRC2, "titles": TITLE2,
     "subtitle": "합성곱 (DT·CT, 해석적·도식적)",
     "items": [
        (A2, 2, [1]), (A2, 4, [2]),
        (C2, 11, [9, 10, 11]), (C2, 12, [12]), (C2, 13, [13, 14, 15, 16, 17]),
        (C2, 14, [18, 19, 20]), (C2, 15, [21]), (C2, 16, [22, 23, 24, 25, 26]), (C2, 17, [27]),
     ]},
    {"out": "종합과제2_3_해설.pdf", "hw": "2", "header": "종합과제 2-3", "src": SRC2, "titles": TITLE2,
     "subtitle": "정현파 · 선스펙트럼 · LTI 주파수응답",
     "items": [
        (D2, 18, [28, 29]), (D2, 19, [29]), (D2, 20, [30, 31]),
        (E2, 21, [32, 33, 34]), (E2, 22, [35]), (E2, 23, [36, 37, 38]),
     ]},
]


def _build_cover_bytes(exam, hw_label, uniq_pages):
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
        title=f"{exam['header']} 종합과제 발췌 해설", author="신호및시스템",
    )
    story = []
    header_tbl = Table(
        [[_P("Signals & Systems", S_HEADER),
          _P(f"{exam['header']} (종합과제 발췌 — <font color='#c0392b'><b>해설</b></font>)", S_HEADER),
          _P("2026", S_HEADER)]],
        colWidths=[5.5 * cm, 9.5 * cm, 2.2 * cm],
    )
    header_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (0, 0), "LEFT"),
        ("ALIGN", (1, 0), (1, 0), "CENTER"),
        ("ALIGN", (2, 0), (2, 0), "RIGHT"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(header_tbl)
    story.append(Spacer(1, 0.25 * cm))
    story.append(_P(
        f"본 해설지는 <b>{hw_label}</b>에서 발췌한 문항의 <b>모범답안</b>입니다 "
        f"({exam['subtitle']}). 원본 풀이(typeset 벡터)를 그대로 수록했으며, 채점 +점·기준 주석이 "
        f"함께 표시될 수 있습니다.", S_NOTICE))
    story.append(_P(
        "<b>표기 안내.</b> 각 문항은 종합과제 원본의 번호·소문항 구조를 그대로 따릅니다. "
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
        title = exam["titles"].get(num, "")
        story.append(_P(
            f"<b>[{num}]</b> {title} &nbsp;<font color='#666'>- 원본 {_rng(pages)}</font>",
            S_MAP))
    story.append(Spacer(1, 0.35 * cm))
    story.append(_P(
        f"<b>구성.</b> 표지 1면 + 원본 풀이 {len(uniq_pages)}면 "
        f"(중복 페이지 1회 수록, 오름차순 병합).",
        S_NOTICE))
    doc.build(story)
    buf.seek(0)
    return buf


def build_solution_pdf(exam):
    src_reader = PdfReader(str(exam["src"]))
    n_total = len(src_reader.pages)

    uniq = sorted({p for _, _, pages in exam["items"] for p in pages})
    for p in uniq:
        if p > n_total:
            raise ValueError(f"{exam['out']}: 페이지 {p} > 총 {n_total}p ({exam['src'].name})")

    hw_label = "종합과제1" if exam["src"] == SRC1 else "종합과제2"
    cover_reader = PdfReader(_build_cover_bytes(exam, hw_label, uniq))

    writer = PdfWriter()
    for p in cover_reader.pages:
        writer.add_page(p)
    for p in uniq:
        writer.add_page(src_reader.pages[p - 1])  # 1-index -> 0-index

    out_path = OUT_DIRS[exam["hw"]] / exam["out"]
    with open(out_path, "wb") as f:
        writer.write(f)
    return out_path, len(writer.pages), len(uniq)


def main():
    for exam in EXAMS:
        out, n_pages, n_sol = build_solution_pdf(exam)
        rel = out.relative_to(ROOT)
        print(f"Generated: {rel}  ({n_pages}p = 표지1 + 풀이{n_sol})")


if __name__ == "__main__":
    main()
