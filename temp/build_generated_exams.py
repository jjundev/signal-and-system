# -*- coding: utf-8 -*-
"""
generated/ 진도고사3·4 연습(시험지) 8종 생성 — 종합과제3·4 발췌.

조립 단위: 온전한 소스문항(원 번호·원 sub-part 보존). 다중 소스를 재라벨하지
않으므로 대응 해설(원본 풀이 통째 병합)과 소스 번호 기준 1:1 대응.
포맷: build_4exams.py V2 (landscape A4, 표지+목차 / 소문항당 1p, 공통부 반복 /
추가 풀이공간 2장).

문항 텍스트: temp/problib_3a,3b,4a,4b.py (PROBLEMS dict) 에서 로드.
산출물 (generated/): 진도고사{3,3_2,3_3,3_4,4,4_2,4_3,4_4}_연습.pdf

의존성: reportlab, matplotlib
"""
import sys
import math
import unicodedata
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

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
FIG_DIR = TEMP / "figs_generated"
FIG_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR = ROOT / "generated"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------- 문항 라이브러리 로드 ----------
sys.path.insert(0, str(TEMP))
from problib_3a import PROBLEMS as P3A
from problib_3b import PROBLEMS as P3B
from problib_4a import PROBLEMS as P4A
from problib_4b import PROBLEMS as P4B
PROB = {"3": {**P3A, **P3B}, "4": {**P4A, **P4B}}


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


# =====================================================
# 1. 그래프 (matplotlib -> PNG)
# =====================================================
def _spine_off(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def _draw_panel(ax, spec):
    """spec: {label, type, ...}. type ∈ baseband|bandpass|trap."""
    amp = spec.get("amp", 1)
    if spec["type"] == "baseband":
        W = spec["W"]; xm = W * 1.8
        ax.plot([-xm, -W, -W, W, W, xm], [0, 0, amp, amp, 0, 0], "k-", lw=1.6)
        ax.set_xticks([-W, 0, W])
    elif spec["type"] == "bandpass":
        W1, W2 = spec["W1"], spec["W2"]; xm = W2 * 1.3
        ax.plot([-xm, -W2, -W2, -W1, -W1], [0, 0, amp, amp, 0], "k-", lw=1.6)
        ax.plot([W1, W1, W2, W2, xm], [0, amp, amp, 0, 0], "k-", lw=1.6)
        ax.plot([-W1, W1], [0, 0], "k-", lw=1.6)
        ax.set_xticks([-W2, -W1, 0, W1, W2])
    elif spec["type"] == "trap":
        B1, B2 = spec["B1"], spec["B2"]; xm = B2 * 1.3
        ax.plot([-xm, -B2, -B1, B1, B2, xm], [0, 0, amp, amp, 0, 0], "k-", lw=1.6)
        ax.set_xticks([-B2, -B1, 0, B1, B2])
        ax.set_xticklabels(["-B₂", "-B₁", "0", "B₁", "B₂"])
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    ax.set_ylim(-0.25 * amp, amp * 1.35)
    ax.set_yticks([amp])
    ax.text(0.03, 0.93, spec["label"], transform=ax.transAxes, fontsize=11)
    ax.text(0.97, 0.06, "f", transform=ax.transAxes, ha="right", fontsize=10, style="italic")
    _spine_off(ax)


def make_spectrum(panels, out, w=8.0, h=2.4):
    n = len(panels)
    fig, axes = plt.subplots(1, n, figsize=(w, h))
    if n == 1:
        axes = [axes]
    for ax, spec in zip(axes, panels):
        _draw_panel(ax, spec)
    fig.tight_layout()
    fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight")
    plt.close(fig)


def make_pulse_train(out):
    """양극성 펄스열 x(t): |t-kT|<τ/2 → V, 그 외 → -V."""
    fig, ax = plt.subplots(figsize=(8.5, 2.6))
    T, tau = 6.0, 2.0
    segs = []
    for k in [-1, 0, 1, 2]:
        c = k * T
        segs.append((c - tau / 2, c + tau / 2, 1))     # +V
        segs.append((c + tau / 2, c + T - tau / 2, -1))  # -V
    for x0, x1, y in segs:
        ax.plot([x0, x1], [y, y], "k-", lw=1.5)
        ax.plot([x1, x1], [-1, 1], "k-", lw=1.0)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-5, 11)
    ax.set_ylim(-1.6, 1.7)
    ax.set_xticks([-tau / 2, tau / 2, T / 2, T])
    ax.set_xticklabels(["-τ/2", "τ/2", "T/2", "T"])
    ax.set_yticks([-1, 1]); ax.set_yticklabels(["-V", "V"])
    ax.text(0.2, 1.35, "x(t)", fontsize=11)
    ax.text(10.6, -0.35, "t", fontsize=11, style="italic")
    _spine_off(ax)
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


def make_square_wave(out):
    """±V 구형파 y(t): (0,T/2)→V, (T/2,T)→-V (홀수 고조파만)."""
    fig, ax = plt.subplots(figsize=(8.5, 2.6))
    T = 4.0
    for k in [-1, 0, 1]:
        c = k * T
        ax.plot([c, c + T / 2], [1, 1], "k-", lw=1.5)
        ax.plot([c + T / 2, c + T], [-1, -1], "k-", lw=1.5)
        ax.plot([c + T / 2, c + T / 2], [-1, 1], "k-", lw=1.0)
        ax.plot([c, c], [-1, 1], "k-", lw=1.0)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-4.5, 8.5)
    ax.set_ylim(-1.6, 1.7)
    ax.set_xticks([T / 2, T]); ax.set_xticklabels(["T/2", "T"])
    ax.set_yticks([-1, 1]); ax.set_yticklabels(["-V", "V"])
    ax.text(0.2, 1.35, "y(t)", fontsize=11)
    ax.text(8.1, -0.35, "t", fontsize=11, style="italic")
    _spine_off(ax)
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


def make_decay(out):
    """x(t) = e^{-2t} u(t)."""
    import numpy as np
    fig, ax = plt.subplots(figsize=(6.5, 2.6))
    t = np.linspace(0, 2.2, 200)
    ax.plot(t, np.exp(-2 * t), "k-", lw=1.7)
    ax.plot([-1.0, 0], [0, 0], "k-", lw=1.7)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-1.0, 2.4); ax.set_ylim(-0.15, 1.2)
    ax.set_xticks([0, 1, 2]); ax.set_yticks([1])
    ax.text(0.5, 0.72, "e^(-2t)", fontsize=11)
    ax.text(0.05, 1.05, "x(t)", fontsize=11)
    ax.text(2.25, -0.1, "t", fontsize=11, style="italic")
    _spine_off(ax)
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


def make_all_figs():
    make_pulse_train("p3_pulse.png")
    make_square_wave("p3_square.png")
    make_decay("p3_decay.png")
    make_spectrum([{"label": "X(f)", "type": "baseband", "W": 10, "amp": 2}], "p3_X2_10.png")
    make_spectrum([{"label": "Y(f)", "type": "bandpass", "W1": 10, "W2": 30, "amp": 1}], "p3_Ybp.png")
    make_spectrum([{"label": "X(f)", "type": "baseband", "W": 10, "amp": 3},
                   {"label": "Y(f)", "type": "bandpass", "W1": 10, "W2": 30, "amp": 1}], "p3_X3_Ybp.png", w=10.5)
    make_spectrum([{"label": "X(f)", "type": "baseband", "W": 10, "amp": 2},
                   {"label": "Y(f)", "type": "bandpass", "W1": 10, "W2": 30, "amp": 1}], "p3_X2_Ybp.png", w=10.5)
    make_spectrum([{"label": "X(f)", "type": "trap", "B1": 1, "B2": 2, "amp": 1}], "p3_am.png")
    make_spectrum([{"label": "X(f)", "type": "baseband", "W": 20, "amp": 1},
                   {"label": "Y(f)", "type": "baseband", "W": 10, "amp": 1}], "p3_X1_20_Y1_10.png", w=10.5)
    make_spectrum([{"label": "X(f)", "type": "baseband", "W": 20, "amp": 1}], "p4_X1_20.png")
    make_spectrum([{"label": "X(f)", "type": "baseband", "W": 30, "amp": 1},
                   {"label": "Y(f)", "type": "baseband", "W": 40, "amp": 1}], "p4_X1_30_Y1_40.png", w=10.5)


# (hw, num) -> (figfile, w_cm, h_cm)
FIGMAP = {
    ("3", 1): ("p3_pulse.png", 15, 4.0), ("3", 3): ("p3_pulse.png", 15, 4.0),
    ("3", 2): ("p3_square.png", 15, 4.0), ("3", 4): ("p3_square.png", 15, 4.0),
    ("3", 22): ("p3_X2_10.png", 10, 3.2), ("3", 23): ("p3_X2_10.png", 10, 3.2),
    ("3", 24): ("p3_Ybp.png", 11, 3.2), ("3", 25): ("p3_Ybp.png", 11, 3.2),
    ("3", 26): ("p3_X3_Ybp.png", 16, 3.4), ("3", 27): ("p3_Ybp.png", 11, 3.2),
    ("3", 28): ("p3_X2_10.png", 10, 3.2), ("3", 31): ("p3_decay.png", 9, 3.4),
    ("3", 32): ("p3_X2_Ybp.png", 16, 3.4), ("3", 33): ("p3_X2_Ybp.png", 16, 3.4),
    ("3", 34): ("p3_am.png", 10, 3.2), ("3", 35): ("p3_X2_10.png", 10, 3.2),
    ("3", 37): ("p3_X2_Ybp.png", 16, 3.4), ("3", 39): ("p3_X1_20_Y1_10.png", 16, 3.4),
    ("4", 27): ("p4_X1_20.png", 10, 3.2), ("4", "27-1"): ("p4_X1_20.png", 10, 3.2),
    ("4", 28): ("p4_X1_20.png", 10, 3.2), ("4", 29): ("p4_X1_20.png", 10, 3.2),
    ("4", "29-1"): ("p4_X1_20.png", 10, 3.2), ("4", 30): ("p4_X1_30_Y1_40.png", 16, 3.4),
}


# =====================================================
# 2. 스타일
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
# 3. 시험지 정의 (items: [(theme, num), ...], num 은 해당 hw 의 소스 번호)
#    문항 집합은 대응 해설(build_generated_solutions.py)과 동일 → 1:1 대응.
# =====================================================
A3 = "A. 주기신호 FS · 선스펙트럼 · 평균전력"
B3 = "B. LTI 주파수응답 · 진폭/위상 스펙트럼"
C3 = "C. 스펙트럼 변조 · 스케일링 · 합성"
A4_ = "A. LTI 주파수응답 · 합성곱 · 출력"
B4 = "B. Impulse 샘플링 · 복원 · Anti-aliasing"
C4 = "C. Laplace 변환 종합"

VERSIONS = [
    {"out": "진도고사3_연습.pdf", "hw": "3", "header": "진도고사 3",
     "subtitle": "원본 미러 (FS·전력 / 주파수응답 / 변조·합성)",
     "items": [(A3, 5), (A3, 8), (A3, 11), (A3, 14), (B3, 40), (B3, 36), (C3, 39), (C3, 28)]},
    {"out": "진도고사3_2_연습.pdf", "hw": "3", "header": "진도고사 3-2",
     "subtitle": "펄스열·구형파 FS / FS-입력 응답 / 시간이동·스케일링",
     "items": [(A3, 1), (A3, 6), (A3, 12), (A3, 13), (B3, 15), (C3, 27), (C3, 22), (C3, 23), (C3, 37)]},
    {"out": "진도고사3_3_연습.pdf", "hw": "3", "header": "진도고사 3-3",
     "subtitle": "구형파·선스펙트럼 / 위상 스펙트럼 / AM",
     "items": [(A3, 2), (A3, 7), (A3, 38), (B3, 16), (B3, 17), (B3, 20), (B3, 30), (C3, 34), (C3, 24), (C3, 25)]},
    {"out": "진도고사3_4_연습.pdf", "hw": "3", "header": "진도고사 3-4",
     "subtitle": "스케일링·합성곱 / 시스템 설계 / 감쇠지수 FT · LTI 차분",
     "items": [(A3, 3), (A3, 4), (A3, 9), (A3, 10), (C3, 26), (C3, 32), (C3, 33), (C3, 29), (C3, 31), (C3, 35)]},

    {"out": "진도고사4_연습.pdf", "hw": "4", "header": "진도고사 4",
     "subtitle": "원본 미러 (LTI ODE 출력 / 샘플링 / Laplace)",
     "items": [(A4_, 13), (A4_, 14), (A4_, 15), (A4_, 16), (A4_, 17), (A4_, 18), (A4_, 19), (B4, 28), (C4, 31)]},
    {"out": "진도고사4_2_연습.pdf", "hw": "4", "header": "진도고사 4-2",
     "subtitle": "3차 ODE / 샘플링 / 복소극 역변환",
     "items": [(A4_, 11), (A4_, 12), (A4_, 10), (B4, 27), (B4, "27-1"), (C4, 36), (C4, 37), (C4, 38), (C4, 44)]},
    {"out": "진도고사4_3_연습.pdf", "hw": "4", "header": "진도고사 4-3",
     "subtitle": "합성곱 / x² 샘플링 / 극·영점 · ROC · 역변환",
     "items": [(A4_, 3), (A4_, 4), (A4_, 5), (A4_, 6), (B4, 29), (B4, "29-1"), (C4, 34), (C4, 35), (C4, 32), (C4, 33)]},
    {"out": "진도고사4_4_연습.pdf", "hw": "4", "header": "진도고사 4-4",
     "subtitle": "e^(-t/2)쌍·FS입력 / 합성곱 샘플링 / 램프·s-합성곱·역변환",
     "items": [(A4_, 7), (A4_, 8), (A4_, 9), (A4_, 23), (A4_, 24), (B4, 30), (C4, 39), (C4, 40), (C4, 41), (C4, 42), (C4, 43)]},
]


def score_of(subs):
    return 15 if (len(subs) == 1 and not subs[0][0]) else 10 * len(subs)


def time_of(subs):
    return max(6, 4 * len(subs) + 4)


def make_prob(hw, num):
    """라이브러리 + 점수/시간/그림을 결합한 런타임 problem dict."""
    src = PROB[hw][num]
    subs = src["subs"]
    fig = FIGMAP.get((hw, num))
    return {
        "num": num, "title": src["title"], "intro": src.get("intro", ""),
        "subs": subs, "time": f"{time_of(subs)}분", "total": score_of(subs),
        "image": fig[0] if fig else None,
        "image_w_cm": fig[1] if fig else 0, "image_h_cm": fig[2] if fig else 0,
    }


# =====================================================
# 4. PDF 빌드
# =====================================================
def _build_cover(version, probs):
    items = []
    n_pages = 1 + sum(len(p["subs"]) for p in probs) + 2
    n_sheets = math.ceil(n_pages / 2)
    header_tbl = Table(
        [[_P("Signals & Systems", S_HEADER),
          _P(f"{version['header']} (종합과제{version['hw']} 발췌 — "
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
        f"본 문제는 <b>종합과제{version['hw']}</b> 발췌 <b>연습용 시험지</b>입니다 "
        f"({version['subtitle']}). 각 문항은 종합과제 원본의 번호·소문항을 그대로 사용하며, "
        f"대응 해설(<b>{version['out'].replace('_연습', '_해설')}</b>)과 "
        f"<font color='#1F3A93'><b>원본 번호 기준 1:1 대응</b></font>합니다.", S_NOTICE))
    items.append(_P(
        "<b>공통 채점 지시.</b> (1) 최소한의 풀이과정 없이는 정답 불인정. "
        "(2) 모든 phase 값은 -π ≤ θ &lt; π (또는 ≤ π) 범위로 표기. "
        "(3) 증명·plot 문항은 단계/축·크기 표기 없이는 부분점수 불가. "
        "(4) 배점은 소문항 수 기준 임시 배분이며 실제 시험과 다를 수 있음.", S_NOTICE))
    if version["hw"] == "3":
        items.append(_P(
            "<b>참고 — 기준 신호 정의</b> (일부 문항이 참조): "
            "<b>x(t)</b>: 양극성 펄스열(진폭 ±V, 폭 τ, 주기 T — 문항 [1]/[3] 그림 참조). "
            "<b>y(t)</b>: ±V 구형파(주기 T, c<sub>k</sub>=2V/(jπk) odd — 문항 [2]/[4] 그림 참조). "
            "<b>z<sub>1</sub>(t)</b>=7+4cos(2t+π/4)+5cos(2.5t-π/4)-6cos(3t+π/2), "
            "<b>z<sub>2</sub>(t)</b>=-5+2cos(2πt+π/4)+6cos(6πt-π/4)-8cos(8πt+π/2), "
            "<b>z<sub>5</sub>(t)</b>=-5+4cos(πt-π/4)-8cos(3t+π/2).", S_NOTICE))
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
        "<b>인쇄 안내.</b> 소문항 (a)/(b)/... 별로 페이지가 분리되며 공통부(제목·intro·그림)는 "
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
    probs = [make_prob(version["hw"], num) for _, num in version["items"]]
    out_pdf = OUT_DIR / version["out"]
    doc = SimpleDocTemplate(
        str(out_pdf), pagesize=landscape(A4),
        leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.5 * cm, bottomMargin=1.5 * cm,
        title=f"{version['header']} 종합과제 발췌 연습", author="신호및시스템")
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
    make_all_figs()
    for v in VERSIONS:
        out, n_pages, total = build_pdf(v)
        print(f"Generated: {out.name}  ({n_pages}p, {total}점, 문항 {len(v['items'])}개)")


if __name__ == "__main__":
    main()
