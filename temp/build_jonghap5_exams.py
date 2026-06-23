# -*- coding: utf-8 -*-
"""generated/ 진도고사5 연습(시험지) 4종 생성 — 종합과제5 발췌.

포맷: build_generated_exams.py V2 (landscape A4, 표지+목차 / 소문항당 1p,
공통부 반복 / 추가 풀이공간 2장). 조립 단위 = 온전한 소스문항(원 번호 보존),
전 39문항을 테마별로 4개 버전에 1회씩 분할 수록.

문항 텍스트: temp/problib_5.py (PROBLEMS).
그림: temp/figs_jonghap5/*.png (종합과제5.pdf 300-DPI 렌더에서 직접 crop).
산출물 (generated/): 진도고사{5,5_2,5_3,5_4}_연습.pdf

의존성: reportlab
"""
import sys
import math
import unicodedata
from pathlib import Path

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image,
)
from reportlab.platypus.flowables import HRFlowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


# ---------- 경로 ----------
ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
TEMP = ROOT / "temp"
FIG_DIR = TEMP / "figs_jonghap5"          # 미리 crop 해 둔 그림
OUT_DIR = ROOT / "generated"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------- 문항 라이브러리 로드 ----------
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
    for k, v in [("−", "-"), ("∗", "*"), ("ℒ", "L"), ("ℱ", "F"),
                 ("&le;", "≤"), ("&ge;", "≥")]:
        out = out.replace(k, v)
    subs = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
            "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9"}
    sups = {"⁰": "0", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9"}
    for k, v in {**subs, **sups}.items():
        out = out.replace(k, v)
    return out


def _P(text, style):
    return Paragraph(_fix_glyphs(text), style)


# ---------- (num) -> (figfile, w_cm, h_cm) ----------
FIGMAP = {
    18: ("c18.png", 15, 5.1),
    19: ("c19.png", 15, 4.9),
    26: ("c26.png", 16, 4.9),
    30: ("s30.png", 9, 3.5),
    31: ("s31.png", 17, 3.72),
    32: ("s32.png", 17, 3.26),
    33: ("s33.png", 17, 3.59),
    34: ("s34.png", 15, 6.37),
    39: ("s39.png", 17, 3.82),
}


# =====================================================
# 스타일 (build_generated_exams.py 와 동일)
# =====================================================
STYLES = getSampleStyleSheet()
S_HEADER = ParagraphStyle("Header", parent=STYLES["Title"], fontName="MalgunBd",
                          fontSize=14, alignment=0, spaceAfter=4, leading=18)
S_NOTICE = ParagraphStyle("Notice", parent=STYLES["Normal"], fontName="Malgun",
                          fontSize=9, leading=12, alignment=0, textColor=HexColor("#222"),
                          borderColor=HexColor("#888"), borderWidth=0.5, borderPadding=6,
                          spaceAfter=8, backColor=HexColor("#f8f8f8"))
S_PROB_TITLE = ParagraphStyle("ProbTitle", parent=STYLES["Normal"], fontName="MalgunBd",
                              fontSize=13, spaceBefore=4, spaceAfter=6, leading=17)
S_PROB_BODY = ParagraphStyle("ProbBody", parent=STYLES["Normal"], fontName="Malgun",
                             fontSize=11, leading=15, spaceAfter=4)
S_TOC = ParagraphStyle("TOC", parent=STYLES["Normal"], fontName="Malgun",
                       fontSize=10.5, leading=16, leftIndent=14, spaceAfter=1)
S_TOC_TITLE = ParagraphStyle("TOCTitle", parent=STYLES["Normal"], fontName="MalgunBd",
                             fontSize=12, spaceBefore=8, spaceAfter=4, leading=16)
S_THEME = ParagraphStyle("Theme", parent=STYLES["Normal"], fontName="MalgunBd",
                         fontSize=11, spaceBefore=6, spaceAfter=1, leading=15,
                         textColor=HexColor("#1F3A93"))
S_BLANK_HEADER = ParagraphStyle("BlankHeader", parent=STYLES["Normal"], fontName="MalgunBd",
                                fontSize=12, alignment=1, spaceAfter=6, textColor=HexColor("#1F3A93"))
S_PROGRESS = ParagraphStyle("Progress", parent=STYLES["Normal"], fontName="MalgunBd",
                            fontSize=11, alignment=2, textColor=HexColor("#1F3A93"), leading=15)
S_SUB_LARGE = ParagraphStyle("SubLarge", parent=STYLES["Normal"], fontName="Malgun",
                             fontSize=12, leading=17, leftIndent=12, spaceAfter=4)
S_SCORE = ParagraphStyle("Score", parent=STYLES["Normal"], fontName="MalgunBd",
                         fontSize=10, alignment=2, textColor=HexColor("#1F3A93"))


# =====================================================
# 시험지 정의 — 전 39문항을 테마별로 4개 버전에 1회씩
# =====================================================
TA = "A. LTI ODE 시간응답 (영입력·영상태 / 과도·정상)"
TB = "B. 전달함수 · 극·영점 · 주파수응답"
TC = "C. BIBO 안정성 · 극 위치"
TD = "D. DTFT (이산시간 푸리에 변환)"
TE = "E. DFT · DT LTI 시스템"

VERSIONS = [
    {"out": "진도고사5_연습.pdf", "header": "진도고사 5",
     "subtitle": "1·2차 ODE 시간응답 / 전달함수·주파수응답 / BIBO / DTFT 변조 / DFT 정의",
     "items": [(TA, 1), (TA, 5), (TA, 9), (TB, 13), (TB, 17),
               (TC, 21), (TC, 25), (TD, 28), (TD, 32), (TE, 35)]},
    {"out": "진도고사5_2_연습.pdf", "header": "진도고사 5-2",
     "subtitle": "ODE 시간응답 / 전달함수·회로 / BIBO·회로 / DTFT 제곱 / DFT 오차",
     "items": [(TA, 2), (TA, 6), (TA, 10), (TB, 14), (TB, 18),
               (TC, 22), (TC, 26), (TD, 29), (TD, 33), (TE, 36)]},
    {"out": "진도고사5_3_연습.pdf", "header": "진도고사 5-3",
     "subtitle": "ODE 시간응답 / 전달함수·회로 / BIBO·극효과 / 샘플링·DTFT 곱",
     "items": [(TA, 3), (TA, 7), (TA, 11), (TB, 15), (TB, 19),
               (TC, 23), (TC, 27), (TD, 30), (TD, 34)]},
    {"out": "진도고사5_4_연습.pdf", "header": "진도고사 5-4",
     "subtitle": "ODE 시간응답 / 전달함수 / BIBO 조건 / 역DTFT / DT LTI 차분시스템",
     "items": [(TA, 4), (TA, 8), (TA, 12), (TB, 16), (TC, 20),
               (TC, 24), (TD, 31), (TE, 37), (TE, 38), (TE, 39)]},
]


def score_of(subs):
    return 15 if (len(subs) == 1 and not subs[0][0]) else 10 * len(subs)


def time_of(subs):
    return max(6, 4 * len(subs) + 4)


def make_prob(num):
    src = PROB[num]
    subs = src["subs"]
    fig = FIGMAP.get(num)
    return {
        "num": num, "title": src["title"], "intro": src.get("intro", ""),
        "subs": subs, "time": f"{time_of(subs)}분", "total": score_of(subs),
        "image": fig[0] if fig else None,
        "image_w_cm": fig[1] if fig else 0, "image_h_cm": fig[2] if fig else 0,
    }


# =====================================================
# PDF 빌드
# =====================================================
def _build_cover(version, probs):
    items = []
    n_pages = 1 + sum(len(p["subs"]) for p in probs) + 2
    n_sheets = math.ceil(n_pages / 2)
    header_tbl = Table(
        [[_P("Signals & Systems", S_HEADER),
          _P(f"{version['header']} (종합과제5 발췌 — "
             f"<font color='#c0392b'><b>연습</b></font>)", S_HEADER),
          _P("2026", S_HEADER)]],
        colWidths=[9 * cm, 11 * cm, 5 * cm])
    header_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (0, 0), "LEFT"), ("ALIGN", (1, 0), (1, 0), "CENTER"),
        ("ALIGN", (2, 0), (2, 0), "RIGHT"), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    items.append(header_tbl)
    items.append(Spacer(1, 0.3 * cm))
    items.append(_P(
        f"본 문제는 <b>종합과제5</b> 발췌 <b>연습용 시험지</b>입니다 "
        f"({version['subtitle']}). 각 문항은 종합과제5 원본의 <b>번호를 그대로 사용</b>하며, "
        f"풀이는 <font color='#1F3A93'><b>종합과제5_sol.pdf 의 동일 번호</b></font>를 참조하세요.",
        S_NOTICE))
    items.append(_P(
        "<b>공통 채점 지시.</b> (1) 최소한의 풀이과정 없이는 정답 불인정. "
        "(2) 시간응답 문항은 영입력·영상태(또는 과도·정상) 분해를 명시. "
        "(3) 모든 위상(phase) 값은 -π ≤ θ &lt; π (또는 ≤ π) 범위로 표기. "
        "(4) 극·영점도(pole-zero) 및 plot 문항은 축·위치·크기 표기 없이는 부분점수 불가. "
        "(5) 배점은 소문항 수 기준 임시 배분이며 실제 시험과 다를 수 있음.", S_NOTICE))
    items.append(Spacer(1, 0.4 * cm))
    items.append(_P("【문항 목차】", S_TOC_TITLE))
    total_score = total_time = 0
    cur = None
    for (theme, num), prob in zip(version["items"], probs):
        if theme != cur:
            items.append(_P(theme, S_THEME)); cur = theme
        items.append(_P(
            f"<b>[{num}]</b> ({prob['time']}, {prob['total']}점) {prob['title']}", S_TOC))
        total_score += prob["total"]; total_time += int(prob["time"].replace("분", ""))
    items.append(Spacer(1, 0.3 * cm))
    items.append(_P(f"<b>총점</b> {total_score}점,  <b>권장 시간</b> {total_time}분", S_TOC_TITLE))
    items.append(Spacer(1, 0.35 * cm))
    items.append(_P(
        "<b>인쇄 안내.</b> 소문항 (a)/(b)/... 별로 페이지가 분리되며 공통부(제목·도입·그림)는 "
        f"반복 표시됩니다. <b>총 {n_pages}페이지 (양면 권장 {n_sheets}장, 마지막 2면은 추가 풀이 공간).</b>",
        S_NOTICE))
    return items


def _build_subpage(prob, label, text, idx, total_subs):
    items = []
    progress = f"<b>[{prob['num']}]</b> {label or '·'} / 총 {total_subs}문항"
    title_row = Table(
        [[_P(f"[{prob['num']}] ({prob['time']}, {prob['total']}점) {prob['title']}", S_PROB_TITLE),
          _P(progress, S_PROGRESS)]], colWidths=[19 * cm, 6 * cm])
    title_row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    items.append(title_row)
    if prob["intro"]:
        items.append(_P(prob["intro"], S_PROB_BODY))
    if prob.get("image"):
        img = FIG_DIR / prob["image"]
        if img.exists():
            items.append(Spacer(1, 0.12 * cm))
            items.append(Image(str(img), width=prob["image_w_cm"] * cm,
                               height=prob["image_h_cm"] * cm, kind="proportional"))
            items.append(Spacer(1, 0.12 * cm))
    items.append(Spacer(1, 0.2 * cm))
    items.append(HRFlowable(width="100%", thickness=0.5, color=HexColor("#999")))
    items.append(Spacer(1, 0.3 * cm))
    sc = prob["total"] // total_subs if total_subs else prob["total"]
    body = f"<b>{label}</b> {text}" if label else text
    sub_row = Table([[_P(body, S_SUB_LARGE), _P(f"+{sc}", S_SCORE)]], colWidths=[22 * cm, 3 * cm])
    sub_row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    items.append(sub_row)
    return items


def build_pdf(version):
    probs = [make_prob(num) for _, num in version["items"]]
    out_pdf = OUT_DIR / version["out"]
    doc = SimpleDocTemplate(
        str(out_pdf), pagesize=landscape(A4),
        leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.5 * cm, bottomMargin=1.5 * cm,
        title=f"{version['header']} 종합과제5 발췌 연습", author="신호및시스템")
    story = []
    story.extend(_build_cover(version, probs))
    story.append(PageBreak())
    flat = [(p, lbl, txt) for p in probs for (lbl, txt) in p["subs"]]
    for i, (p, lbl, txt) in enumerate(flat):
        story.extend(_build_subpage(p, lbl, txt, i, len(p["subs"])))
        if i != len(flat) - 1:
            story.append(PageBreak())
    for n in (1, 2):
        story.append(PageBreak())
        story.extend([Spacer(1, 0.5 * cm), _P(f"【추가 풀이 공간 — {n}】", S_BLANK_HEADER)])
    doc.build(story)
    n_pages = 1 + len(flat) + 2
    return out_pdf, n_pages, sum(p["total"] for p in probs)


def main():
    missing = [f for (f, *_rest) in FIGMAP.values() if not (FIG_DIR / f).exists()]
    if missing:
        raise SystemExit(f"[ERROR] 누락된 그림: {missing} (먼저 crop_figs.py 실행)")
    for v in VERSIONS:
        out, n_pages, total = build_pdf(v)
        n_items = len(v["items"])
        print(f"Generated: {out.name}  ({n_pages}p, {total}점, 문항 {n_items}개)")


if __name__ == "__main__":
    main()
