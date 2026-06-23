# -*- coding: utf-8 -*-
"""
진도고사5 (from_the_past/진도고사5.pdf) → 연습/해설 PDF 2종 생성.

  진도고사5_연습.pdf : 문제 [1][2][3] 을 V2 형식(가로 A4, 소문항당 1페이지,
                       공통부 반복 + 추가 풀이공간 2장)으로 재편 — reportlab 조판.
  진도고사5_해설.pdf : 세로 A4 표지 1면 + 소스 PDF 풀이 페이지(4~11p) pypdf 병합
                       (수식 재전사 X, 원본 벡터·채점주석 보존).

소스 구조: 진도고사5.pdf 11p = [문제 1~3p | 풀이 4~11p].  풀이 0-index slice = (3, 11).
산출물 위치: from_the_past/ (기존 진도고사3/4 _연습·_해설 과 동일 폴더).

참조: temp/build_4exams.py (연습 V2), temp/build_4solutions.py (해설 병합).
의존성: reportlab, matplotlib, pypdf
"""
import math
import unicodedata
from io import BytesIO
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "cm"

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Image,
)
from reportlab.platypus.flowables import HRFlowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from pypdf import PdfReader, PdfWriter


# ---------- 경로 ----------
ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
SRC_DIR = ROOT / "from_the_past"
OUT_DIR = ROOT / "from_the_past"
FIG_DIR = ROOT / "temp" / "figs_jindo5"
FIG_DIR.mkdir(parents=True, exist_ok=True)

SRC_PDF = SRC_DIR / "진도고사5.pdf"
SOL_SLICE = (3, 11)            # 0-index, end-exclusive (풀이 4~11p)


# ---------- 폰트 ----------
pdfmetrics.registerFont(TTFont("Malgun", r"C:\Windows\Fonts\malgun.ttf"))
pdfmetrics.registerFont(TTFont("MalgunBd", r"C:\Windows\Fonts\malgunbd.ttf"))


# ---------- 글리프 호환 ----------
def _fix_glyphs(s):
    if not isinstance(s, str):
        return s
    decomposed = unicodedata.normalize("NFD", s)
    out = decomposed.replace("̃", "~").replace("̂", "^")
    out = "".join(ch for ch in out if not (0x0300 <= ord(ch) <= 0x036F))
    out = unicodedata.normalize("NFC", out)
    for k, v in [("−", "-"), ("∗", "*"), ("ℒ", "L"), ("ℱ", "F")]:
        out = out.replace(k, v)
    return out


def _P(text, style):
    return Paragraph(_fix_glyphs(text), style)


# =====================================================
# 1. 그래프 ([3] 의 X(ω) 사각 스펙트럼)
# =====================================================

def make_fig_p3_xw():
    """[3] X(ω): rect, |ω| <= 20π 진폭 1."""
    fig, ax = plt.subplots(figsize=(7.0, 2.4))
    b = 20 * math.pi
    ax.plot([-1.6 * b, -b, -b, b, b, 1.6 * b], [0, 0, 1, 1, 0, 0], "k-", lw=1.6)
    ax.axhline(0, color="k", lw=0.6)
    ax.axvline(0, color="k", lw=0.6)
    ax.set_xlim(-1.7 * b, 1.7 * b)
    ax.set_ylim(-0.2, 1.5)
    ax.set_xticks([-b, 0, b])
    ax.set_xticklabels([r"$-20\pi$", "0", r"$+20\pi$"])
    ax.set_yticks([1])
    ax.text(0.5 * b, 1.18, "X(ω)", fontsize=12, ha="center")
    ax.text(1.62 * b, -0.05, "ω", fontsize=12, ha="right", va="top")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    out = FIG_DIR / "p3_xw.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out


# =====================================================
# 2. 스타일
# =====================================================

STYLES = getSampleStyleSheet()

S_HEADER = ParagraphStyle(
    "Header", parent=STYLES["Title"], fontName="MalgunBd",
    fontSize=14, alignment=0, spaceAfter=4, leading=18,
)
S_NOTICE = ParagraphStyle(
    "Notice", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=9, leading=12, alignment=0, textColor=HexColor("#222"),
    borderColor=HexColor("#888"), borderWidth=0.5, borderPadding=6,
    spaceAfter=8, backColor=HexColor("#f8f8f8"),
)
S_PROB_TITLE = ParagraphStyle(
    "ProbTitle", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=12.5, spaceBefore=4, spaceAfter=6, leading=16,
)
S_PROB_BODY = ParagraphStyle(
    "ProbBody", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=11, leading=15, spaceAfter=4,
)
S_TOC = ParagraphStyle(
    "TOC", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=11, leading=18, leftIndent=12, spaceAfter=2,
)
S_TOC_TITLE = ParagraphStyle(
    "TOCTitle", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=12, spaceBefore=8, spaceAfter=4, leading=16,
)
S_BLANK_HEADER = ParagraphStyle(
    "BlankHeader", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=12, alignment=1, spaceAfter=6, textColor=HexColor("#1F3A93"),
)
S_PROGRESS = ParagraphStyle(
    "Progress", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=11, alignment=2, textColor=HexColor("#1F3A93"), leading=15,
)
S_SUB_LARGE = ParagraphStyle(
    "SubLarge", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=12, leading=17, leftIndent=12, spaceAfter=4,
)
S_SCORE = ParagraphStyle(
    "Score", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=10, alignment=2, textColor=HexColor("#1F3A93"),
)


# =====================================================
# 3. 문항 데이터 (진도고사5)
#   problem dict: {num, time, total, title, intro, image, image_w_cm, image_h_cm,
#                  subs:[(label, score, text_html)]}
# =====================================================

def problems_5():
    sys1 = ("d<sup>2</sup>y(t)/dt<sup>2</sup> + 3 dy(t)/dt + 2y(t) "
            "= 2 dx(t)/dt + 6x(t)")
    sys2 = ("d<sup>4</sup>y(t)/dt<sup>4</sup> + 8 d<sup>2</sup>y(t)/dt<sup>2</sup> "
            "+ 16y(t) = d<sup>3</sup>x(t)/dt<sup>3</sup> + d<sup>2</sup>x(t)/dt<sup>2</sup> "
            "- 4 dx(t)/dt - 4x(t)")
    return [
        {
            "num": 1, "time": "24분", "total": 72,
            "title": "Laplace 시스템 응답 · 영입력/영상태 · 과도/정상상태 · 안정성",
            "intro": ("Answer the following questions. 두 LTI 시스템을 다룬다.<br/>"
                      f"&nbsp;&nbsp;<b>System ①</b> (문항 a~e): {sys1}<br/>"
                      f"&nbsp;&nbsp;<b>System ②</b> (문항 f~h): {sys2}"),
            "image": None,
            "subs": [
                ("(a)", 20,
                 "Consider <b>System ①</b> with the initial conditions "
                 "y'(0) = -2, y(0) = 1. Find the output y(t) to the input "
                 "x(t) = -u(t).<br/>"
                 "&nbsp;&nbsp;(i) (12점) Laplace transform Y(s) of y(t).<br/>"
                 "&nbsp;&nbsp;(ii) (8점) Inverse Laplace transform y(t) of Y(s) "
                 "<b>(in the most compact form!!!)</b>"),
                ("(b)", 6,
                 "Obtain the zero-input response and zero-state response "
                 "from the result of (a)."),
                ("(c)", 4,
                 "Decompose the zero-state response in (b) into the transient "
                 "response and steady-state response."),
                ("(d)", 8,
                 "Using <b>System ①</b> given in (a), obtain the zero-state response "
                 "to the input x(t) = ½ e<sup>-3t</sup> u(t)."),
                ("(e)", 4,
                 "Decompose the zero-state response in (d) into the transient "
                 "response and steady-state response."),
                ("(f)", 18,
                 "Consider <b>System ②</b> with the initial conditions "
                 "y'''(0) = 12, y''(0) = 0, y'(0) = -1, y(0) = 0. Find the output "
                 "y(t) to the input x(t) = e<sup>-t</sup> u(t).<br/>"
                 "&nbsp;&nbsp;(i) (15점) Laplace transform Y(s) of y(t). "
                 "<b>(유도과정 필수, 과정 없으면 불인정)</b> "
                 "(힌트: 인수분해 하면, 수식이 간략화 될 수 있음.)<br/>"
                 "&nbsp;&nbsp;(ii) (3점) Inverse Laplace transform y(t) of Y(s)."),
                ("(g)", 8,
                 "Obtain the zero-input response and zero-state response "
                 "from the result of (f)."),
                ("(h)", 4,
                 "Determine whether <b>System ②</b> given in (f) is stable, unstable, "
                 "or marginally stable. Give a supporting evidence. <b>(근거제시)</b>"),
            ],
        },
        {
            "num": 2, "time": "31분", "total": 94,
            "title": "샘플링 · DTFT · DT-LTI 출력 · DFT / IDFT",
            "intro": ("Consider a CT signal "
                      "x(t) = 4 cos(4πt - π/4) + 2 cos(8πt + π/4) "
                      "and a DT-LTI system defined as "
                      "y[n] - y[n-2] = √2 x[n-1]. Answer the following questions."),
            "image": None,
            "subs": [
                ("(a)", 6,
                 "Find the DT signal x[n] obtained by sampling at sampling rate "
                 "f<sub>s</sub> = 16 Hz."),
                ("(b)", 6,
                 "Find the DT-frequency response H(Ω) of the given DT-LTI system."),
                ("(c)", 8,
                 "Find the DTFT X(Ω) of x[n] obtained in (a)."),
                ("(d)", 20,
                 "Find the DTFT Y(Ω) of the DT-LTI system output signal y[n] "
                 "to the input signal x[n] obtained in (a)."),
                ("(e)", 32,
                 "Given a truncated DT-signal z<sub>16</sub>[n] = "
                 "[z[0], z[1], ..., z[15]] = "
                 "[4 cos((π/4)n - π/4) + 2 cos((π/2)n + π/4)]<sub>n=0,1,...,15</sub>, "
                 "find the DFT (discrete Fourier transform) values "
                 "Z<sub>16</sub>[k], k = 0, 1, ..., 15 of z<sub>16</sub>[n]."),
                ("(f)", 22,
                 "Find the IDFT (inverse DFT) sequences y<sub>16</sub>[n], "
                 "n = 0, 1, ..., 15 of DFT values Y<sub>16</sub>[k], "
                 "k = 0, 1, ..., 15 given by "
                 "Y<sub>16</sub>[3] = 8 e<sup>-jπ/4</sup> = Y<sub>16</sub><sup>*</sup>[13], "
                 "Y<sub>16</sub>[5] = 16 = Y<sub>16</sub><sup>*</sup>[11], "
                 "Y<sub>16</sub>[k] = 0 (k ≠ 3, 5, 11, 13)."),
            ],
        },
        {
            "num": 3, "time": "10분", "total": 30,
            "title": "샘플링 DTFT · cosine 변조 · 제곱연산 Anti-aliasing",
            "intro": ("Consider a CT signal x(t) with the spectrum X(ω) shown above "
                      "(rect, |ω| ≤ 20π 진폭 1). Answer the following questions. "
                      "<b>[주요 지점 수치 미기재 불인정]</b>"),
            "image": "p3_xw.png", "image_w_cm": 13, "image_h_cm": 4,
            "subs": [
                ("(a)", 8,
                 "Plot the DTFT X(Ω) of x[n], obtained by sampling the CT signal "
                 "x(t) at the sampling rate of f<sub>s</sub> = 40 Hz."),
                ("(b)", 10,
                 "Plot the DTFT Y(Ω) of y[n] = x[n] cos((π/4)n)."),
                ("(c)", 12,
                 "Find the condition required for computing correctly the DTFT Y(Ω) "
                 "of y[n] = {x[n]}<sup>2</sup> with no aliasing. Explain the reason "
                 "why the condition should be required.<br/>"
                 "(Hint: Find the maximum DT frequency expression for "
                 "y[n] = {x[n]}<sup>2</sup>, according to the sampling frequency, "
                 "and then determine the condition to avoid aliasing.)"),
            ],
        },
    ]


# =====================================================
# 4-A. 연습 PDF 빌드 (가로 A4, V2)
# =====================================================

def _build_cover_page(problems, header_label, notice_text):
    items = []
    n_pages = 1 + sum(len(p["subs"]) for p in problems) + 2
    n_sheets = math.ceil(n_pages / 2)

    header_tbl = Table(
        [[_P("Signals & Systems", S_HEADER),
          _P(f"{header_label} (과거 기출 — <font color='#c0392b'><b>연습</b></font>)", S_HEADER),
          _P("2026", S_HEADER)]],
        colWidths=[9*cm, 9*cm, 7*cm],
    )
    header_tbl.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("ALIGN", (0,0), (0,0), "LEFT"),
        ("ALIGN", (1,0), (1,0), "CENTER"),
        ("ALIGN", (2,0), (2,0), "RIGHT"),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ]))
    items.append(header_tbl)
    items.append(Spacer(1, 0.3*cm))
    items.append(_P(notice_text, S_NOTICE))
    items.append(_P(
        "<b>공통 채점 지시.</b> "
        "(1) 최소한의 풀이과정이 기재되지 않으면 정답으로 인정하지 아니함. "
        "(2) Laplace 역변환은 가장 간략한 형태(in the most compact form)로 표기. "
        "(3) DTFT/DFT 스펙트럼 plot은 주요 지점의 크기·주파수 수치 및 2π-주기성을 반드시 기재. "
        "(4) 안정성 판정은 근거(극점 위치 등)를 제시.",
        S_NOTICE,
    ))
    items.append(Spacer(1, 0.5*cm))
    items.append(_P("【문항 목차】", S_TOC_TITLE))
    total_score = 0
    total_time = 0
    for prob in problems:
        items.append(_P(
            f"<b>[{prob['num']}]</b> ({prob['time']}, {prob['total']}점) {prob['title']}",
            S_TOC,
        ))
        total_score += prob["total"]
        total_time += int(prob["time"].replace("분", ""))
    items.append(Spacer(1, 0.3*cm))
    items.append(_P(
        f"<b>총점</b> {total_score}점,  <b>권장 시간</b> {total_time}분",
        S_TOC_TITLE,
    ))
    items.append(Spacer(1, 0.4*cm))
    items.append(_P(
        "<b>인쇄 안내.</b> 문제지는 하위문항(a)/(b)/(c)... 별로 페이지가 분리되어 있으며, "
        "공통 부분(제목·intro·그림)은 모든 하위문항 페이지에 반복 표시됩니다. "
        f"<b>총 {n_pages}페이지 (양면 인쇄 권장: {n_sheets}장, "
        "마지막 면은 「추가 풀이 공간」 2장).</b> "
        "풀이 공간 부족 시 마지막 「추가 풀이 공간」 페이지를 활용하세요.",
        S_NOTICE,
    ))
    return items


def _build_subquestion_page(prob, sub, total_subs):
    items = []
    label, score, text = sub
    progress = f"<b>[{prob['num']}]</b> {label} / 총 {total_subs}문항"
    title_row = Table(
        [[_P(f"[{prob['num']}] ({prob['time']}, {prob['total']}점) {prob['title']}",
             S_PROB_TITLE),
          _P(progress, S_PROGRESS)]],
        colWidths=[19*cm, 6*cm],
    )
    title_row.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
    items.append(title_row)
    items.append(_P(prob["intro"], S_PROB_BODY))
    if prob.get("image"):
        img_path = FIG_DIR / prob["image"]
        if img_path.exists():
            items.append(Spacer(1, 0.15*cm))
            items.append(Image(str(img_path),
                               width=prob.get("image_w_cm", 12)*cm,
                               height=prob.get("image_h_cm", 3.6)*cm,
                               kind="proportional"))
            items.append(Spacer(1, 0.15*cm))
    items.append(Spacer(1, 0.2*cm))
    items.append(HRFlowable(width="100%", thickness=0.5,
                            color=HexColor("#999"),
                            spaceBefore=0, spaceAfter=0))
    items.append(Spacer(1, 0.3*cm))
    sub_row = Table(
        [[_P(f"<b>{label}</b> ({score}점) {text}", S_SUB_LARGE),
          _P(f"+{score}", S_SCORE)]],
        colWidths=[22*cm, 3*cm],
    )
    sub_row.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
    items.append(sub_row)
    return items


def _build_blank_practice_page(n):
    return [Spacer(1, 0.5*cm), _P(f"【추가 풀이 공간 — {n}】", S_BLANK_HEADER)]


def build_practice_pdf(problems, out_pdf, header_label, notice_text):
    doc = SimpleDocTemplate(
        str(out_pdf), pagesize=landscape(A4),
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=1.5*cm, bottomMargin=1.5*cm,
        title=f"{header_label} 과거 기출 연습",
        author="신호및시스템",
    )
    story = []
    story.extend(_build_cover_page(problems, header_label, notice_text))
    story.append(PageBreak())
    n_problems = len(problems)
    for p_idx, prob in enumerate(problems):
        n_subs = len(prob["subs"])
        for s_idx, sub in enumerate(prob["subs"]):
            story.extend(_build_subquestion_page(prob, sub, n_subs))
            is_last = (p_idx == n_problems - 1 and s_idx == n_subs - 1)
            if not is_last:
                story.append(PageBreak())
    for n in (1, 2):
        story.append(PageBreak())
        story.extend(_build_blank_practice_page(n))
    doc.build(story)
    return out_pdf


# =====================================================
# 4-B. 해설 PDF 빌드 (세로 A4 표지 + 소스 풀이 병합)
# =====================================================

S_SHEADER = ParagraphStyle("SHeader", parent=STYLES["Title"], fontName="MalgunBd",
                           fontSize=13, alignment=0, spaceAfter=4, leading=17)
S_SNOTICE = ParagraphStyle("SNotice", parent=STYLES["Normal"], fontName="Malgun",
                           fontSize=9.5, leading=13, alignment=0, textColor=HexColor("#222"),
                           borderColor=HexColor("#888"), borderWidth=0.5, borderPadding=6,
                           spaceAfter=8, backColor=HexColor("#f8f8f8"))


def _build_solution_cover_bytes(header_label, notice_text, toc, n_sol, out_name):
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm, topMargin=1.8*cm, bottomMargin=1.8*cm,
        title=f"{header_label} 과거 기출 해설", author="신호및시스템",
    )
    story = []
    header_tbl = Table(
        [[_P("Signals & Systems", S_SHEADER),
          _P(f"{header_label} (과거 기출 — <font color='#c0392b'><b>해설</b></font>)", S_SHEADER),
          _P("2026", S_SHEADER)]],
        colWidths=[5.5*cm, 9.0*cm, 2.5*cm],
    )
    header_tbl.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("ALIGN", (0,0), (0,0), "LEFT"),
        ("ALIGN", (1,0), (1,0), "CENTER"),
        ("ALIGN", (2,0), (2,0), "RIGHT"),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ]))
    story.append(header_tbl)
    story.append(Spacer(1, 0.3*cm))
    story.append(_P(notice_text, S_SNOTICE))
    story.append(_P(
        "<b>표기 안내.</b> 각 문항은 [문제 재서술 → 단계별 풀이 → 최종 답] 순으로 전개됩니다. "
        "<font color='#c0392b'><b>빨간 +N</b></font>은 배점(부분점수), "
        "<font color='#2e7d32'><b>녹색 주석</b></font>은 채점 기준(채점자용)입니다.",
        S_SNOTICE,
    ))
    story.append(Spacer(1, 0.5*cm))
    story.append(_P("【문항 목차】", S_TOC_TITLE))
    total_score = 0
    total_time = 0
    for num, time, total, title in toc:
        story.append(_P(f"<b>[{num}]</b> ({time}, {total}점) {title}", S_TOC))
        total_score += total
        total_time += int(time.replace("분", ""))
    story.append(Spacer(1, 0.3*cm))
    story.append(_P(f"<b>총점</b> {total_score}점,  <b>권장 시간</b> {total_time}분", S_TOC_TITLE))
    story.append(Spacer(1, 0.4*cm))
    story.append(_P(
        f"<b>구성.</b> 표지 1면 + 원본 풀이 {n_sol}면 (대응 시험지: "
        f"{out_name.replace('_해설', '_연습')}).",
        S_SNOTICE,
    ))
    doc.build(story)
    buf.seek(0)
    return buf


def build_solution_pdf(out_pdf, header_label, notice_text, toc):
    start, end = SOL_SLICE
    src_reader = PdfReader(str(SRC_PDF))
    n_total = len(src_reader.pages)
    if end > n_total:
        raise ValueError(f"풀이 범위 {SOL_SLICE} > 총 {n_total}p")
    n_sol = end - start

    cover_reader = PdfReader(
        _build_solution_cover_bytes(header_label, notice_text, toc, n_sol, out_pdf.name)
    )
    writer = PdfWriter()
    for p in cover_reader.pages:
        writer.add_page(p)
    for i in range(start, end):
        writer.add_page(src_reader.pages[i])
    with open(out_pdf, "wb") as f:
        writer.write(f)
    return out_pdf, len(writer.pages), n_sol


# =====================================================
# 5. main
# =====================================================

HEADER = "진도고사 5"
TOC = [
    (1, "24분", 72, "Laplace 시스템 응답 · 영입력/영상태 · 과도/정상상태 · 안정성"),
    (2, "31분", 94, "샘플링 · DTFT · DT-LTI 출력 · DFT / IDFT"),
    (3, "10분", 30, "샘플링 DTFT · cosine 변조 · 제곱연산 Anti-aliasing"),
]
NOTICE_PRACTICE = ("본 문제는 진도고사5 <b>과거 기출</b>을 V2 형식으로 재편한 "
                   "<b>연습용 자료</b>입니다. 원본 출제 문항을 그대로 옮겼습니다.")
NOTICE_SOLUTION = ("본 해설지는 진도고사5 <b>과거 기출</b>의 <b>모범답안</b>입니다. "
                   "원본 풀이를 그대로 수록했습니다.")


def main():
    make_fig_p3_xw()

    problems = problems_5()
    out_practice = OUT_DIR / "진도고사5_연습.pdf"
    build_practice_pdf(problems, out_practice, HEADER, NOTICE_PRACTICE)
    n_pp = 1 + sum(len(p["subs"]) for p in problems) + 2
    total = sum(p["total"] for p in problems)
    print(f"Generated: {out_practice}  ({n_pp}p, {total}점)")

    out_sol = OUT_DIR / "진도고사5_해설.pdf"
    _, n_sp, n_sol = build_solution_pdf(out_sol, HEADER, NOTICE_SOLUTION, TOC)
    print(f"Generated: {out_sol}  ({n_sp}p = 표지1 + 풀이{n_sol})")


if __name__ == "__main__":
    main()
