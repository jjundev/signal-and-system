# -*- coding: utf-8 -*-
"""
진도고사3·4 과거 기출 → V2 형식 연습용 PDF 생성.

산출물:
  - 진도고사/진도고사3_4_연습.pdf  (총 31p)

의존성: reportlab, matplotlib
"""
import unicodedata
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


# ---------- 경로 ----------
ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
FIG_DIR = ROOT / "temp" / "figs_3_4_연습"
FIG_DIR.mkdir(parents=True, exist_ok=True)
OUT_PDF = ROOT / "진도고사" / "진도고사3_4_연습.pdf"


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
    for k, v in [("−", "-"), ("∗", "*")]:
        out = out.replace(k, v)
    return out


# =====================================================
# 1. 그래프 (matplotlib → PNG)
# =====================================================

def _spine_off(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def make_fig_past3_p1_xt():
    """과거3 [1] x(t): T=8, 펄스 [-9,-7]∪[-1,1]∪[7,9] 진폭 3, 그 외 -1."""
    import numpy as np
    fig, ax = plt.subplots(figsize=(8.5, 2.5))
    # 베이스라인 -1, 펄스 진폭 3
    segs = [
        (-12, -9, -1), (-9, -7, 3), (-7, -1, -1),
        (-1, 1, 3), (1, 7, -1), (7, 9, 3), (9, 12, -1),
    ]
    for x0, x1, y in segs:
        ax.plot([x0, x1], [y, y], "k-", lw=1.5)
    # 수직 점프 선 (실선)
    jumps = [-9, -7, -1, 1, 7, 9]
    for x in jumps:
        ax.plot([x, x], [-1, 3], "k-", lw=1.5)
    # 점선 가이드 +3, -1
    ax.axhline(3, color="r", lw=0.6, ls="--", alpha=0.7)
    ax.axhline(-1, color="r", lw=0.6, ls="--", alpha=0.7)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    ax.text(-13, 0.2, "...", fontsize=14)
    ax.text(12.3, 0.2, "...", fontsize=14)
    ax.set_xlim(-13.5, 13.5)
    ax.set_ylim(-2, 4)
    ax.set_xticks([-9, -8, -7, -4, -1, 0, 1, 4, 7, 8, 9])
    ax.set_yticks([-1, 3])
    ax.set_yticklabels(["-1", "3"])
    ax.text(0.5, 3.6, "x(t)", fontsize=11, ha="center")
    ax.text(13.0, -0.6, "t", fontsize=11, style="italic")
    _spine_off(ax)
    fig.tight_layout()
    out = FIG_DIR / "past3_p1_xt.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out


def make_fig_past3_p3_xy():
    """과거3 [3] X(f): rect |f|≤10 진폭 2 / Y(f): ±20에 rect 폭 20 진폭 1."""
    fig, axes = plt.subplots(1, 2, figsize=(8.5, 2.5))
    # X(f)
    ax = axes[0]
    ax.plot([-20, -10, -10, 10, 10, 20], [0, 0, 2, 2, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-22, 22); ax.set_ylim(-0.3, 2.6)
    ax.set_xticks([-10, 0, 10]); ax.set_yticks([2])
    ax.text(0.05, 0.92, "X(f)", transform=ax.transAxes, fontsize=11)
    ax.text(0.95, 0.05, "f", transform=ax.transAxes, ha="right",
            fontsize=10, style="italic")
    _spine_off(ax)
    # Y(f)
    ax = axes[1]
    ax.plot([-40, -30, -30, -10, -10, 10, 10, 30, 30, 40],
            [0, 0, 1, 1, 0, 0, 1, 1, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-40, 40); ax.set_ylim(-0.15, 1.4)
    ax.set_xticks([-30, -10, 0, 10, 30]); ax.set_yticks([1])
    ax.text(0.05, 0.92, "Y(f)", transform=ax.transAxes, fontsize=11)
    ax.text(0.95, 0.05, "f", transform=ax.transAxes, ha="right",
            fontsize=10, style="italic")
    _spine_off(ax)
    fig.tight_layout()
    out = FIG_DIR / "past3_p3_xy.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out


def make_fig_past4_p2_xf():
    """과거4 [2] X(f): 단조 선형. (0,15) → (±15,0) → (±30,-15)."""
    fig, ax = plt.subplots(figsize=(7.5, 2.7))
    ax.plot([-30, 0, 30], [-15, 15, -15], "k-", lw=1.6)
    # 폐곡 (베이스라인 0까지 연장 없음 — 단순 선형)
    ax.axhline(15, color="r", lw=0.5, ls="--", alpha=0.6)
    ax.axhline(-15, color="r", lw=0.5, ls="--", alpha=0.6)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    # 영점 마커
    ax.plot([-15, 15], [0, 0], "ro", markersize=4)
    ax.set_xlim(-35, 35)
    ax.set_ylim(-20, 20)
    ax.set_xticks([-30, -15, 0, 15, 30])
    ax.set_yticks([-15, 15])
    ax.text(0.5, 16, "X(f)", fontsize=11, ha="center")
    ax.text(33, -1.5, "f", fontsize=11, style="italic")
    _spine_off(ax)
    fig.tight_layout()
    out = FIG_DIR / "past4_p2_xf.png"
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
    fontSize=13, spaceBefore=4, spaceAfter=6, leading=17,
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
# 3. 문항 데이터
# =====================================================

# 각 problem dict: {tag, num, time, total, title, intro_html, image, subs:[(label, score, text_html)], extras_html(optional, e.g. (e) 의 i/ii/iii)}

def _make_problems():
    P = []

    # ============== 과거3 [1] ==============
    P.append({
        "tag": "과거 3-1",
        "num": 1,
        "time": "20분",
        "total": 60,
        "title": "주기신호 Fourier Series 표현 · 평균전력",
        "intro": "Answer the following questions.",
        "image": "past3_p1_xt.png",  # x(t) 그래프
        "image_w_cm": 14,
        "image_h_cm": 4,
        "subs": [
            ("(a)", 33,
             "Show that a periodic signal x(t) shown above can be represented by "
             "x(t) = Σ<sub>k=-∞</sub><sup>∞</sup> c<sub>k</sub><sup>x</sup> e<sup>j(πk/4)t</sup>, "
             "with c<sub>k</sub><sup>x</sup> = { 0, k=0 ; sinc(k/4), k≠0 }, "
             "where sinc(x) = sin(πx)/(πx). "
             "<b>[정적분 정의 및 풀이 과정 필수]</b>"),
            ("(b)", 5,
             "Evaluate the average power of x(t) in (a). <b>[소수점 2자리]</b>"),
            ("(c)", 7,
             "Evaluate the average power of dc to 4<sup>th</sup>-harmonic terms "
             "(dc부터 4차 고조파까지) of x(t) in (a). <b>[소수점 2자리]</b>"),
            ("(d)", 15,
             "Given the period of 0.25 seconds and the complex Fourier coefficients as "
             "c<sub>0</sub>=4, c<sub>1</sub>=c<sub>-1</sub><sup>*</sup>=0.5 e<sup>-jπ/4</sup>, "
             "c<sub>3</sub>=c<sub>-3</sub><sup>*</sup>=2 e<sup>-jπ/2</sup>, "
             "c<sub>8</sub>=c<sub>-8</sub><sup>*</sup>=4 e<sup>j3π/4</sup>; "
             "otherwise: c<sub>k</sub>=0 (k≠±1, ±3, ±8), "
             "find the trigonometric form (in a sum of cosines with their amplitudes and phases)."),
        ],
    })

    # ============== 과거3 [2] ==============
    P.append({
        "tag": "과거 3-2",
        "num": 2,
        "time": "20분",
        "total": 60,
        "title": "LTI 주파수응답 · 정현입력 · 에너지 밀도 스펙트럼",
        "intro": ("Given the LTI system as <b>d<sup>2</sup>y(t)/dt<sup>2</sup> "
                  "+ 4 dy(t)/dt + 3 y(t) = dx(t)/dt + 2 x(t)</b>, "
                  "answer the following questions."),
            "image": None,
        "subs": [
            ("(a)", 4, "Find the frequency response H(ω) ≡ Y(ω)/X(ω) of the LTI system."),
            ("(b)", 8, "Find the magnitude response and phase response of the LTI system."),
            ("(c)", 12,
             "Find the LTI system's output signal y(t) with respect to "
             "x(t) = 2 e<sup>-2t</sup> u(t). <b>(과정 제시!!!)</b>"),
            ("(d)", 21,
             "Find the LTI system's output signal y(t) (in a cosine with amplitude and phase) "
             "with respect to x(t) = 2 sin(t). <b>(과정 제시!!!)</b>"),
            ("(e)", 15,
             "Given a spectrum Z(ω) = 2/(2+jω), answer the following questions as:<br/>"
             "&nbsp;&nbsp;[i] (3점) Find an expression of the energy density spectrum.<br/>"
             "&nbsp;&nbsp;[ii] (3점) Find a peak value of the energy density spectrum.<br/>"
             "&nbsp;&nbsp;[iii] (9점) Find the effective bandwidth (in Hz) of the signal "
             "z(t) = F<sup>-1</sup>{Z(ω)}, when energy density spectrum values less than "
             "0.1 X (the peak value in (b)) can be negligible."),
        ],
    })

    # ============== 과거3 [3] ==============
    P.append({
        "tag": "과거 3-3",
        "num": 3,
        "time": "22분",
        "total": 67,
        "title": "스펙트럼 변조 · 시간이동 · 합성",
        "intro": ("Consider two signals X(f) = F{x(t)} and Y(f) = F{y(t)} shown above, "
                  "answer the following questions."),
        "image": "past3_p3_xy.png",
        "image_w_cm": 14,
        "image_h_cm": 3.6,
        "subs": [
            ("(a)", 10,
             "Find the spectrum of the signal x<sub>s</sub>(t) = x(t) cos(20πt) "
             "and express it <b>mathematically</b>."),
            ("(b)", 10,
             "Find the spectrum of the signal y<sub>s</sub>(t) = y(t - 1/20) "
             "and express it <b>mathematically</b>."),
            ("(c)", 14,
             "Using x<sub>s</sub>(t) and y<sub>s</sub>(t) in (a) and (b), find the spectrum "
             "of the signal z(t) = x<sub>s</sub>(t) - y<sub>s</sub>(t) "
             "and express it <b>mathematically</b>."),
            ("(d)", 33,
             "Find the magnitude spectrum and phase spectrum of the signal "
             "z(t) = x<sub>s</sub>(t) - y<sub>s</sub>(t) in (c), and express it <b>mathematically</b>. "
             "<b>[All phase values in the phase spectrum should be within the range [-π, π].]</b>"),
        ],
    })

    # ============== 과거4 [1] ==============
    P.append({
        "tag": "과거 4-1",
        "num": 1,
        "time": "18분",
        "total": 54,
        "title": "LTI ODE 시스템 출력 (cos 입력 + 지수 입력)",
        "intro": ("Consider an LTI system defined as <b>d<sup>2</sup>y(t)/dt<sup>2</sup> "
                  "+ 4 dy(t)/dt + 8 y(t) = dx(t)/dt + x(t)</b> and two signals as "
                  "x<sub>1</sub>(t) = 80 + 2000 cos(400t + π/4), and "
                  "x<sub>2</sub>(t) = e<sup>-t</sup> u(t). "
                  "<b>[All phase values in the phase spectrum and response should be "
                  "within the range, ∠H(ω) ∈ [-π, π).]</b>"),
        "image": None,
        "subs": [
            ("(a)", 6, "Find the frequency response H(ω) of the LTI system."),
            ("(b)", 24,
             "Find the output spectrum Y<sub>1</sub>(ω) of the LTI system to the input signal "
             "x<sub>1</sub>(t). <b>[단계별 점수 부여]</b> "
             "<b>[덧셈 연산에서 값들의 크기가 100배 이상 차이가 나는 경우에는 무시하세요.]</b>"),
            ("(c)", 6,
             "Using the result obtained in (b), find the output signal y<sub>1</sub>(t) "
             "of the LTI system to the input signal x<sub>1</sub>(t)."),
            ("(d)", 10,
             "Find the output spectrum Y<sub>2</sub>(ω) of the LTI system to an input signal "
             "x<sub>2</sub>(t)."),
            ("(e)", 8,
             "Using the result obtained in (d), find the output signal y<sub>2</sub>(t) "
             "of the LTI system to the input signal x<sub>2</sub>(t)."),
        ],
    })

    # ============== 과거4 [2] ==============
    P.append({
        "tag": "과거 4-2",
        "num": 2,
        "time": "16분",
        "total": 48,
        "title": "Impulse 샘플링 · 복원 · Anti-aliasing",
        "intro": ("Consider a CT signal x(t) with its spectrum X(f) shown above. "
                  "Answer the following questions. "
                  "<b>(For reconstruction filtering, use a lowpass filter (LPF) with "
                  "H<sub>R</sub>(f) = {1, |f|≤f<sub>s</sub>/2 ; 0, otherwise}. "
                  "For anti-aliasing filtering prior to sampling, use an LPF with "
                  "H<sub>A</sub>(f) = {1, |f|≤f<sub>s</sub>/2 ; 0, otherwise}.)</b> "
                  "(f<sub>s</sub> stands for the sampling frequency.)"),
        "image": "past4_p2_xf.png",
        "image_w_cm": 12,
        "image_h_cm": 4,
        "subs": [
            ("(a)", 10,
             "Given the sampling frequency f<sub>s</sub> = 60 Hz, plot the impulse-sampled "
             "signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f). "
             "<b>(Without anti-aliasing filtering)</b> <b>[크기, 주파수 미기재 불인정]</b>"),
            ("(b)", 10,
             "Given the sampling frequency f<sub>s</sub> = 40 Hz, plot X̃(f) and X̂(f). "
             "<b>(Without anti-aliasing filtering)</b> <b>[크기, 주파수 미기재 불인정]</b>"),
            ("(c)", 10,
             "Given the sampling frequency f<sub>s</sub> = 40 Hz, plot X̃(f) and X̂(f). "
             "<b>(With anti-aliasing filtering prior to sampling)</b> "
             "<b>[크기, 주파수 미기재 불인정]</b>"),
            ("(d)", 8,
             "Given the sampling frequency f<sub>s</sub> = 30 Hz, plot X̃(f) and X̂(f). "
             "<b>(Without anti-aliasing filtering)</b> <b>[크기, 주파수 미기재 불인정]</b>"),
            ("(e)", 10,
             "Given the sampling frequency f<sub>s</sub> = 30 Hz, plot X̃(f) and X̂(f). "
             "<b>(With anti-aliasing filtering prior to sampling)</b> "
             "<b>[크기, 주파수 미기재 불인정]</b>"),
        ],
    })

    # ============== 과거4 [3] ==============
    P.append({
        "tag": "과거 4-3",
        "num": 3,
        "time": "28분",
        "total": 84,
        "title": "Laplace 변환 종합 (시간이동 · 미분 · 합성)",
        "intro": "Answer the following questions.",
        "image": None,
        "subs": [
            ("(a)", 12,
             "Find the Laplace transform X(s) of "
             "x(t) = √2 e<sup>-2t</sup> cos(2t - π/4) u(t) <b>[과정 1단계 이상 제시]</b> "
             "and its Region of Convergence (ROC)."),
            ("(b)", 27,
             "Given ℒ{y(t)} = Y(s) = (s+4)/(s<sup>2</sup>+4s+8), Re[s] > -2, "
             "answer the following questions: <b>[과정 제시]</b><br/>"
             "&nbsp;&nbsp;(i) (9점) Y<sub>1</sub>(s) = ℒ{y(2t)}<br/>"
             "&nbsp;&nbsp;(ii) (6점) Y<sub>2</sub>(s) = ℒ{y(2t - 4)}<br/>"
             "&nbsp;&nbsp;(iii) (12점) Y<sub>3</sub>(s) = ℒ{t · y(2t)}"),
            ("(c)", 12,
             "Find the inverse Laplace transform of "
             "(s+8)/(s<sup>2</sup>+8s+32) · e<sup>-πs/8</sup>. <b>[과정 제시]</b>"),
            ("(d)", 18,
             "Given ℒ{z(t)} = Z(s) = (1/(s+1)) e<sup>-πs</sup>, find the Laplace transform "
             "of 2 z(t) cos(t). <b>[과정 제시]</b>"),
            ("(e)", 15,
             "Find the inverse Laplace transform w(t) of "
             "W(s) = (2s+4)/(s<sup>2</sup>+2s+2) - (s-1)/(s<sup>2</sup>+1). "
             "<b>[과정 제시]</b> <b>[In a sum of "
             "K<sub>1</sub> e<sup>-α₁t</sup> cos(β₁ t + θ₁) u(t) + "
             "K<sub>2</sub> e<sup>-α₂t</sup> cos(β₂ t + θ₂) u(t) terms]</b>"),
        ],
    })

    return P


# =====================================================
# 4. PDF 빌드
# =====================================================

def _build_cover_page(problems):
    items = []
    # 헤더
    header_tbl = Table(
        [[Paragraph("Signals & Systems", S_HEADER),
          Paragraph("진도고사 3·4 (과거 기출 — <font color='#c0392b'><b>연습</b></font>)", S_HEADER),
          Paragraph("Jun. 2026", S_HEADER)]],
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
    # 안내
    items.append(Paragraph(
        "본 문제는 진도고사3·진도고사4 <b>과거 기출</b>을 V2 형식으로 재편한 "
        "<b>연습용 자료</b>입니다. 원본 출제 문항을 그대로 옮겼습니다.",
        S_NOTICE,
    ))
    # 공통 채점 지시
    items.append(Paragraph(
        "<b>공통 채점 지시.</b> "
        "(1) 최소한의 풀이과정이 기재되지 않으면 정답으로 인정하지 아니함. "
        "(2) 모든 phase 값은 -π ≤ θ &lt; π 또는 -π ≤ θ ≤ π 범위로 표기. "
        "(3) 증명 문항은 단계별 유도 없이는 부분점수 인정 불가. "
        "(4) 수치 답은 과정과 함께, 식 답은 변환 단계 명시.",
        S_NOTICE,
    ))
    items.append(Spacer(1, 0.5*cm))
    # 문항 목차
    items.append(Paragraph("【문항 목차】", S_TOC_TITLE))
    total_score = 0
    total_time = 0
    for prob in problems:
        items.append(Paragraph(
            f"<b>[{prob['tag']}]</b> ({prob['time']}, {prob['total']}점) {prob['title']}",
            S_TOC,
        ))
        total_score += prob["total"]
        total_time += int(prob["time"].replace("분", ""))
    items.append(Spacer(1, 0.3*cm))
    items.append(Paragraph(
        f"<b>총점</b> {total_score}점,  <b>권장 시간</b> {total_time}분",
        S_TOC_TITLE,
    ))
    items.append(Spacer(1, 0.4*cm))
    items.append(Paragraph(
        "<b>인쇄 안내.</b> 문제지는 하위문항(a)/(b)/(c)... 별로 페이지가 분리되어 있으며, "
        "공통 부분(제목·intro·그림)은 모든 하위문항 페이지에 반복 표시됩니다. "
        "<b>총 31페이지 (양면 인쇄 권장: 16장, 마지막 면은 「추가 풀이 공간」 2장).</b> "
        "풀이 공간 부족 시 마지막 「추가 풀이 공간」 페이지를 활용하세요.",
        S_NOTICE,
    ))
    return items


def _build_subquestion_page(prob, sub, sub_idx, total_subs):
    items = []
    label, score, text = sub
    # 헤더 (좌: 문항 제목 / 우: 진행 표시)
    progress = f"<font color='#1F3A93'>[{prob['tag']}]</font> <b>{label}</b> / 총 {total_subs}문항"
    title_row = Table(
        [[Paragraph(f"[{prob['num']}] ({prob['time']}, {prob['total']}점) {prob['title']}",
                    S_PROB_TITLE),
          Paragraph(progress, S_PROGRESS)]],
        colWidths=[19*cm, 6*cm],
    )
    title_row.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
    items.append(title_row)
    # 공통 intro
    items.append(Paragraph(prob["intro"], S_PROB_BODY))
    # 공통 그림 (모든 sub-page에 반복)
    if prob.get("image"):
        img_path = FIG_DIR / prob["image"]
        if img_path.exists():
            items.append(Spacer(1, 0.15*cm))
            items.append(Image(str(img_path),
                               width=prob.get("image_w_cm", 12)*cm,
                               height=prob.get("image_h_cm", 3.6)*cm,
                               kind="proportional"))
            items.append(Spacer(1, 0.15*cm))
    # 구분선
    items.append(Spacer(1, 0.2*cm))
    items.append(HRFlowable(width="100%", thickness=0.5,
                            color=HexColor("#999"),
                            spaceBefore=0, spaceAfter=0))
    items.append(Spacer(1, 0.3*cm))
    # 현재 하위문항 + 점수 마커
    sub_row = Table(
        [[Paragraph(f"<b>{label}</b> ({score}점) {text}", S_SUB_LARGE),
          Paragraph(f"+{score}", S_SCORE)]],
        colWidths=[22*cm, 3*cm],
    )
    sub_row.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
    items.append(sub_row)
    return items


def _build_blank_practice_page(n):
    items = []
    items.append(Spacer(1, 0.5*cm))
    items.append(Paragraph(f"【추가 풀이 공간 — {n}】", S_BLANK_HEADER))
    return items


def build_pdf():
    # 그래프 생성
    make_fig_past3_p1_xt()
    make_fig_past3_p3_xy()
    make_fig_past4_p2_xf()

    problems = _make_problems()
    doc = SimpleDocTemplate(
        str(OUT_PDF), pagesize=landscape(A4),
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=1.5*cm, bottomMargin=1.5*cm,
        title="진도고사 3·4 과거 기출 연습",
        author="신호및시스템",
    )
    story = []
    # 1. 표지
    story.extend(_build_cover_page(problems))
    story.append(PageBreak())
    # 2. sub-question 페이지들
    n_problems = len(problems)
    for p_idx, prob in enumerate(problems):
        n_subs = len(prob["subs"])
        for s_idx, sub in enumerate(prob["subs"]):
            story.extend(_build_subquestion_page(prob, sub, s_idx, n_subs))
            is_last = (p_idx == n_problems - 1 and s_idx == n_subs - 1)
            if not is_last:
                story.append(PageBreak())
    # 3. 추가 풀이 공간 2장
    for n in (1, 2):
        story.append(PageBreak())
        story.extend(_build_blank_practice_page(n))
    doc.build(story)
    return OUT_PDF


if __name__ == "__main__":
    out = build_pdf()
    print(f"Generated: {out}")
