# -*- coding: utf-8 -*-
"""
generated/ 종합과제1·2 연습(시험지) 6종 생성 — 종합과제1·2 발췌, 테마별 다중 버전.

조립 단위: 온전한 소스문항(원 번호·원 sub-part 보존). 대응 해설
(build_jonghap12_solutions.py, 원본 풀이 통째 병합)과 소스 번호 기준 1:1 대응.
포맷: build_generated_exams.py V2 (landscape A4, 표지+목차 / 소문항당 1p,
공통부 반복 / 추가 풀이공간 2장). 실제 진도고사1(종합과제1·2 합본 출제) 스타일
참고: 점/분 표기·채점 주의·증명 요구.

문항 텍스트: temp/problib_1,2.py (PROBLEMS dict) 에서 로드.
산출물:
  종합과제/generated/종합과제1/종합과제{1,1_2,1_3}_연습.pdf
  종합과제/generated/종합과제2/종합과제{2,2_2,2_3}_연습.pdf

의존성: reportlab, matplotlib, numpy
"""
import sys
import math
import unicodedata
from pathlib import Path

import numpy as np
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
FIG_DIR = TEMP / "figs_jonghap12"
FIG_DIR.mkdir(parents=True, exist_ok=True)
GEN_DIR = ROOT / "종합과제" / "generated"
OUT_DIRS = {"1": GEN_DIR / "종합과제1", "2": GEN_DIR / "종합과제2"}
for d in OUT_DIRS.values():
    d.mkdir(parents=True, exist_ok=True)

# ---------- 문항 라이브러리 ----------
sys.path.insert(0, str(TEMP))
from problib_1 import PROBLEMS as P1
from problib_2 import PROBLEMS as P2
PROB = {"1": P1, "2": P2}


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
                 ("⁄", "/"), ("&le;", "≤"), ("&ge;", "≥")]:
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
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)


def _axes(ax, xlim, ylim):
    ax.axhline(0, color="k", lw=0.8)
    ax.axvline(0, color="k", lw=0.8)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    _spine_off(ax)


def _ct_piecewise(ax, pts, xticks, yticks, label, xlim, ylim, lw=1.8):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, "k-", lw=lw, solid_capstyle="round")
    _axes(ax, xlim, ylim)
    ax.set_xticks(xticks)
    ax.set_yticks(yticks)
    ax.tick_params(labelsize=11)
    ax.text(0.01, 0.96, label, transform=ax.transAxes, fontsize=13, va="top")
    ax.text(0.985, 0.42, "t", transform=ax.transAxes, ha="right",
            fontsize=12, style="italic")


def _stem(ax, vals, nmin, nmax, label, ylim, yticks):
    ns = list(range(nmin, nmax + 1))
    for n in ns:
        v = vals.get(n, 0)
        if v != 0:
            ax.plot([n, n], [0, v], "k-", lw=1.6)
        ax.plot([n], [v], "ko", ms=6)
    _axes(ax, (nmin - 0.6, nmax + 0.8), ylim)
    ax.set_xticks(ns)
    ax.set_yticks(yticks)
    ax.tick_params(labelsize=10)
    ax.text(0.01, 0.96, label, transform=ax.transAxes, fontsize=13, va="top")
    ax.text(0.985, 0.42, "n", transform=ax.transAxes, ha="right",
            fontsize=12, style="italic")


# ---- 종합과제1 [11] x(t) : 0(t<0), 2(0..2), 4-t(2..4), 0(t>4) ----
def make_hw1_11_xt(out):
    fig, ax = plt.subplots(figsize=(6.8, 2.8))
    pts = [(-1, 0), (0, 0), (0, 2), (2, 2), (4, 0), (5, 0)]
    _ct_piecewise(ax, pts, [0, 2, 4], [2], "x(t)", (-1.0, 5.0), (-0.5, 2.7))
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


# ---- 종합과제2 [5]/[16] x(t) : 2(0..2), -1(2..6) ----
def make_hw2_xt_step(out):
    fig, ax = plt.subplots(figsize=(7.2, 2.7))
    pts = [(-1, 0), (0, 0), (0, 2), (2, 2), (2, -1), (6, -1), (6, 0), (7, 0)]
    _ct_piecewise(ax, pts, [0, 2, 6], [-1, 2], "x(t)", (-1.0, 7.2), (-1.6, 2.7))
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


# ---- 종합과제2 [6] yu(t) : 삼각 0->(2,2)->(4,0) ----
def make_hw2_06_yu(out):
    fig, ax = plt.subplots(figsize=(6.8, 2.7))
    pts = [(-0.6, 0), (0, 0), (2, 2), (4, 0), (5, 0)]
    _ct_piecewise(ax, pts, [0, 2, 4], [2], "yu(t)", (-0.6, 5.2), (-0.5, 2.7))
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


# ---- 종합과제2 [14] h(t) : 삼각 (0,2)->(2,0) ----
def make_hw2_14_ht(out):
    fig, ax = plt.subplots(figsize=(5.8, 2.7))
    pts = [(0, 0), (0, 2), (2, 0), (3, 0)]
    _ct_piecewise(ax, pts, [0, 2], [2], "h(t)", (-0.8, 3.4), (-0.5, 2.7))
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


# ---- 종합과제2 [9] x[n] stem ----
def make_hw2_09_xn(out):
    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    vals = {0: 2, 1: -2, 2: -1, 3: 1, 4: 1, 6: 2}
    _stem(ax, vals, -1, 8, "x[n]", (-2.6, 2.7), [-2, -1, 1, 2])
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


# ---- 종합과제2 [11] h[n] stem : {0:2, 2:-2} ----
def make_hw2_11_hn(out):
    fig, ax = plt.subplots(figsize=(6.2, 2.9))
    vals = {0: 2, 2: -2}
    _stem(ax, vals, -1, 5, "h[n]", (-2.6, 2.7), [-2, -1, 1, 2])
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


# ---- 종합과제2 [13] h[n] & x[n] pair ----
def make_hw2_13_pair(out):
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 2.9))
    _stem(axes[0], {-1: 1, 0: 1, 1: 1}, -3, 3, "h[n]", (-0.6, 2.5), [1, 2])
    _stem(axes[1], {0: 2, 1: 2, 2: 2, 3: 2}, -1, 6, "x[n]", (-0.6, 2.6), [2])
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


# ---- 종합과제2 [16] h(t) & x(t) pair ----
def make_hw2_16_pair(out):
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 2.7))
    # h(t) = 2 constant for t>=0 (반무한)
    axes[0].plot([0, 0], [0, 2], "k-", lw=1.8)
    axes[0].plot([0, 4.4], [2, 2], "k-", lw=1.8)
    _axes(axes[0], (-0.8, 4.8), (-1.6, 2.7))
    axes[0].set_xticks([0, 2]); axes[0].set_yticks([-1, 2]); axes[0].tick_params(labelsize=11)
    axes[0].text(0.01, 0.96, "h(t)", transform=axes[0].transAxes, fontsize=13, va="top")
    axes[0].text(0.985, 0.5, "t", transform=axes[0].transAxes, ha="right", fontsize=12, style="italic")
    # x(t) = 2 (0..2), -1 (2..6)
    pts = [(-1, 0), (0, 0), (0, 2), (2, 2), (2, -1), (6, -1), (6, 0), (7, 0)]
    _ct_piecewise(axes[1], pts, [0, 2, 6], [-1, 2], "x(t)", (-1.0, 7.2), (-1.6, 2.7))
    fig.tight_layout(); fig.savefig(FIG_DIR / out, dpi=200, bbox_inches="tight"); plt.close(fig)


def make_all_figs():
    make_hw1_11_xt("hw1_11_xt.png")
    make_hw2_xt_step("hw2_05_xt.png")
    make_hw2_06_yu("hw2_06_yu.png")
    make_hw2_14_ht("hw2_14_ht.png")
    make_hw2_09_xn("hw2_09_xn.png")
    make_hw2_11_hn("hw2_11_hn.png")
    make_hw2_13_pair("hw2_13_pair.png")
    make_hw2_16_pair("hw2_16_pair.png")


# (hw, num) -> (figfile, w_cm, h_cm)
FIGMAP = {
    ("1", 11): ("hw1_11_xt.png", 11, 4.0),
    ("2", 5):  ("hw2_05_xt.png", 12, 3.8),
    ("2", 6):  ("hw2_06_yu.png", 11, 3.8),
    ("2", 9):  ("hw2_09_xn.png", 13, 4.0),
    ("2", 11): ("hw2_11_hn.png", 11, 4.0),
    ("2", 13): ("hw2_13_pair.png", 18, 3.8),
    ("2", 14): ("hw2_14_ht.png", 9.5, 3.8),
    ("2", 16): ("hw2_16_pair.png", 18, 3.6),
}


# =====================================================
# 2. 스타일 (build_generated_exams.py 계승)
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
# 3. 시험지 정의 (테마별 분할 — 각 문항은 정확히 한 버전에 한 번)
# =====================================================
# 종합과제1 테마
A1 = "A. 신호·시스템 기본 개념"
B1 = "B. 복소수 (직교형 ↔ Euler형)"
C1 = "C. 에너지·전력 · 정현파"
D1 = "D. 신호 변환 · 스케치"
E1 = "E. 임펄스 함수 · LTI 판별"
# 종합과제2 테마
A2 = "A. LTI 입출력 관계 · zero-state"
B2 = "B. 단위계단·임펄스 분해 · 시스템 응답"
C2 = "C. 합성곱 (합성곱합·합성곱적분)"
D2 = "D. 정현파 · 선스펙트럼"
E2 = "E. LTI 주파수응답 · 출력"

VERSIONS = [
    # ---------- 종합과제1 (← Homework 1) ----------
    {"out": "종합과제1_연습.pdf", "hw": "1", "header": "종합과제 1",
     "subtitle": "복소수 연산 · 에너지/전력 · 정현파 (개념 포함)",
     "items": [(A1, 1), (A1, 6), (B1, 3), (B1, 4), (B1, 5), (C1, 10), (C1, 19)]},
    {"out": "종합과제1_2_연습.pdf", "hw": "1", "header": "종합과제 1-2",
     "subtitle": "신호 변환·스케치 (반전·스케일·합성·표본화)",
     "items": [(A1, 7), (A1, 17), (D1, 11), (D1, 12), (D1, 13), (D1, 14)]},
    {"out": "종합과제1_3_연습.pdf", "hw": "1", "header": "종합과제 1-3",
     "subtitle": "임펄스 함수 · 시스템 성질(선형성·시불변성)",
     "items": [(A1, 2), (A1, 8), (A1, 9), (A1, 18), (E1, 15), (E1, 16)]},

    # ---------- 종합과제2 (← Homework 2) ----------
    {"out": "종합과제2_연습.pdf", "hw": "2", "header": "종합과제 2",
     "subtitle": "LTI 입출력 · 계단/임펄스 분해 · 시스템 응답",
     "items": [(A2, 1), (A2, 3), (B2, 5), (B2, 6), (B2, 7), (B2, 8), (B2, 9), (B2, 10)]},
    {"out": "종합과제2_2_연습.pdf", "hw": "2", "header": "종합과제 2-2",
     "subtitle": "합성곱 (DT·CT, 해석적·도식적)",
     "items": [(A2, 2), (A2, 4), (C2, 11), (C2, 12), (C2, 13), (C2, 14), (C2, 15), (C2, 16), (C2, 17)]},
    {"out": "종합과제2_3_연습.pdf", "hw": "2", "header": "종합과제 2-3",
     "subtitle": "정현파 · 선스펙트럼 · LTI 주파수응답",
     "items": [(D2, 18), (D2, 19), (D2, 20), (E2, 21), (E2, 22), (E2, 23)]},
]


def score_of(subs):
    return 15 if (len(subs) == 1 and not subs[0][0]) else 10 * len(subs)


def time_of(subs):
    return max(6, 4 * len(subs) + 4)


def make_prob(hw, num):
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
          _P(f"{version['header']} (Homework{version['hw']} 발췌 — "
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
        f"본 문제는 <b>종합과제{version['hw']}(Homework {version['hw']})</b> 발췌 "
        f"<b>연습용 시험지</b>입니다 ({version['subtitle']}). 각 문항은 종합과제 원본의 번호·소문항을 "
        f"그대로 사용하며, 대응 해설(<b>{version['out'].replace('_연습', '_해설')}</b>)과 "
        f"<font color='#1F3A93'><b>원본 번호 기준 1:1 대응</b></font>합니다. "
        f"종합과제1·2는 실제 <b>진도고사1</b>(두 과제 합본 4문제)로 출제되었으며, "
        f"본 시험지는 그 출제 형식(점/분·증명 요구·핵심 수치 기재)을 따릅니다.", S_NOTICE))
    items.append(_P(
        "<b>공통 채점 지시 (진도고사1 기준).</b> (1) 최소한의 풀이과정이 없으면 정답으로 인정하지 않음. "
        "(2) 증명·plot 문항은 단계/주요 지점의 수치·축 표기가 없으면 부분점수 불가. "
        "(3) 모든 phase 값은 -π ≤ θ &lt; π (또는 ≤ π) 범위로 표기. "
        "(4) 배점은 소문항 수 기준 임시 배분이며 실제 시험과 다를 수 있음.", S_NOTICE))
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
    out_pdf = OUT_DIRS[version["hw"]] / version["out"]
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
        rel = out.relative_to(ROOT)
        print(f"Generated: {rel}  ({n_pages}p, {total}점, 문항 {len(v['items'])}개)")


if __name__ == "__main__":
    main()
