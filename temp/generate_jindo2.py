# -*- coding: utf-8 -*-
"""
진도고사 2 예측 문제 + 해설 PDF 생성 스크립트.

산출물:
  - 진도고사/진도고사2_예측.pdf       (문제지)
  - 진도고사/진도고사2_예측_답.pdf    (해설지)

의존성: reportlab, matplotlib, pypdf
"""

import copy
import os
import sys
import unicodedata
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
# 한글 폰트 + LaTeX mathtext (X̃, X̂ 등 결합 액센트 렌더용)
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "cm"   # LaTeX-like


def _apply_sol_graph_style(ax):
    """해설 그래프 일관 스타일: spine off, 굵기, 폰트."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(labelsize=9)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_linewidth(0.8)

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, black, white
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Image, KeepTogether,
)
from reportlab.platypus.flowables import HRFlowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ---------- 경로 ----------
ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
TEMP = ROOT / "temp"
OUT_DIR = ROOT / "진도고사"
# v1~v5 PDF 경로는 main() 에서 동적 생성
PROBLEM_PDF = OUT_DIR / "진도고사2_예측_v1.pdf"
SOLUTION_PDF = OUT_DIR / "진도고사2_예측_v1_답.pdf"

# ---------- 폰트 ----------
pdfmetrics.registerFont(TTFont("Malgun", r"C:\Windows\Fonts\malgun.ttf"))
pdfmetrics.registerFont(TTFont("MalgunBd", r"C:\Windows\Fonts\malgunbd.ttf"))


# ---------- 글리프 호환 정규화 ----------
# 맑은 고딕에 글리프 없는 유니코드를 ASCII 대체 (렌더 누락 방지).
_GLYPH_FIX = {
    "−": "-",      # − minus  → ASCII hyphen
    "∗": "*",      # ∗ asterisk operator → ASCII *
    "X̃": "X̃".replace("̃", "~"),   # X̃ → X~
    "Ỹ": "Y~",
    "Z̃": "Z~",
    "X̂": "X^",   # X̂ → X^
    "Ŷ": "Y^",
    "Ẑ": "Z^",
    "̃": "~",     # combining tilde → ~
    "̂": "^",     # combining circumflex → ^
    "≤": "<=",    # ≤ (실제로는 맑은 고딕 지원, 보존)
    "≥": ">=",    # ≥
}
# ≤, ≥, ∈, ∞, ∫, ∑, π, ω, δ, ε, ↔, →, ←, ★ 등은 맑은 고딕 지원 확인됨 → 그대로 유지
_KEEP_AS_IS = {"≤", "≥", "∈", "∞", "∫",
               "∑", "π", "ω", "δ", "ε",
               "↔", "→", "←"}


def _fix_glyphs(s):
    """
    1) 라틴 결합 액센트만 분해 → 한글은 보존.
       Ỹ→Y+̃, Ŷ→Y+̂, X̃→X+̃ 등 라틴 베이스 + combining mark 만 NFKD.
    2) combining tilde(U+0303) → ~, combining circumflex(U+0302) → ^.
    3) 나머지 combining marks 제거.
    4) − ∗ 등 단일문자 치환.
    한글 (U+AC00~U+D7AF) 음절은 NFKD가 자모 분해하므로,
    NFKD 적용 후 한글 음절은 NFC로 재합성한다.
    """
    if not isinstance(s, str):
        return s
    # 1. NFKD 분해 (라틴 결합 액센트 + 한글 자모 모두 분해됨)
    decomposed = unicodedata.normalize("NFD", s)
    # 2. combining tilde / circumflex → ASCII
    out = decomposed.replace("̃", "~").replace("̂", "^")
    # 3. 나머지 라틴 combining marks (U+0300~U+036F) 제거
    out = "".join(ch for ch in out
                  if not (0x0300 <= ord(ch) <= 0x036F))
    # 4. NFC 재합성 (분해된 한글 자모 → 한글 음절로 복원)
    out = unicodedata.normalize("NFC", out)
    # 5. 단일문자 치환
    for k, v in [("−", "-"), ("∗", "*")]:
        out = out.replace(k, v)
    return out


# =====================================================
# 1. 그래프 생성 (matplotlib)
# =====================================================

def make_fig_q3_xy():
    """Q3: X(f) rect(f/20) ampl 2, Y(f) ±20 두 개 rect ampl 1."""
    fig, axes = plt.subplots(1, 2, figsize=(7, 2.2))
    # X(f)
    ax = axes[0]
    ax.plot([-30, -10, -10, 10, 10, 30], [0, 0, 2, 2, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-35, 35); ax.set_ylim(-0.3, 2.6)
    ax.set_xticks([-10, 0, 10]); ax.set_yticks([2])
    ax.text(0.95, 0.92, "X(f)", transform=ax.transAxes, ha="right", fontsize=10)
    ax.text(0.95, 0.05, "f", transform=ax.transAxes, ha="right", fontsize=9, style="italic")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    # Y(f)
    ax = axes[1]
    ax.plot([-40, -30, -30, -10, -10, 10, 10, 30, 30, 40],
            [0, 0, 1, 1, 0, 0, 1, 1, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-40, 40); ax.set_ylim(-0.15, 1.4)
    ax.set_xticks([-30, -10, 0, 10, 30]); ax.set_yticks([1])
    ax.text(0.95, 0.92, "Y(f)", transform=ax.transAxes, ha="right", fontsize=10)
    ax.text(0.95, 0.05, "f", transform=ax.transAxes, ha="right", fontsize=9, style="italic")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.tight_layout()
    out = TEMP / "jindo2_fig_q3_xy.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out


def make_fig_q4_xf():
    """Q4: X(f) = rect(f/40), |f|<=20."""
    fig, ax = plt.subplots(figsize=(5, 2.0))
    ax.plot([-35, -20, -20, 20, 20, 35], [0, 0, 1, 1, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-35, 35); ax.set_ylim(-0.15, 1.4)
    ax.set_xticks([-20, 0, 20]); ax.set_yticks([1])
    ax.text(0.95, 0.92, "X(f)", transform=ax.transAxes, ha="right", fontsize=10)
    ax.text(0.95, 0.05, "f [Hz]", transform=ax.transAxes, ha="right", fontsize=9, style="italic")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.tight_layout()
    out = TEMP / "jindo2_fig_q4_xf.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out


def make_fig_q6a_rlc():
    """RLC 직렬 회로도: R=3kΩ - C=100nF - L=500mH, L 양단이 출력."""
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.set_xlim(0, 12); ax.set_ylim(0, 6)
    ax.axis("off")
    # 좌측 입력
    ax.plot([0.5, 0.5], [4.5, 1.5], "k-", lw=1.2)  # 입력 좌측 세로선
    ax.text(0.3, 5.0, "+", fontsize=11); ax.text(0.3, 1.0, "-", fontsize=11)
    ax.text(0.0, 3.0, "x(t)", fontsize=10, ha="right")
    # 입력 소스 (원)
    ax.add_patch(mpatches.Circle((0.5, 3.0), 0.35, fill=False, lw=1.2))
    ax.text(0.5, 3.0, "~", fontsize=14, ha="center", va="center")
    # 상단 회로
    ax.plot([0.5, 2.5], [4.5, 4.5], "k-", lw=1.2)
    # R
    ax.add_patch(mpatches.Rectangle((2.5, 4.3), 1.5, 0.4, fill=False, lw=1.2))
    ax.text(3.25, 5.0, "R = 3 kΩ", fontsize=9, ha="center")
    ax.plot([4.0, 6.0], [4.5, 4.5], "k-", lw=1.2)
    # C (두 평행선)
    ax.plot([6.0, 6.0], [4.2, 4.8], "k-", lw=2)
    ax.plot([6.3, 6.3], [4.2, 4.8], "k-", lw=2)
    ax.text(6.15, 5.1, "C = 100 nF", fontsize=9, ha="center")
    ax.plot([6.3, 9.0], [4.5, 4.5], "k-", lw=1.2)
    # 우측 위로 가서 L로
    ax.plot([9.0, 9.0], [4.5, 4.0], "k-", lw=1.2)
    # L (코일 - 작은 호 3개)
    for i, cx in enumerate([9.0, 9.0, 9.0]):
        ax.add_patch(mpatches.Arc((9.0, 4.0 - i*0.5), 0.6, 0.5,
                                  theta1=0, theta2=180, lw=1.2))
    ax.plot([9.0, 9.0], [2.5, 1.5], "k-", lw=1.2)
    ax.text(9.6, 3.0, "L = 500 mH", fontsize=9, ha="left")
    # 하단 회로
    ax.plot([0.5, 9.0], [1.5, 1.5], "k-", lw=1.2)
    # 출력 (L 양단)
    ax.plot([10.5, 10.5], [4.5, 1.5], "k-", lw=1.2)
    ax.plot([9.0, 10.5], [4.5, 4.5], "k-", lw=1.2)
    ax.plot([9.0, 10.5], [1.5, 1.5], "k-", lw=1.2)
    ax.text(10.7, 5.0, "+", fontsize=11); ax.text(10.7, 1.0, "-", fontsize=11)
    ax.text(11.5, 3.0, "y(t)", fontsize=10, ha="left")
    fig.tight_layout()
    out = TEMP / "jindo2_fig_q6a_rlc.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out


# ===== 해설 그래프 9장 =====

def make_sol_q1_b_linespectrum():
    """[1](b) Two-sided line spectrum: 5개 stem (mag + phase)."""
    import numpy as np
    ks = np.array([-4, -3, -1, 0, 1, 3, 4])
    omegas = 2*np.pi * ks
    mags = [4, 3, 2, 5, 2, 3, 4]
    phases = [np.pi/2, np.pi/4, -np.pi/4, np.pi,
              np.pi/4, -np.pi/4, -np.pi/2]
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 4.2))
    ax1.stem(omegas, mags, basefmt=" ", linefmt="k-", markerfmt="ko")
    ax1.set_ylabel("|c_k|"); ax1.set_xlabel("ω")
    ax1.axhline(0, color="k", lw=0.5); ax1.axvline(0, color="k", lw=0.5)
    ax1.set_ylim(0, 6)
    _apply_sol_graph_style(ax1)
    ax1.set_title("|c_k| (magnitude)", fontsize=10)
    ax2.stem(omegas, phases, basefmt=" ", linefmt="k-", markerfmt="ko")
    ax2.set_ylabel("∠c_k"); ax2.set_xlabel("ω")
    ax2.axhline(0, color="k", lw=0.5); ax2.axvline(0, color="k", lw=0.5)
    ax2.set_yticks([-np.pi, -np.pi/2, 0, np.pi/4, np.pi/2, np.pi])
    ax2.set_yticklabels([r"$-\pi$", r"$-\pi/2$", "0",
                         r"$\pi/4$", r"$\pi/2$", r"$\pi$"])
    ax2.set_ylim(-np.pi-0.3, np.pi+0.3)
    _apply_sol_graph_style(ax2)
    ax2.set_title("∠c_k (phase)", fontsize=10)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q1_b_linespectrum.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_sol_q3_a_scaling():
    """[3](a) x(3t)+y(2t) 스펙트럼."""
    fig, ax = plt.subplots(figsize=(7, 2.4))
    # x(3t): 진폭 2/3, |f| ≤ 30
    ax.plot([-70, -30, -30, 30, 30, 70], [0, 0, 2/3, 2/3, 0, 0],
            "b-", lw=1.5, label="x(3t)")
    # y(2t): 진폭 1/2, |f| ∈ [20, 60]
    ax.plot([-70, -60, -60, -20, -20, 20, 20, 60, 60, 70],
            [0, 0, 0.5, 0.5, 0, 0, 0.5, 0.5, 0, 0],
            "r--", lw=1.5, label="y(2t)")
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-70, 70); ax.set_ylim(-0.15, 1)
    ax.set_xticks([-60, -30, -20, 0, 20, 30, 60])
    ax.set_ylabel("amplitude"); ax.set_xlabel("f")
    ax.legend(loc="upper right", fontsize=8)
    ax.set_title("x(3t)+y(2t) — BW = 60", fontsize=10)
    _apply_sol_graph_style(ax)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q3_a_scaling.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_sol_q3_b_conv():
    """[3](b) x(2t)*y(t) 스펙트럼 = X(f/2)/2 · Y(f), |f|∈[10,20], 진폭 1."""
    fig, ax = plt.subplots(figsize=(7, 2.2))
    ax.plot([-30, -20, -20, -10, -10, 10, 10, 20, 20, 30],
            [0, 0, 1, 1, 0, 0, 1, 1, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-30, 30); ax.set_ylim(-0.15, 1.4)
    ax.set_xticks([-20, -10, 0, 10, 20]); ax.set_yticks([1])
    ax.set_xlabel("f"); ax.set_title("x(2t) * y(t) — BW = 20", fontsize=10)
    _apply_sol_graph_style(ax)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q3_b_conv.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_sol_q3_c_product():
    """[3](c) x(t)·y(t) = X*Y 결과 (사다리꼴), BW = 40."""
    fig, ax = plt.subplots(figsize=(7, 2.2))
    # X*Y: triangle convolution sketch
    xs = [-40, -30, -10, 10, 30, 40]
    ys = [0, 4, 8, 8, 4, 0]
    # 좌측 + 우측 사다리꼴
    ax.plot([-50, -40, -30, -10, 10, 30, 40, 50],
            [0, 0, 4, 8, 8, 4, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-50, 50); ax.set_ylim(-0.5, 10)
    ax.set_xticks([-40, -30, -10, 0, 10, 30, 40])
    ax.set_xlabel("f"); ax.set_ylabel(r"$X * Y$")
    ax.set_title(r"$x(t) \cdot y(t) \leftrightarrow X * Y$ — BW = 40 (사다리꼴)",
                 fontsize=10)
    _apply_sol_graph_style(ax)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q3_c_product.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_sol_q4_b_oversampling():
    """[4](b) fs=80 oversampling: X̃(f) 복제 ±80, X̂(f) = X(f)."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 3.8))
    # X̃(f): rect at 0, ±80, ±160
    for c in [-160, -80, 0, 80, 160]:
        ax1.plot([c-20, c-20, c+20, c+20], [0, 1, 1, 0], "k-", lw=1.5)
    ax1.axhline(0, color="k", lw=0.5); ax1.axvline(0, color="k", lw=0.5)
    ax1.set_xlim(-200, 200); ax1.set_ylim(-0.15, 1.4)
    ax1.set_xticks([-160, -80, -20, 0, 20, 80, 160])
    ax1.set_xlabel("f [Hz]")
    ax1.set_title(r"$\tilde{X}(f)$, fs=80 (over-sampling, no overlap)",
                  fontsize=10)
    _apply_sol_graph_style(ax1)
    # X̂(f) = X(f) (LPF 통과)
    ax2.plot([-50, -20, -20, 20, 20, 50], [0, 0, 1, 1, 0, 0], "k-", lw=1.5)
    ax2.axhline(0, color="k", lw=0.5); ax2.axvline(0, color="k", lw=0.5)
    ax2.set_xlim(-50, 50); ax2.set_ylim(-0.15, 1.4)
    ax2.set_xticks([-20, 0, 20])
    ax2.set_xlabel("f [Hz]")
    ax2.set_title(r"$\hat{X}(f) = X(f)$ (완전 복원)", fontsize=10)
    _apply_sol_graph_style(ax2)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q4_b_oversampling.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_sol_q4_d_aliasing():
    """[4](d) fs=20 under-sampling: X̃(f) 복제 겹침, X̂(f) 왜곡."""
    import numpy as np
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 3.8))
    # X̃(f): rect at 0, ±20, ±40 — overlap 발생
    xs = np.linspace(-60, 60, 1200)
    ys = np.zeros_like(xs)
    for c in [-40, -20, 0, 20, 40]:
        ys += ((xs >= c-20) & (xs <= c+20)).astype(float)
    ax1.plot(xs, ys, "k-", lw=1.5)
    ax1.fill_between(xs, 0, ys, where=(ys > 1),
                     color="red", alpha=0.3, label="aliasing")
    ax1.axhline(0, color="k", lw=0.5); ax1.axvline(0, color="k", lw=0.5)
    ax1.set_xlim(-60, 60); ax1.set_ylim(-0.15, 3)
    ax1.set_xticks([-40, -20, 0, 20, 40])
    ax1.set_xlabel("f [Hz]")
    ax1.legend(loc="upper right", fontsize=8)
    ax1.set_title(r"$\tilde{X}(f)$, fs=20 (under-sampling, aliasing)",
                  fontsize=10)
    _apply_sol_graph_style(ax1)
    # X̂(f) = LPF(±10) → 손실된 신호
    ys_recon = (np.abs(xs) <= 10).astype(float) * 2   # aliased region 2배 진폭
    ax2.plot(xs, ys_recon, "r-", lw=1.5, label="distorted")
    ax2.plot(xs, (np.abs(xs) <= 20).astype(float), "k--",
             lw=1, label="original X(f)")
    ax2.axhline(0, color="k", lw=0.5); ax2.axvline(0, color="k", lw=0.5)
    ax2.set_xlim(-30, 30); ax2.set_ylim(-0.15, 2.6)
    ax2.set_xticks([-20, -10, 0, 10, 20])
    ax2.set_xlabel("f [Hz]")
    ax2.legend(loc="upper right", fontsize=8)
    ax2.set_title(r"$\hat{X}(f)$ (folded, distorted)", fontsize=10)
    _apply_sol_graph_style(ax2)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q4_d_aliasing.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_sol_q4_e_xsquared():
    """[4](e) y=x² → Y(f)=X*X (삼각형), BW=40. fs=60 aliasing."""
    import numpy as np
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 3.8))
    # Y(f) = X*X 삼각형 (BW 40)
    xs = np.linspace(-50, 50, 1000)
    ys = np.maximum(0, 40 - np.abs(xs)) / 40 * 40   # 삼각형 진폭 40
    ax1.plot(xs, ys, "k-", lw=1.5)
    ax1.axhline(0, color="k", lw=0.5); ax1.axvline(0, color="k", lw=0.5)
    ax1.set_xlim(-50, 50); ax1.set_ylim(-2, 45)
    ax1.set_xticks([-40, -20, 0, 20, 40])
    ax1.set_xlabel("f [Hz]")
    ax1.set_title(r"$Y(f) = X * X$ — BW = 40 (x²이라 2배)", fontsize=10)
    _apply_sol_graph_style(ax1)
    # fs=60, Ỹ(f) 복제 겹침
    ys_tilde = np.zeros_like(xs)
    for c in [-60, 0, 60]:
        ys_tilde += np.maximum(0, 40 - np.abs(xs - c)) / 40 * 40
    ax2.plot(xs, ys_tilde, "k-", lw=1.5)
    ax2.fill_between(xs, 0, ys_tilde, where=(ys_tilde > 40),
                     color="red", alpha=0.3, label="aliasing")
    ax2.axhline(0, color="k", lw=0.5); ax2.axvline(0, color="k", lw=0.5)
    ax2.set_xlim(-100, 100); ax2.set_ylim(-2, 60)
    ax2.set_xticks([-60, -40, 0, 40, 60])
    ax2.set_xlabel("f [Hz]")
    ax2.legend(loc="upper right", fontsize=8)
    ax2.set_title(r"$\tilde{Y}(f)$, fs=60 (60<2·40=80 → aliasing)",
                  fontsize=10)
    _apply_sol_graph_style(ax2)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q4_e_xsquared.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_sol_q5_b_polezero():
    """[5](b) s-plane pole-zero: zero=-5, poles=-3±j4."""
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.axhline(0, color="k", lw=0.6); ax.axvline(0, color="k", lw=0.6)
    # Zero
    ax.plot([-5], [0], "ko", markersize=14, markerfacecolor="white",
            markeredgewidth=1.5, label="zero")
    # Poles
    ax.plot([-3, -3], [4, -4], "kx", markersize=14, markeredgewidth=2,
            label="pole")
    # Labels
    ax.annotate("(-5, 0)", (-5, 0), xytext=(-6.5, 0.5), fontsize=9)
    ax.annotate("(-3, +4)", (-3, 4), xytext=(-2.5, 4.3), fontsize=9)
    ax.annotate("(-3, -4)", (-3, -4), xytext=(-2.5, -4.7), fontsize=9)
    ax.set_xlim(-8, 4); ax.set_ylim(-6, 6)
    ax.set_xlabel("Re(s)"); ax.set_ylabel("Im(s)")
    ax.set_xticks(range(-8, 5, 2))
    ax.set_yticks(range(-6, 7, 2))
    ax.grid(True, alpha=0.3, ls=":")
    ax.legend(loc="upper left", fontsize=8)
    ax.set_title("Pole-zero plot, s-plane", fontsize=10)
    _apply_sol_graph_style(ax)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q5_b_polezero.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_sol_q6b_amseq():
    """[6β] AM 시퀀스: X(f) → X_c(f) → Z(f) → baseband (4 subplot)."""
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 5))
    B1, B2 = 1, 2
    f0 = 6
    # (1) X(f): 삼각형
    ax = axes[0, 0]
    ax.plot([-B2-0.5, -B2, -B1, 0, B1, B2, B2+0.5],
            [0, 0, 0.5, 1, 0.5, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-9, 9); ax.set_ylim(-0.15, 1.4)
    ax.set_xticks([-B2, 0, B2])
    ax.set_xticklabels([r"$-B_2$", "0", r"$B_2$"])
    ax.set_title("(1) X(f)", fontsize=10)
    _apply_sol_graph_style(ax)
    # (2) X_c(f): ±f0 shift + 임펄스 + 삼각형 복제
    ax = axes[0, 1]
    for sign in [-1, +1]:
        c = sign * f0
        ax.plot([c-B2-0.5, c-B2, c-B1, c, c+B1, c+B2, c+B2+0.5],
                [0, 0, 0.5, 1, 0.5, 0, 0], "k-", lw=1.5)
        ax.annotate("", xy=(c, 1.3), xytext=(c, 0),
                    arrowprops=dict(arrowstyle="-|>", color="b", lw=1.5))
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-12, 12); ax.set_ylim(-0.15, 1.5)
    ax.set_xticks([-f0, 0, f0])
    ax.set_xticklabels([r"$-f_0$", "0", r"$f_0$"])
    ax.set_title(r"(2) $X_c(f) = [\delta + X] * [\delta(\pm f_0)]$",
                 fontsize=10)
    _apply_sol_graph_style(ax)
    # (3) Z(f): baseband + +/-2f0 sidebands
    ax = axes[1, 0]
    # baseband (DC 임펄스 + 삼각형)
    ax.plot([-B2-0.5, -B2, -B1, 0, B1, B2, B2+0.5],
            [0, 0, 0.5, 1, 0.5, 0, 0], "k-", lw=1.5)
    ax.annotate("", xy=(0, 1.3), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="b", lw=1.5))
    # ±2f0
    for sign in [-1, +1]:
        c = sign * 2 * f0
        ax.plot([c-B2-0.5, c-B2, c-B1, c, c+B1, c+B2, c+B2+0.5],
                [0, 0, 0.25, 0.5, 0.25, 0, 0], "k-", lw=1.2)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-16, 16); ax.set_ylim(-0.15, 1.5)
    ax.set_xticks([-2*f0, 0, 2*f0])
    ax.set_xticklabels([r"$-2f_0$", "0", r"$2f_0$"])
    ax.set_title(r"(3) $Z(f)$ = baseband + $\pm 2f_0$", fontsize=10)
    _apply_sol_graph_style(ax)
    # (4) LPF 후 baseband 복원
    ax = axes[1, 1]
    ax.plot([-B2-0.5, -B2, -B1, 0, B1, B2, B2+0.5],
            [0, 0, 0.5, 1, 0.5, 0, 0], "k-", lw=1.5)
    ax.annotate("", xy=(0, 1.3), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="b", lw=1.5))
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-9, 9); ax.set_ylim(-0.15, 1.5)
    ax.set_xticks([-B2, 0, B2])
    ax.set_xticklabels([r"$-B_2$", "0", r"$B_2$"])
    ax.set_title(r"(4) LPF 후: $\delta(f) + X(f) = 1 + x(t)$", fontsize=10)
    _apply_sol_graph_style(ax)
    fig.tight_layout()
    out = TEMP / "jindo2_sol_q6b_amseq.png"
    fig.savefig(out, dpi=180, bbox_inches="tight"); plt.close(fig)
    return out


def make_fig_q6b_message():
    """Q6β AM: 메시지 X(f) — 삼각형 스펙트럼 (BW = B2)."""
    fig, ax = plt.subplots(figsize=(5, 2.0))
    B1, B2 = 1, 2
    xs = [-B2, -B1, 0, B1, B2]
    ys = [0, 0.5, 1, 0.5, 0]
    # 좌측 사다리꼴
    ax.plot([-B2-0.5, -B2, -B1, 0], [0, 0, 0.5, 1], "k-", lw=1.5)
    # 우측 사다리꼴
    ax.plot([0, B1, B2, B2+0.5], [1, 0.5, 0, 0], "k-", lw=1.5)
    ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_xlim(-3, 3); ax.set_ylim(-0.15, 1.3)
    ax.set_xticks([-B2, -B1, 0, B1, B2])
    ax.set_xticklabels([r"$-B_2$", r"$-B_1$", "0", r"$B_1$", r"$B_2$"])
    ax.set_yticks([1])
    ax.text(0.95, 0.92, "X(f)", transform=ax.transAxes, ha="right", fontsize=10)
    ax.text(0.95, 0.05, "f", transform=ax.transAxes, ha="right", fontsize=9, style="italic")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.tight_layout()
    out = TEMP / "jindo2_fig_q6b_msg.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out


# =====================================================
# 2. 스타일 정의
# =====================================================

STYLES = getSampleStyleSheet()

S_HEADER = ParagraphStyle(
    "Header", parent=STYLES["Title"], fontName="MalgunBd",
    fontSize=14, alignment=0, spaceAfter=4, leading=18,
)
S_SUBHEADER = ParagraphStyle(
    "SubHeader", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=10, alignment=2, spaceAfter=6, textColor=HexColor("#444"),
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
S_SUB = ParagraphStyle(
    "Sub", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=11, leading=15, leftIndent=12, spaceAfter=2,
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
    fontSize=12, alignment=1, spaceAfter=6, textColor=HexColor("#666"),
)
# 하위문항 페이지: 우측 진행 표시 "(b) / 총 5문항"
S_PROGRESS = ParagraphStyle(
    "Progress", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=11, alignment=2, textColor=HexColor("#666"), leading=15,
)
# 하위문항 페이지: 본문 크게 (한 페이지에 하나뿐이라 강조)
S_SUB_LARGE = ParagraphStyle(
    "SubLarge", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=12, leading=17, leftIndent=12, spaceAfter=4,
)
# 의존성 hint: "이 문항은 (b) 결과를 참조"
S_DEPENDS = ParagraphStyle(
    "Depends", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=10, leading=14, leftIndent=12, spaceBefore=4, spaceAfter=2,
    textColor=HexColor("#a05000"), backColor=HexColor("#fff8e8"),
    borderPadding=4, borderWidth=0.3, borderColor=HexColor("#d4a76a"),
)
# 해설 step 제목: "Step N. ..."
S_SOL_STEP_TITLE = ParagraphStyle(
    "SolStepTitle", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=10, leading=14, leftIndent=18, spaceBefore=4, spaceAfter=1,
    textColor=HexColor("#005ba1"),
)
# 해설 step 본문 (detail 들여쓰기)
S_SOL_DETAIL = ParagraphStyle(
    "SolDetail", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=10, leading=14, leftIndent=28, spaceAfter=3,
    textColor=HexColor("#222"),
)
# 최종 답 강조 박스 (노랑)
S_SOL_FINAL = ParagraphStyle(
    "SolFinal", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=10.5, leading=15, leftIndent=18, spaceBefore=4, spaceAfter=4,
    textColor=HexColor("#a05000"), backColor=HexColor("#fff8e8"),
    borderPadding=6, borderWidth=0.5, borderColor=HexColor("#d4a76a"),
)
# 부분점수 분포 표시 "(P점)"
S_POINTS = ParagraphStyle(
    "Points", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=8.5, leading=11, alignment=2, textColor=HexColor("#0a7"),
)
# 해설지 p.1 step 공식 + 부호 함정 박스
S_FORMULA_TITLE = ParagraphStyle(
    "FormulaTitle", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=11, leading=15, spaceBefore=8, spaceAfter=3,
    textColor=HexColor("#003366"),
)
S_FORMULA = ParagraphStyle(
    "Formula", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=9.5, leading=13, leftIndent=14, spaceAfter=2,
)
S_TRAP = ParagraphStyle(
    "Trap", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=9, leading=12, leftIndent=14, spaceAfter=4,
    textColor=HexColor("#c0392b"),
)
S_SCORE = ParagraphStyle(
    "Score", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=9, alignment=2, textColor=HexColor("#0a7"),
)
S_SOL_LABEL = ParagraphStyle(
    "SolLabel", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=10, leading=13, textColor=HexColor("#005ba1"),
    leftIndent=12, spaceBefore=2, spaceAfter=1,
)
S_SOL_STEP = ParagraphStyle(
    "SolStep", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=9.5, leading=13, leftIndent=24, spaceAfter=1,
    textColor=HexColor("#222"),
)
S_KEY = ParagraphStyle(
    "Key", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=8.5, leading=11, leftIndent=12, spaceBefore=2, spaceAfter=8,
    textColor=HexColor("#a05000"), backColor=HexColor("#fff8e8"),
    borderPadding=3, borderWidth=0.3, borderColor=HexColor("#d4a76a"),
)


# =====================================================
# 3. 문항 데이터
# =====================================================

PROBLEMS_V1 = [
    # ---------------- [1] ----------------
    {
        "num": 1, "time": "20~22분", "total": 65,
        "title": "Fourier Series & 선스펙트럼 & 평균전력",
        "intro": (
            "주기신호 <b>z(t) = −5 + 4 cos(2πt + π/4) + 6 cos(6πt − π/4) "
            "− 8 cos(8πt + π/2)</b> 에 대해 다음 물음에 답하라."
        ),
        "subs": [
            ("(a)", 18,
             "Complex exponential FS 계수 c<sub>k</sub><sup>z</sup> 를 모든 k에 대해 구하라. "
             "[k별 분리, 과정 기재]"),
            ("(b)", 15,
             "Two-sided line spectrum (magnitude & phase) 를 ω에 대해 그려라. "
             "[phase는 −π ≤ θ &lt; π]"),
            ("(c)", 12, "시간영역에서 평균전력 P 를 구하라. [구간별 적분식 기재]"),
            ("(d)", 12,
             "주파수영역(Parseval)에서 평균전력 P 를 구하라. [각 c<sub>k</sub>별 합산식]"),
            ("(e)", 8, "DC ~ 2차 고조파까지의 부분 평균전력 P<sub>0→2</sub> 를 구하라."),
        ],
        "sol_images": {"(b)": "jindo2_sol_q1_b_linespectrum.png"},
        "solution": [
            ("(a)", [
                {"step": "변환 공식", "points": 3,
                 "detail": "cos(at+θ) = ½ e<sup>jθ</sup>e<sup>jat</sup> + ½ e<sup>−jθ</sup>e<sup>−jat</sup> 으로 분해. "
                           "c<sub>+k</sub> = ½ e<sup>+jθ</sup>, c<sub>−k</sub> = ½ e<sup>−jθ</sup>."},
                {"step": "기본 주파수 결정", "points": 2,
                 "detail": "ω<sub>0</sub> = 2π → T = 1. k = (해당 cos의 ω) / ω<sub>0</sub>."},
                {"step": "DC 성분 (k=0)", "points": 2,
                 "detail": "z(t)에서 상수항 −5 = c<sub>0</sub>. ∴ <b>c<sub>0</sub> = −5</b>."},
                {"step": "k=±1 (2πt 항)", "points": 3,
                 "detail": "4 cos(2πt + π/4) → c<sub>+1</sub> = ½·4·e<sup>+jπ/4</sup> = 2e<sup>+jπ/4</sup>, "
                           "c<sub>−1</sub> = 2e<sup>−jπ/4</sup>."},
                {"step": "k=±3 (6πt 항)", "points": 3,
                 "detail": "6 cos(6πt − π/4) → c<sub>+3</sub> = 3e<sup>−jπ/4</sup>, "
                           "c<sub>−3</sub> = 3e<sup>+jπ/4</sup>. (θ 부호 주의)"},
                {"step": "k=±4 (8πt 항, 부호 음수)", "points": 4,
                 "detail": "−8 cos(8πt + π/2) → c<sub>+4</sub> = ½·(−8)·e<sup>+jπ/2</sup> = −4j, "
                           "c<sub>−4</sub> = +4j. 진폭 부호 음수 = phase에 ±π 추가."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>c<sub>0</sub>=−5, c<sub>±1</sub>=2e<sup>±jπ/4</sup>, "
                           "c<sub>±3</sub>=3e<sup>∓jπ/4</sup>, c<sub>±4</sub>=∓4j.</b> 그 외 k 모두 0."},
            ]),
            ("(b)", [
                {"step": "각 |c<sub>k</sub>| 추출", "points": 4,
                 "detail": "|c<sub>0</sub>|=5, |c<sub>±1</sub>|=2, |c<sub>±3</sub>|=3, |c<sub>±4</sub>|=4."},
                {"step": "각 ∠c<sub>k</sub> 추출", "points": 5,
                 "detail": "∠c<sub>0</sub>=π (음수의 phase), ∠c<sub>±1</sub>=±π/4, "
                           "∠c<sub>±3</sub>=∓π/4 (부호 반전), ∠c<sub>±4</sub>=∓π/2."},
                {"step": "Phase 범위 확인", "points": 2,
                 "detail": "모든 phase ∈ [−π, π) 또는 [−π, π] 범위 내. OK."},
                {"step": "Stem plot 작성", "points": 3,
                 "detail": "가로축 ω, 7개 위치 (0, ±2π, ±6π, ±8π)에 magnitude stem + phase stem."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>위 두 stem plot 참조 — magnitude (위) + phase (아래)</b>"},
            ]),
            ("(c)", [
                {"step": "평균전력 정의", "points": 2,
                 "detail": "P = (1/T) ∫<sub>T</sub> |z(t)|² dt."},
                {"step": "cos 직교성 활용", "points": 4,
                 "detail": "서로 다른 ω의 cos·cos 평균 = 0 (cross-term 소거). 같은 ω cos²의 평균 = ½."},
                {"step": "각 항 기여 합산", "points": 5,
                 "detail": "DC²: (−5)² = 25. cos항: ½(4² + 6² + 8²) = ½(16+36+64) = 58."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>P = 25 + 58 = 83</b>."},
            ]),
            ("(d)", [
                {"step": "Parseval 정리", "points": 3,
                 "detail": "P = Σ<sub>k</sub> |c<sub>k</sub>|². k=0과 k≠0 분리."},
                {"step": "k별 |c|² 합산", "points": 4,
                 "detail": "|c<sub>0</sub>|² + 2(|c<sub>±1</sub>|² + |c<sub>±3</sub>|² + |c<sub>±4</sub>|²) = 25 + 2(4+9+16)."},
                {"step": "수치 계산", "points": 4,
                 "detail": "= 25 + 2·29 = 25 + 58 = 83."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>P = 83</b> — 시간영역 (c) 결과와 정확히 일치 ✓ (Parseval 검증)."},
            ]),
            ("(e)", [
                {"step": "범위 식별", "points": 2,
                 "detail": "DC ~ 2차 고조파 = k ∈ {0, ±1, ±2}."},
                {"step": "각 |c|² 확인", "points": 3,
                 "detail": "c<sub>0</sub>=−5 (포함), c<sub>±1</sub>=2e<sup>±jπ/4</sup> (포함), c<sub>±2</sub>=0 (z(t)에 2ω<sub>0</sub>항 없음)."},
                {"step": "수치 합산", "points": 2,
                 "detail": "P<sub>0→2</sub> = 5² + 2·2² + 0 = 25 + 8 = 33."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>P<sub>0→2</sub> = 33</b> (전체 83의 약 40%)."},
            ]),
        ],
        "key": "변환공식 부호 / cos 직교성 / Parseval k=0 단일·k≠0 두 배 합산 / phase는 [−π, π).",
    },
    # ---------------- [2] ----------------
    {
        "num": 2, "time": "18~20분", "total": 55,
        "title": "LTI 주파수응답 + 혼합 입력 응답 (FT convolution property)",
        "intro": (
            "LTI 시스템이 미분방정식 <b>d²y/dt² + 3 dy/dt + 2 y(t) = "
            "dx/dt + 3 x(t)</b> 로 주어진다."
        ),
        "subs": [
            ("(a)", 10,
             "주파수응답 H(ω), 크기 |H(ω)|, 위상 ∠H(ω) 를 구하라."),
            ("(b)", 12,
             "입력 x<sub>1</sub>(t) = 1 + 2 cos t + 4 cos 3t 에 대한 출력 "
             "y<sub>1</sub>(t) 를 cos의 합으로 구하라. [FT convolution property]"),
            ("(c)", 15,
             "<b>혼합 입력</b> x<sub>2</sub>(t) = 4 + 8 cos(t + π/4) "
             "+ 10 cos(3t − π/4) + e<sup>−t/2</sup> u(t) 에 대한 출력 y<sub>2</sub>(t) 를 구하라. "
             "[주기·비주기 분리 처리]"),
            ("(d)", 18,
             "입력이 종합과제3 [2]의 square wave (T = 2π, 진폭 ±V=±1) 일 때 "
             "DC ~ 3차 고조파까지 출력 y<sup>s</sup>(t) 와 그 평균전력을 구하라."),
        ],
        "solution": [
            ("(a)", [
                {"step": "ODE → 양변 FT 적용", "points": 2,
                 "detail": "d/dt → jω. d²/dt² → (jω)². (jω)² Y + 3jω Y + 2Y = jω X + 3X."},
                {"step": "H(ω) 정리", "points": 3,
                 "detail": "H(ω) = Y/X = (jω + 3) / ((jω)² + 3jω + 2) = (jω + 3) / ((jω+1)(jω+2))."},
                {"step": "|H(ω)| 계산", "points": 2,
                 "detail": "|H(ω)| = √(ω²+9) / [√(ω²+1)·√(ω²+4)]."},
                {"step": "∠H(ω) 계산", "points": 2,
                 "detail": "∠H(ω) = arctan(ω/3) − arctan(ω/1) − arctan(ω/2)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>H(0) = 3/2, |H(ω)|·∠H(ω) 위 식.</b>"},
            ]),
            ("(b)", [
                {"step": "DC 성분 통과", "points": 2,
                 "detail": "1 = cos(0·t), H(0)=3/2 → 출력 DC = 1·3/2 = 3/2."},
                {"step": "cos t (ω=1) 통과", "points": 4,
                 "detail": "|H(1)| = √10/(√2·√5) = 1, ∠H(1) = arctan(1/3) − π/4 − arctan(0.5) ≈ −0.46 rad."},
                {"step": "cos 3t (ω=3) 통과", "points": 4,
                 "detail": "|H(3)| = √18/(√10·√13) = 3√2/√130 ≈ 0.372, "
                           "∠H(3) = arctan(1) − arctan(3) − arctan(1.5) ≈ −1.39 rad."},
                {"step": "최종 답", "points": 2, "highlight": True,
                 "detail": "<b>y<sub>1</sub>(t) = 3/2 + 2·1·cos(t + ∠H(1)) + 4·0.372·cos(3t + ∠H(3))</b> "
                           "= 1.5 + 2 cos(t − 0.46) + 1.49 cos(3t − 1.39)."},
            ]),
            ("(c)", [
                {"step": "선형성으로 분리", "points": 3,
                 "detail": "x<sub>2</sub>(t) = x<sub>peri</sub>(t) + e<sup>−t/2</sup>u(t). 각각 처리 후 선형 결합."},
                {"step": "주기 부분 (4 + cos항)", "points": 4,
                 "detail": "y<sub>peri</sub>(t) = 4·H(0) + 8|H(1)|cos(t+π/4+∠H(1)) + 10|H(3)|cos(3t−π/4+∠H(3))."},
                {"step": "비주기 부분 FT", "points": 4,
                 "detail": "X<sub>aperi</sub>(ω) = 1/(jω+½). Y<sub>aperi</sub>(ω) = H(ω)·X<sub>aperi</sub>(ω) "
                           "= (jω+3) / [(jω+1)(jω+2)(jω+½)]."},
                {"step": "PFE 부분분수 분해", "points": 3,
                 "detail": "Y<sub>aperi</sub>(ω) = A/(jω+½) + B/(jω+1) + C/(jω+2) 형태. 잔류공식으로 A, B, C 결정."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>y<sub>2</sub>(t) = y<sub>peri</sub>(t) + (A e<sup>−t/2</sup> + B e<sup>−t</sup> + C e<sup>−2t</sup>) u(t)</b>"},
            ]),
            ("(d)", [
                {"step": "Square wave FS 계수", "points": 4,
                 "detail": "T = 2π, ±1, ω<sub>0</sub>=1. c<sub>k</sub> = 2/(jπk) (odd k), else 0. "
                           "|c<sub>k</sub>| = 2/(π|k|), ∠c<sub>k</sub> = ∓π/2."},
                {"step": "출력 FS 계수", "points": 4,
                 "detail": "c<sub>k</sub><sup>y</sup> = c<sub>k</sub>·H(kω<sub>0</sub>) = c<sub>k</sub>·H(k)."},
                {"step": "DC~3차까지 (k=±1, ±3만)", "points": 4,
                 "detail": "k=0: c<sub>0</sub>=0 (square wave DC=0). k=±1, ±3 만 살아남음. "
                           "y<sup>s</sup>(t) = 2|c<sub>1</sub>H(1)|cos(t + ∠c<sub>1</sub> + ∠H(1)) "
                           "+ 2|c<sub>3</sub>H(3)|cos(3t + ∠c<sub>3</sub> + ∠H(3))."},
                {"step": "평균전력 (Parseval)", "points": 5,
                 "detail": "P<sub>y</sub> = 2(|c<sub>1</sub>H(1)|² + |c<sub>3</sub>H(3)|²) "
                           "= 2[(2/π·1)² + (2/(3π)·0.372)²] = 2[0.405 + 0.0062] ≈ 0.823."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>y<sup>s</sup>(t) 위 cos 합 + P<sub>y</sub> ≈ 0.823.</b>"},
            ]),
        ],
        "key": "주기는 freq-domain 대입 (cos별 |H|·∠H), 비주기는 X·H 곱 후 PFE → 역FT. Square wave는 odd k만.",
    },
    # ---------------- [3] ----------------
    {
        "num": 3, "time": "18분", "total": 50,
        "title": "FT 성질 + Bandwidth + 비주기 신호 Energy (Parseval)",
        "intro": (
            "그림 [Fig. Q3] 의 X(f), Y(f) 가 주어진다. "
            "X(f) = rect(f/20) (진폭 2), Y(f) = rect((f−20)/20) + rect((f+20)/20) (진폭 1)."
        ),
        "image": "jindo2_fig_q3_xy.png",
        "subs": [
            ("(a)", 8,
             "신호 x(3t) + y(2t) 의 스펙트럼을 그리고 bandwidth 를 구하라. [scaling]"),
            ("(b)", 10,
             "x(2t) ∗ y(t) 의 스펙트럼을 그리고 BW 를 구하라. [FT conv property → 곱]"),
            ("(c)", 10,
             "x(t)·y(t) 의 스펙트럼을 그리고 BW 를 구하라. [time-product → freq-conv]"),
            ("(d)", 10,
             "y<sub>s</sub>(t) = y(t − 1/60) 의 magnitude 와 phase 스펙트럼을 그려라. [time-shift]"),
            ("(e)", 12,
             "x(t), y(t) 의 에너지 E<sub>x</sub>, E<sub>y</sub> 를 Parseval 로 구하라. "
             "[E = ∫ |X(f)|² df, 주기 평균전력과 구분]"),
        ],
        "sol_images": {
            "(a)": "jindo2_sol_q3_a_scaling.png",
            "(b)": "jindo2_sol_q3_b_conv.png",
            "(c)": "jindo2_sol_q3_c_product.png",
        },
        "solution": [
            ("(a)", [
                {"step": "Scaling property", "points": 2,
                 "detail": "x(at) ↔ (1/|a|) X(f/a). |a|>1이면 진폭 1/|a|, 가로 |a|배."},
                {"step": "x(3t) 변환", "points": 2,
                 "detail": "a=3, X(f)는 rect(f/20) 진폭 2 → x(3t)의 스펙트럼: 진폭 2/3, |f| ≤ 30."},
                {"step": "y(2t) 변환", "points": 2,
                 "detail": "a=2, Y(f)는 ±20에 rect ampl 1 → y(2t): 진폭 1/2, |f| ∈ [20, 60]."},
                {"step": "주파수 겹침 확인", "points": 1,
                 "detail": "x(3t) BW=30, y(2t)는 |f|∈[20,60]. 겹침 영역 [20, 30] 있음 — 합산은 더하기."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>전체 BW = 60</b> (y(2t)의 외곽). 위 그래프 참조."},
            ]),
            ("(b)", [
                {"step": "x(2t) FT", "points": 2,
                 "detail": "x(2t) ↔ X(f/2)/2 = rect(f/40)·1 = 진폭 1, |f| ≤ 20."},
                {"step": "Conv property: time conv → freq product", "points": 3,
                 "detail": "FT{x(2t) ∗ y(t)} = X(f/2)/2 · Y(f). 두 spectrum 곱."},
                {"step": "겹침 영역 식별", "points": 3,
                 "detail": "X(f/2) 비영: |f|≤20. Y(f) 비영: |f|∈[10,30]. 교집합 = |f|∈[10, 20]."},
                {"step": "결과 진폭·BW", "points": 1,
                 "detail": "교집합에서 진폭 = 1·1 = 1. BW = 20 (±10에서 ±20)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>스펙트럼: |f|∈[10,20]에 rect 진폭 1, BW = 20.</b> 위 그래프 참조."},
            ]),
            ("(c)", [
                {"step": "Product property: time product → freq conv", "points": 3,
                 "detail": "FT{x(t)·y(t)} = X(f) ∗ Y(f) (주파수영역 convolution)."},
                {"step": "BW 합산 규칙", "points": 3,
                 "detail": "Conv 결과 BW = BW<sub>x</sub> + BW<sub>y</sub>. X는 BW=10, Y는 BW=30 (±10~±30 외곽). "
                           "∴ BW = 10 + 30 = 40."},
                {"step": "결과 형태", "points": 3,
                 "detail": "rect ∗ rect = 삼각형 또는 사다리꼴. X·Y의 conv는 [−40, 40] 범위에서 사다리꼴 형상."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>BW = 40, 결과 = 사다리꼴 형태 스펙트럼.</b> 위 그래프 참조."},
            ]),
            ("(d)", [
                {"step": "Time-shift property", "points": 3,
                 "detail": "y(t−t<sub>0</sub>) ↔ Y(f) e<sup>−j 2π f t<sub>0</sub></sup>. magnitude 불변, phase만 변화."},
                {"step": "|Y<sub>s</sub>(f)| 계산", "points": 2,
                 "detail": "|Y<sub>s</sub>(f)| = |Y(f) · e<sup>−j 2π f /60</sup>| = |Y(f)|. 변화 없음."},
                {"step": "∠Y<sub>s</sub>(f) 계산", "points": 4,
                 "detail": "∠Y<sub>s</sub>(f) = ∠Y(f) + ∠e<sup>−j 2π f /60</sup> "
                           "= 0 (Y는 실수) − 2π f /60 = <b>−π f /30</b> (선형 phase)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>|Y<sub>s</sub>(f)| = |Y(f)| (변화 없음). ∠Y<sub>s</sub>(f) = −π f /30.</b>"},
            ]),
            ("(e)", [
                {"step": "Parseval 정리 (비주기)", "points": 3,
                 "detail": "E = ∫ |X(f)|² df. 주기 신호 평균전력과 구분 — 비주기 energy."},
                {"step": "E<sub>x</sub> 계산", "points": 3,
                 "detail": "X(f) = rect(f/20)·2, |X(f)|² = 4 (|f|≤10). E<sub>x</sub> = 4·(10−(−10)) = <b>80</b>."},
                {"step": "E<sub>y</sub> 계산", "points": 3,
                 "detail": "Y(f)는 ±20에 rect ampl 1, 각 rect 폭 20. |Y(f)|² = 1, 총 폭 40. E<sub>y</sub> = 1·40 = <b>40</b>."},
                {"step": "단위·차원 확인", "points": 2,
                 "detail": "Energy 단위는 (진폭)²·Hz. 주기 평균전력과 다름 (T 분모 없음)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>E<sub>x</sub> = 80, E<sub>y</sub> = 40.</b>"},
            ]),
        ],
        "key": "scaling: 진폭 1/|a|·BW |a|배 / conv↔product: BW=BW₁+BW₂ / shift: phase만 선형 / 비주기 E = ∫|X|²df.",
    },
    # ---------------- [4] ----------------
    {
        "num": 4, "time": "15분", "total": 40,
        "title": "샘플링·재구성·Anti-aliasing (4 케이스 + x²(t))",
        "intro": (
            "[Fig. Q4] X(f) = rect(f/40) 즉 |f| ≤ 20 Hz 에서 1. "
            "이상적 LPF H<sub>LPF</sub>(f) = rect(f/f<sub>s</sub>) 로 재구성. "
            "f<sub>s</sub> 는 샘플링 주파수."
        ),
        "image": "jindo2_fig_q4_xf.png",
        "subs": [
            ("(a)", 6, "완전 재구성 최소 샘플링 주파수 f<sub>s,min</sub> 을 구하라."),
            ("(b)", 8,
             "f<sub>s</sub> = 80 Hz (over-sampling) 일 때 임펄스-샘플신호 X̃(f) 와 "
             "재구성 X̂(f) 를 그려라."),
            ("(c)", 8,
             "f<sub>s</sub> = 40 Hz (Nyquist, critical) 일 때 X̃(f), X̂(f) 를 그려라."),
            ("(d)", 8,
             "f<sub>s</sub> = 20 Hz (under-sampling) 일 때 X̃(f), X̂(f) 를 그려라. "
             "<b>aliasing 영역 표시.</b>"),
            ("(e)", 10,
             "y(t) = x²(t) 의 완전 재구성 f<sub>s,min</sub> 과, f<sub>s</sub> = 60 Hz 일 때 "
             "Ỹ(f), Ŷ(f) 를 그려라. [x² → BW 2배]"),
        ],
        "sol_images": {
            "(b)": "jindo2_sol_q4_b_oversampling.png",
            "(d)": "jindo2_sol_q4_d_aliasing.png",
            "(e)": "jindo2_sol_q4_e_xsquared.png",
        },
        "solution": [
            ("(a)", [
                {"step": "Bandwidth 식별", "points": 2,
                 "detail": "X(f) = rect(f/40) → 비영 영역 |f| ≤ 20 Hz. 즉 BW = 20 Hz."},
                {"step": "Nyquist 정리", "points": 2,
                 "detail": "완전 재구성 조건: f<sub>s</sub> ≥ 2B (Nyquist rate)."},
                {"step": "최종 답", "points": 2, "highlight": True,
                 "detail": "<b>f<sub>s,min</sub> = 2·20 = 40 Hz.</b>"},
            ]),
            ("(b)", [
                {"step": "Aliasing 판정", "points": 2,
                 "detail": "f<sub>s</sub>=80 ≥ 2B=40 → over-sampling, aliasing 없음."},
                {"step": "X̃(f) 작성", "points": 3,
                 "detail": "X̃(f) = f<sub>s</sub> Σ<sub>n</sub> X(f − n f<sub>s</sub>) — ±80, ±160 ... 간격 복제. 진폭 80배."},
                {"step": "X̂(f) 복원", "points": 2,
                 "detail": "LPF rect(f/f<sub>s</sub>) cut-off 40 → 중심 복제본만 통과. 진폭 정규화 → X̂(f) = X(f) (완전 복원)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>위 그래프 — 위: X̃(f) ±80 복제, 아래: X̂(f) = X(f).</b>"},
            ]),
            ("(c)", [
                {"step": "Critical 판정", "points": 2,
                 "detail": "f<sub>s</sub>=40 = 2B → Nyquist rate 정확히 일치 (aliasing 직전 경계)."},
                {"step": "X̃(f) 구조", "points": 3,
                 "detail": "복제 사본이 ±20 경계에서 정확히 맞닿음 (overlap 0). 이론적 완전 재구성 가능."},
                {"step": "X̂(f) 복원", "points": 2,
                 "detail": "LPF cut-off 20 → X̂(f) = X(f) (이론적, 실제 LPF는 sharp transition 필요)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>X̃(f) 복제가 ±20에서 맞닿음, X̂(f) = X(f) (이론적 완전 재구성).</b>"},
            ]),
            ("(d)", [
                {"step": "Aliasing 판정", "points": 2,
                 "detail": "f<sub>s</sub>=20 &lt; 2B=40 → under-sampling, aliasing 발생."},
                {"step": "X̃(f) 겹침 영역", "points": 3,
                 "detail": "복제 사본 ±20 간격. 원본 |f|≤20, 사본 |f∓20|≤20. 겹침 영역 |f|&lt;10에서 진폭 2배."},
                {"step": "X̂(f) 왜곡", "points": 2,
                 "detail": "LPF cut-off 10 → 겹친 (folded) 스펙트럼만 통과. X̂(f) ≠ X(f) (정보 손실)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>위 그래프 — aliasing 영역 빨강 표시. X̂(f) 왜곡됨.</b>"},
            ]),
            ("(e)", [
                {"step": "y(t) = x²(t) → Y(f) = X ∗ X", "points": 3,
                 "detail": "Time product ↔ freq conv. Y(f) = X(f) ∗ X(f) = 삼각형 (BW 2배)."},
                {"step": "BW<sub>y</sub> 계산", "points": 2,
                 "detail": "BW<sub>x</sub>=20, BW<sub>y</sub> = 2·20 = 40 Hz."},
                {"step": "f<sub>s,min</sub> 계산", "points": 2,
                 "detail": "Nyquist: f<sub>s,min</sub> = 2·BW<sub>y</sub> = 2·40 = <b>80 Hz</b>."},
                {"step": "f<sub>s</sub>=60 일 때 Ỹ(f)", "points": 2,
                 "detail": "60 &lt; 80 → aliasing. ±60 복제, |f|&lt;20 영역에서 겹침."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>f<sub>s,min</sub> = 80 Hz. fs=60일 때 aliasing 발생.</b> 위 그래프 참조."},
            ]),
        ],
        "key": "Nyquist f<sub>s</sub>≥2B / 복제 주기 f<sub>s</sub> / x² → BW 2배 / anti-aliasing cut-off = f<sub>s</sub>/2.",
    },
    # ---------------- [5] ----------------
    {
        "num": 5, "time": "15분", "total": 40,
        "title": "Laplace + ROC + PFE + Pole-Zero",
        "intro": "Laplace 변환과 역변환을 사용하여 다음 물음에 답하라.",
        "subs": [
            ("(a)", 10,
             "x(t) = e<sup>−t</sup> u(t) − e<sup>−3t</sup> u(t) 의 X(s) 와 "
             "ROC (Region of Convergence) 를 구하라."),
            ("(b)", 8,
             "H(s) = (4s + 20) / (s² + 6s + 25) 의 pole 과 zero 를 구하고 "
             "s-plane 에 도시하라."),
            ("(c)", 12,
             "H(s) 의 inverse Laplace transform 을 "
             "A e<sup>−αt</sup> cos(ω<sub>0</sub>t + θ) u(t) 형태로 구하라."),
            ("(d)", 10,
             "y(t) = x(t) − x(t − t<sub>0</sub>) 의 Y(s) 를 X(s) 로 표현하라. [time-shift]"),
        ],
        "sol_images": {"(b)": "jindo2_sol_q5_b_polezero.png"},
        "solution": [
            ("(a)", [
                {"step": "기본 LT 공식", "points": 2,
                 "detail": "ℒ{e<sup>−at</sup>u(t)} = 1/(s+a), ROC: Re(s) &gt; −a."},
                {"step": "각 항 LT", "points": 2,
                 "detail": "ℒ{e<sup>−t</sup>u(t)} = 1/(s+1), ROC: Re(s)&gt;−1. "
                           "ℒ{e<sup>−3t</sup>u(t)} = 1/(s+3), ROC: Re(s)&gt;−3."},
                {"step": "차 (linearity)", "points": 3,
                 "detail": "X(s) = 1/(s+1) − 1/(s+3) = [(s+3) − (s+1)] / [(s+1)(s+3)] "
                           "= <b>2/[(s+1)(s+3)]</b>."},
                {"step": "ROC 결정", "points": 2,
                 "detail": "두 ROC 교집합 = Re(s) &gt; max(−1, −3) = Re(s) &gt; −1 (오른쪽 반평면, pole 우측)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>X(s) = 2/[(s+1)(s+3)], ROC: Re(s) &gt; −1.</b>"},
            ]),
            ("(b)", [
                {"step": "Zero 계산", "points": 2,
                 "detail": "분자 = 0: 4s + 20 = 0 → <b>s = −5</b> (실수, 단순 zero)."},
                {"step": "Pole 계산", "points": 4,
                 "detail": "분모 = 0: s² + 6s + 25 = 0. 판별식 = 36 − 100 = −64 &lt; 0. "
                           "s = (−6 ± √(−64))/2 = (−6 ± j8)/2 = <b>−3 ± j4</b> (복소공액 pole pair)."},
                {"step": "s-plane 도시", "points": 2,
                 "detail": "Zero 'o' at (−5, 0), pole 'x' at (−3, +4)와 (−3, −4). "
                           "모든 pole이 좌반평면 → 안정 시스템."},
                {"step": "최종 답", "points": 0, "highlight": True,
                 "detail": "<b>Zero: s=−5. Poles: s=−3±j4 (안정).</b> 위 그래프 참조."},
            ]),
            ("(c)", [
                {"step": "분모 완성형 변환", "points": 2,
                 "detail": "s² + 6s + 25 = (s+3)² + 16 = (s+3)² + 4². "
                           "표준형: ℒ⁻¹{(s+a)/[(s+a)²+ω²]} = e<sup>−at</sup>cos(ωt)·u(t), "
                           "ℒ⁻¹{ω/[(s+a)²+ω²]} = e<sup>−at</sup>sin(ωt)·u(t). a=3, ω=4."},
                {"step": "분자 분해", "points": 3,
                 "detail": "분자 4s+20 = 4(s+3) + 8 = 4·(s+3) + 2·4. "
                           "→ H(s) = 4·(s+3)/[(s+3)²+16] + 2·4/[(s+3)²+16]."},
                {"step": "역변환 (cos, sin 분리)", "points": 3,
                 "detail": "h(t) = 4 e<sup>−3t</sup>cos(4t)·u(t) + 2 e<sup>−3t</sup>sin(4t)·u(t)."},
                {"step": "R cos(ωt + θ) 합성", "points": 3,
                 "detail": "A cos + B sin = R cos(·+θ), R = √(A² + B²) = √(16 + 4) = √20 = 2√5. "
                           "θ = −arctan(B/A) = −arctan(2/4) = −arctan(0.5) ≈ −0.464 rad."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>h(t) = 2√5 · e<sup>−3t</sup> · cos(4t − arctan(½)) · u(t).</b>"},
            ]),
            ("(d)", [
                {"step": "Time-shift property", "points": 3,
                 "detail": "x(t − t<sub>0</sub>) u(t − t<sub>0</sub>) ↔ e<sup>−s t<sub>0</sub></sup> X(s) "
                           "(u(t−t<sub>0</sub>) 가 있을 때만 성립)."},
                {"step": "Linearity 적용", "points": 3,
                 "detail": "y(t) = x(t) − x(t − t<sub>0</sub>) → Y(s) = X(s) − e<sup>−s t<sub>0</sub></sup> X(s)."},
                {"step": "공통 X(s) 인수", "points": 3,
                 "detail": "Y(s) = X(s) (1 − e<sup>−s t<sub>0</sub></sup>)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>Y(s) = X(s) (1 − e<sup>−s t<sub>0</sub></sup>). ROC = X(s)의 ROC.</b>"},
            ]),
        ],
        "key": "ROC strip 명시 / conjugate pole → (s+a)²+ω² 완성형 → cos·sin 분리 → R cos(·+θ) / time-shift → e<sup>−st₀</sup>.",
    },
    # ---------------- [6-α] 부록 ----------------
    {
        "num": "6α", "time": "12분", "total": 30,
        "title": "RLC 직렬회로 frequency response (phasor approach) — 부록",
        "intro": (
            "[Fig. Q6α] 그림의 RLC 직렬회로: R = 3 kΩ, C = 100 nF, L = 500 mH. "
            "L 양단 전압을 출력 y(t), 입력은 x(t)."
        ),
        "image": "jindo2_fig_q6a_rlc.png",
        "subs": [
            ("(a)", 10,
             "Phasor 접근으로 H(ω) = Y(ω)/X(ω) 를 유도하라."),
            ("(b)", 12,
             "x(t) = 5 + 1000 cos(10t) + 25 cos(2000t) + √37 cos(5000t) 일 때 y(t) 를 구하라. "
             "[덧셈에서 크기 100배 이상 차이는 무시]"),
            ("(c)", 8,
             "RLC impedance Z<sub>R</sub>, Z<sub>C</sub>, Z<sub>L</sub> 로 다시 풀이하라."),
        ],
        "solution": [
            ("(a)", [
                {"step": "Impedance 정의", "points": 2,
                 "detail": "Z<sub>R</sub> = R = 3·10³ Ω, "
                           "Z<sub>C</sub> = 1/(jωC) = 1/(jω·10<sup>−7</sup>), "
                           "Z<sub>L</sub> = jωL = jω·0.5."},
                {"step": "분압 공식 (L 양단)", "points": 3,
                 "detail": "H(ω) = Z<sub>L</sub> / (Z<sub>R</sub> + Z<sub>C</sub> + Z<sub>L</sub>) "
                           "= jω·0.5 / [3000 + 1/(jω·10<sup>−7</sup>) + jω·0.5]."},
                {"step": "분자·분모 ×jω 정리", "points": 3,
                 "detail": "= (jω)²·0.5 / [3000·jω + 1/10<sup>−7</sup> + (jω)²·0.5] "
                           "= −0.5ω² / [j3000ω + 10<sup>7</sup> − 0.5ω²]."},
                {"step": "최종 답", "points": 2, "highlight": True,
                 "detail": "<b>H(ω) = −0.5ω² / (10<sup>7</sup> − 0.5ω² + j3000ω).</b>"},
            ]),
            ("(b)", [
                {"step": "공진 주파수", "points": 2,
                 "detail": "ω<sub>0</sub> = 1/√(LC) = 1/√(0.5·10<sup>−7</sup>) = √(2·10<sup>7</sup>) ≈ 4472 rad/s."},
                {"step": "ω=0 (DC, 5)", "points": 2,
                 "detail": "H(0) = 0 (L은 DC 차단) → DC 성분 5는 출력 0."},
                {"step": "ω=10", "points": 2,
                 "detail": "|H(10)| ≈ 0.5·100/10<sup>7</sup> ≈ 5·10<sup>−6</sup>. "
                           "1000·5·10<sup>−6</sup> = 0.005 → 다른 항 대비 100배 이상 작음 → <b>무시</b>."},
                {"step": "ω=2000", "points": 2,
                 "detail": "분모: 10<sup>7</sup> − 0.5·4·10<sup>6</sup> + j6·10<sup>6</sup> = 8·10<sup>6</sup> + j6·10<sup>6</sup>. "
                           "|H(2000)| = 0.5·4·10<sup>6</sup>/10<sup>7</sup> ≈ 0.2, ∠H ≈ π − arctan(6/8)."},
                {"step": "ω=5000 (공진 근처)", "points": 3,
                 "detail": "분모: 10<sup>7</sup> − 0.5·25·10<sup>6</sup> + j15·10<sup>6</sup> "
                           "= −2.5·10<sup>6</sup> + j15·10<sup>6</sup>. "
                           "|H(5000)| = 12.5·10<sup>6</sup>/√(2.5² + 15²)·10<sup>6</sup> ≈ 0.82 (최대)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>y(t) ≈ |H(5000)|·√37·cos(5000t + ∠H(5000)) + |H(2000)|·25·cos(2000t + ∠H(2000)).</b> "
                           "(DC, ω=10 무시)."},
            ]),
            ("(c)", [
                {"step": "Impedance 형식 분압", "points": 3,
                 "detail": "(a)와 동일 — Z<sub>R</sub>, Z<sub>C</sub>, Z<sub>L</sub> 그대로 두고 검산."},
                {"step": "결과 일치 확인", "points": 4,
                 "detail": "H(ω) = jωL / (R + 1/(jωC) + jωL). Phasor 결과와 동치."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>(a)와 동일.</b> Impedance 표기는 phasor 분압의 추상화."},
            ]),
        ],
        "key": "Phasor: Z_R=R, Z_C=1/(jωC), Z_L=jωL / 공진 ω₀=1/√(LC) / L 양단 H = Z_L/Σ / 크기 100배 이상 차이 무시.",
    },
    # ---------------- [6-β] 부록 ----------------
    {
        "num": "6β", "time": "15분", "total": 35,
        "title": "AM 변조·복조 (modulation + LPF/HPF chain) — 부록",
        "intro": (
            "[Fig. Q6β] 메시지 신호 x(t) 의 스펙트럼 X(f) 가 삼각형 (BW = B₂) 으로 주어진다. "
            "반송파 c(t) = 2 cos(2π f<sub>0</sub> t), f<sub>0</sub> &gt; B₂."
        ),
        "image": "jindo2_fig_q6b_msg.png",
        # chain 의존성 — 하위문항 페이지에 hint로 표시
        "depends": {
            "(c)": "(b) 의 X<sub>c</sub>(f) 결과를 사용",
            "(d)": "(c) 의 Z(f) 결과에 LPF 적용",
        },
        "subs": [
            ("(a)", 8, "C(f) 의 스펙트럼 표현을 구하고 도시하라."),
            ("(b)", 10,
             "x<sub>c</sub>(t) = [1 + x(t)] · 2 cos(2π f<sub>0</sub> t) 의 "
             "X<sub>c</sub>(f) 를 X(f) 로 표현하고 도시하라."),
            ("(c)", 8,
             "z(t) = x<sub>c</sub>(t) · cos(2π f<sub>0</sub> t) 의 Z(f) 를 도시하라. [복조 1단계]"),
            ("(d)", 9,
             "z(t) 에 LPF H<sub>LP</sub>(f) = rect(f/(2 f<sub>0</sub>)) 적용. "
             "[1 + x(t)] 의 baseband 스펙트럼을 도시하라."),
        ],
        "sol_images": {"(a)": "jindo2_sol_q6b_amseq.png"},
        "solution": [
            ("(a)", [
                {"step": "cos의 FT", "points": 3,
                 "detail": "FT{cos(2π f<sub>0</sub> t)} = ½[δ(f − f<sub>0</sub>) + δ(f + f<sub>0</sub>)]."},
                {"step": "C(f) = FT{2 cos(...)}", "points": 3,
                 "detail": "C(f) = 2 · ½[δ(f − f<sub>0</sub>) + δ(f + f<sub>0</sub>)] "
                           "= δ(f − f<sub>0</sub>) + δ(f + f<sub>0</sub>)."},
                {"step": "스펙트럼 도시", "points": 1,
                 "detail": "±f<sub>0</sub> 위치에 단위 진폭 임펄스 2개."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>C(f) = δ(f − f<sub>0</sub>) + δ(f + f<sub>0</sub>).</b> "
                           "위 그래프 (1) 참조."},
            ]),
            ("(b)", [
                {"step": "[1 + x(t)]의 FT", "points": 2,
                 "detail": "FT{1 + x(t)} = δ(f) + X(f)."},
                {"step": "Time product → freq conv", "points": 3,
                 "detail": "x<sub>c</sub>(t) = [1 + x(t)] · 2cos(2π f<sub>0</sub> t) → "
                           "X<sub>c</sub>(f) = [δ(f) + X(f)] ∗ [δ(f−f<sub>0</sub>) + δ(f+f<sub>0</sub>)]."},
                {"step": "Convolution 전개", "points": 3,
                 "detail": "= δ(f−f<sub>0</sub>) + δ(f+f<sub>0</sub>) + X(f−f<sub>0</sub>) + X(f+f<sub>0</sub>). "
                           "(δ * δ = δ, δ * X = X 시프트)"},
                {"step": "스펙트럼 구조", "points": 1,
                 "detail": "±f<sub>0</sub> 임펄스 (carrier) + 그 주변 삼각형 (USB + LSB, AM with carrier)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>X<sub>c</sub>(f) = δ(f−f<sub>0</sub>) + δ(f+f<sub>0</sub>) + X(f−f<sub>0</sub>) + X(f+f<sub>0</sub>).</b> "
                           "위 그래프 (2) 참조."},
            ]),
            ("(c)", [
                {"step": "z(t) = X_c · cos → freq conv", "points": 3,
                 "detail": "Z(f) = X<sub>c</sub>(f) ∗ ½[δ(f−f<sub>0</sub>) + δ(f+f<sub>0</sub>)] "
                           "= ½ X<sub>c</sub>(f−f<sub>0</sub>) + ½ X<sub>c</sub>(f+f<sub>0</sub>)."},
                {"step": "Baseband 부분 (0 주변)", "points": 3,
                 "detail": "X<sub>c</sub>를 ±f<sub>0</sub> 만큼 시프트하면 0 위치에서 "
                           "δ(f) + X(f) + δ(f) + X(f) → 합쳐서 δ(f) + X(f)."},
                {"step": "±2f<sub>0</sub> 부근 부분", "points": 1,
                 "detail": "원래 ±f<sub>0</sub>의 사본이 ±2f<sub>0</sub>로 이동 (작은 진폭의 사본)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>Z(f) = (baseband: δ(f) + X(f)) + (±2f<sub>0</sub> 사본).</b> "
                           "위 그래프 (3) 참조."},
            ]),
            ("(d)", [
                {"step": "LPF cut-off 분석", "points": 3,
                 "detail": "H<sub>LP</sub>(f) = rect(f/(2f<sub>0</sub>)) → cut-off f<sub>0</sub>. "
                           "f<sub>0</sub> &gt; B<sub>2</sub> 이므로 baseband 통과, ±2f<sub>0</sub> 차단."},
                {"step": "Baseband 복원", "points": 3,
                 "detail": "LPF 출력 = δ(f) + X(f) → 시간영역: 1 + x(t) (DC 포함)."},
                {"step": "추가 HPF로 DC 제거", "points": 2,
                 "detail": "원하는 신호 x(t)만 추출하려면 HPF (cut-off &gt; 0)로 δ(f) 제거."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>LPF 후: δ(f) + X(f) = 1 + x(t). HPF 추가 시 x(t) 복원.</b> "
                           "위 그래프 (4) 참조."},
            ]),
        ],
        "key": "변조 = ±f<sub>0</sub> shift (X_c = δ ± + X ±) / 복조 = 다시 ×cos → ½X_c(f∓f₀) → baseband 분리 / LPF cut-off ≤ f<sub>0</sub> / DC 제거는 HPF.",
    },
]


# =====================================================
# 3-B. 예측지 v2~v5 — 종합과제 80% + 워크시트 20%, 매개변수 변형
# =====================================================
#
# 각 버전마다 PROBLEMS_V1 의 [1]~[5] 중 1~2개 sub-q 의 매개변수를 변형하고,
# 부록 [6α], [6β] 는 제거 (5문항 only).
# 점수 합산 (sub score == sum(step.points)) 은 _validate_score_sums 가 자동 검증.

def _drop_appendix(probs):
    """[6α], [6β] 제거 → 5문항만."""
    return [p for p in probs if not str(p["num"]).startswith("6")]


# =====================================================
# V2 — 진도고사1 형식 (4문항 68분 209점)
#   진도고사1: 워크시트 1-7주차 + 종합과제1·2 풍 패턴 직접 모방
#   v2: 워크시트 7-13주차 + 종합과제3·4 토픽으로 같은 형식 재구성
# =====================================================
PROBLEMS_V2 = [
    {
        "num": 1, "time": "23분", "total": 75,
        "title": "신호 표현·연산 (signal plot · DT 샘플링 · energy · δ 적분)",
        "intro": (
            "여러 시간영역 신호에 대한 표현·연산을 다음 물음에 답하라. "
            "<i>[v2 — 진도고사1 형식: 4문항 68분 209점]</i>"
        ),
        "subs": [
            ("(a)", 33, "x(t) = u(t)·∏((t-2)/2) 의 시간영역 도시. (∏(τ) = rect, 폭 1·중심 0). 진폭·구간 명시."),
            ("(b)", 9, "x[n] = x(0.5n) 으로 샘플링한 DT 시퀀스의 n=0,1,...,8 값."),
            ("(c)", 20, "x(t) 의 에너지 E = ∫|x(t)|² dt 를 구하라."),
            ("(d)", 13, "∫₀³ (t²+1) · δ(2t-3) dt 의 값을 구하라."),
        ],
        "solution": [
            ("(a)", [
                {"step": "u(t) · ∏((t-2)/2) 분석", "points": 10,
                 "detail": "∏((t-2)/2) = rect 중심 t=2, 폭 2 → t∈[1, 3]에서 1. u(t)는 t≥0에서 1."},
                {"step": "교집합", "points": 10,
                 "detail": "[1, 3] ∩ [0, ∞) = [1, 3]. x(t) = 1 (t∈[1,3]), else 0."},
                {"step": "도시", "points": 12,
                 "detail": "t축 [1, 3] 구간에 진폭 1 직사각형. 경계 t=1, 3에 수직선."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>x(t) = rect((t-2)/2), t∈[1, 3]에서 1, 그 외 0.</b>"},
            ]),
            ("(b)", [
                {"step": "샘플링 식", "points": 3,
                 "detail": "x[n] = x(0.5n) → n=0,1,...,8 → t=0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0."},
                {"step": "각 t의 x(t) 값", "points": 5,
                 "detail": "t<1: 0 (n=0, 1). t∈[1,3]: 1 (n=2,3,4,5,6). t>3: 0 (n=7, 8). 단, t=3 경계는 inclusive로 1."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>x[n] = {0, 0, 1, 1, 1, 1, 1, 0, 0}</b> for n=0..8."},
            ]),
            ("(c)", [
                {"step": "Energy 정의", "points": 4,
                 "detail": "E = ∫_{-∞}^{∞} |x(t)|² dt."},
                {"step": "구간 적용", "points": 8,
                 "detail": "x(t)=1 in [1,3], else 0. E = ∫₁³ 1² dt = 2."},
                {"step": "검증 (Parseval 비교)", "points": 7,
                 "detail": "X(f) = 2 sinc(2f) e^(-j2π·2·f), |X|²의 적분도 2 (Parseval). OK."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>E = 2 (단위: 진폭²·s).</b>"},
            ]),
            ("(d)", [
                {"step": "δ 변수 변환", "points": 4,
                 "detail": "δ(2t-3) = δ(2(t-1.5)) = (1/|2|) δ(t-1.5) = ½ δ(t-1.5)."},
                {"step": "적분 구간 확인", "points": 3,
                 "detail": "t=1.5 ∈ [0, 3] → 적분 안에 포함."},
                {"step": "Sifting property", "points": 5,
                 "detail": "∫₀³ (t²+1) · ½ δ(t-1.5) dt = ½ · (1.5²+1) = ½ · 3.25 = 1.625."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>∫ = 1.625 = 13/8.</b>"},
            ]),
        ],
        "key": "u·rect 곱 = 교집합 / DT 샘플링 = 함수값 추출 / Energy = ∫|x|² / δ(at-b) = (1/|a|)δ(t-b/a) + sifting.",
    },
    {
        "num": 2, "time": "18분", "total": 50,
        "title": "LTI 시스템 선형성·시불변성 증명",
        "intro": (
            "시스템 <b>S: y(t) = ∫_{-∞}^{t} e^(-(t-τ)) · x(τ) dτ</b> 에 대해 다음을 증명하라. "
            "(증명 단계별 유도 없이는 부분점수 인정 불가.)"
        ),
        "subs": [
            ("(a)", 12, "선형성: S{α·x₁(t) + β·x₂(t)} = α·S{x₁(t)} + β·S{x₂(t)} 증명."),
            ("(b)", 18, "시불변성: x(t)→y(t)이면 x(t-t₀)→y(t-t₀) 증명."),
            ("(c)", 8, "위 시스템의 impulse response h(t) 를 구하라."),
            ("(d)", 12, "위 시스템의 인과성(causal) 여부 + 안정성(BIBO) 여부를 h(t)로 판정."),
        ],
        "solution": [
            ("(a)", [
                {"step": "정의 대입", "points": 3,
                 "detail": "S{αx₁+βx₂}(t) = ∫_{-∞}^{t} e^(-(t-τ)) [αx₁(τ)+βx₂(τ)] dτ."},
                {"step": "적분 분배", "points": 4,
                 "detail": "= α∫e^(-(t-τ))x₁(τ)dτ + β∫e^(-(t-τ))x₂(τ)dτ = αS{x₁} + βS{x₂}."},
                {"step": "결론", "points": 4,
                 "detail": "선형성 만족 (적분의 선형성으로 유도)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>S는 선형 시스템.</b>"},
            ]),
            ("(b)", [
                {"step": "x(t-t₀) 입력", "points": 4,
                 "detail": "y₁(t) = S{x(·-t₀)}(t) = ∫_{-∞}^{t} e^(-(t-τ)) x(τ-t₀) dτ."},
                {"step": "변수치환 u=τ-t₀", "points": 6,
                 "detail": "τ=u+t₀, dτ=du. 적분 한계: τ→-∞이면 u→-∞, τ=t이면 u=t-t₀."},
                {"step": "정리", "points": 7,
                 "detail": "y₁(t) = ∫_{-∞}^{t-t₀} e^(-(t-(u+t₀))) x(u) du = ∫_{-∞}^{t-t₀} e^(-((t-t₀)-u)) x(u) du = y(t-t₀)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>S는 시불변 시스템 (LTI 확정).</b>"},
            ]),
            ("(c)", [
                {"step": "x(t) = δ(t) 입력", "points": 3,
                 "detail": "h(t) = ∫_{-∞}^{t} e^(-(t-τ)) δ(τ) dτ."},
                {"step": "Sifting + 인과 검증", "points": 4,
                 "detail": "τ=0이 [−∞, t] 안에 포함되려면 t≥0. h(t) = e^(-t) u(t)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>h(t) = e^(-t) u(t).</b>"},
            ]),
            ("(d)", [
                {"step": "인과성", "points": 4,
                 "detail": "h(t) = 0 for t<0 (u(t) 때문) → <b>causal</b>."},
                {"step": "안정성 (BIBO)", "points": 4,
                 "detail": "∫|h(t)|dt = ∫₀^∞ e^(-t) dt = 1 < ∞ → <b>BIBO 안정</b>."},
                {"step": "결합", "points": 3,
                 "detail": "causal + stable LTI."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>Causal + BIBO 안정.</b>"},
            ]),
        ],
        "key": "선형성: 적분 분배 / 시불변성: 변수치환 / impulse h(t) = sifting 결과 / causal = h(t<0)=0, BIBO = ∫|h|<∞.",
    },
    {
        "num": 3, "time": "12분", "total": 39,
        "title": "복소수 (Euler 형 ↔ 직교 형 변환·연산)",
        "intro": "복소수에 대한 변환 및 연산을 다음 물음에 답하라.",
        "subs": [
            ("(a)", 8, "z₁ = 3 e^(jπ/4) 를 직교 형 (a + jb) 으로 변환하라."),
            ("(b)", 6, "z₂ = -2 + 2j 를 Euler 형 (r e^(jθ)) 으로 변환하라. (θ ∈ [-π, π))"),
            ("(c)", 8, "z₁ · z₂ 를 계산하고 Euler 형으로 표현하라."),
            ("(d)", 7, "z₁ / z₂ 를 계산하고 직교 형으로 표현하라."),
            ("(e)", 10, "복소수 z = z₁ · z₂* (z₂의 켤레) 의 magnitude·phase 를 구하라."),
        ],
        "solution": [
            ("(a)", [
                {"step": "Euler → 직교", "points": 3,
                 "detail": "e^(jπ/4) = cos(π/4) + j sin(π/4) = (√2/2)(1+j)."},
                {"step": "스케일", "points": 4,
                 "detail": "z₁ = 3 · (√2/2)(1+j) = (3√2/2)(1+j) ≈ 2.121 + 2.121j."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>z₁ = (3√2/2) + j(3√2/2) ≈ 2.121 + 2.121j.</b>"},
            ]),
            ("(b)", [
                {"step": "r 계산", "points": 2,
                 "detail": "r = √((-2)² + 2²) = √8 = 2√2."},
                {"step": "θ 계산 (2사분면)", "points": 3,
                 "detail": "θ = π − arctan(2/2) = π − π/4 = 3π/4."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>z₂ = 2√2 · e^(j3π/4).</b>"},
            ]),
            ("(c)", [
                {"step": "Euler 곱셈", "points": 4,
                 "detail": "z₁ · z₂ = 3·2√2 · e^(j(π/4 + 3π/4)) = 6√2 · e^(jπ)."},
                {"step": "검증", "points": 3,
                 "detail": "e^(jπ) = -1 → z₁z₂ = -6√2 (실수)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>z₁ · z₂ = 6√2 · e^(jπ) = -6√2.</b>"},
            ]),
            ("(d)", [
                {"step": "Euler 나눗셈", "points": 3,
                 "detail": "z₁/z₂ = (3/(2√2)) · e^(j(π/4 - 3π/4)) = (3/(2√2)) · e^(-jπ/2)."},
                {"step": "직교 형 변환", "points": 3,
                 "detail": "e^(-jπ/2) = -j → z₁/z₂ = -j·3/(2√2) = -3j/(2√2) = -3√2/4 · j."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>z₁/z₂ = -3√2/4 · j (순허수).</b>"},
            ]),
            ("(e)", [
                {"step": "z₂* 계산", "points": 2,
                 "detail": "z₂ = 2√2 e^(j3π/4) → z₂* = 2√2 e^(-j3π/4)."},
                {"step": "z 계산", "points": 4,
                 "detail": "z = z₁ · z₂* = 3·2√2 · e^(j(π/4 - 3π/4)) = 6√2 · e^(-jπ/2)."},
                {"step": "magnitude·phase", "points": 3,
                 "detail": "|z| = 6√2, ∠z = -π/2."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>|z| = 6√2, ∠z = -π/2.</b>"},
            ]),
        ],
        "key": "Euler ↔ 직교 자유 변환 / 곱셈은 magnitude 곱·phase 합 / 나눗셈은 magnitude 나눗셈·phase 차 / 켤레는 phase 부호 반전.",
    },
    {
        "num": 4, "time": "15분", "total": 45,
        "title": "LTI line spectrum + 주기입력 cos 출력 (진도고사1 [4] 풍)",
        "intro": (
            "LTI 시스템 주파수응답 <b>H(ω) = 2 · sinc(ω/(2π)) · e^(-jω/4)</b> (sinc(x)=sin(πx)/(πx)) "
            "와 주기 입력 <b>x(t) = 1 + 2cos(2t + π/6) + 3cos(4t - π/3)</b> 가 주어진다."
        ),
        "subs": [
            ("(a)", 11, "입력 x(t) 의 two-sided line spectrum (magnitude + phase) 을 ω에 대해 그려라."),
            ("(b)", 10, "각 입력 cos 성분의 ω에서 H(ω) 값 (magnitude + phase) 을 표로 정리."),
            ("(c)", 12, "출력 y(t) 를 cos 의 합으로 구하라."),
            ("(d)", 12, "출력 y(t) 의 평균전력 P_y 를 Parseval 로 계산하라."),
        ],
        "solution": [
            ("(a)", [
                {"step": "x(t) → c_k 분해", "points": 4,
                 "detail": "c₀=1, c_{±1}=e^(±jπ/6) (ω=±2 → k=±1), c_{±2}=(3/2)e^(∓jπ/3) (ω=±4 → k=±2)."},
                {"step": "magnitude", "points": 3,
                 "detail": "|c₀|=1, |c_{±1}|=1, |c_{±2}|=3/2."},
                {"step": "phase", "points": 3,
                 "detail": "∠c₀=0, ∠c_{+1}=π/6, ∠c_{-1}=-π/6, ∠c_{+2}=-π/3, ∠c_{-2}=+π/3."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>5개 stem at ω = 0, ±2, ±4. magnitude·phase 위 값.</b>"},
            ]),
            ("(b)", [
                {"step": "H(0)", "points": 2,
                 "detail": "sinc(0) · e^0 = 1·1 = 2. |H(0)|=2, ∠H(0)=0."},
                {"step": "H(±2) = H(±2)", "points": 4,
                 "detail": "sinc(2/(2π)) = sinc(1/π) ≈ sinc(0.318) ≈ 0.840. |H(±2)|=2·0.840≈1.680. ∠H(±2)=∓2/4 = ∓0.5 rad."},
                {"step": "H(±4)", "points": 3,
                 "detail": "sinc(4/(2π))=sinc(2/π)≈sinc(0.637)≈0.504. |H(±4)|=1.008. ∠H(±4)=∓1 rad."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>표: H(0)=2∠0, H(±2)≈1.68∠∓0.5, H(±4)≈1.01∠∓1.</b>"},
            ]),
            ("(c)", [
                {"step": "출력 c_k^y", "points": 4,
                 "detail": "c_k^y = c_k · H(kω₀), ω₀=2. cos 항: 2|c_k||H(kω₀)|cos(kω₀t + ∠c_k + ∠H(kω₀))."},
                {"step": "DC 성분", "points": 2,
                 "detail": "y_DC = 1 · 2 = 2."},
                {"step": "cos 항 합산", "points": 5,
                 "detail": "y(t) = 2 + 2·1·1.68·cos(2t + π/6 − 0.5) + 2·1.5·1.01·cos(4t − π/3 − 1)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>y(t) ≈ 2 + 3.36 cos(2t + 0.024) + 3.03 cos(4t − 2.047).</b>"},
            ]),
            ("(d)", [
                {"step": "Parseval 출력", "points": 4,
                 "detail": "P_y = |c₀^y|² + 2Σ|c_k^y|² for k≥1."},
                {"step": "각 |c_k^y|²", "points": 5,
                 "detail": "|c₀^y|² = 4. |c_{±1}^y|²=(1·1.68)²≈2.82. |c_{±2}^y|²=(1.5·1.01)²≈2.30."},
                {"step": "합산", "points": 2,
                 "detail": "P_y = 4 + 2·2.82 + 2·2.30 = 4 + 5.64 + 4.60 = 14.24."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>P_y ≈ 14.24.</b>"},
            ]),
        ],
        "key": "line spectrum: 5개 stem / |H(kω)|·∠H(kω) 표 / 출력 = freq-domain 대입 → cos sum / P_y = Σ|c_k^y|² (k=0 단일, k≠0 2배).",
    },
]


# =====================================================
# V3 — 시각화 중심 (5문항, 모든 sub-q 도시 강조)
# =====================================================
PROBLEMS_V3 = [
    {
        "num": 1, "time": "20분", "total": 50,
        "title": "주기신호 line spectrum 도시 (magnitude + phase)",
        "intro": (
            "주기신호 z(t) = -4 + 5 cos(πt + π/6) + 3 cos(3πt − π/4) + 2 cos(5πt + π/2) 가 주어진다. "
            "<i>[v3 — 시각화 중심: 모든 sub-q가 그림·도시 요구]</i>"
        ),
        "subs": [
            ("(a)", 12, "z(t) 의 complex exponential FS 계수 c_k 를 모두 구하고 표로 정리."),
            ("(b)", 14, "|c_k| 의 magnitude line spectrum 을 ω에 대해 stem plot 으로 그려라."),
            ("(c)", 14, "∠c_k 의 phase line spectrum 을 ω에 대해 stem plot 으로 그려라."),
            ("(d)", 10, "위 magnitude·phase plot 에 phase 범위 [−π, π) 정규화를 적용하고 변화 표시."),
        ],
        "solution": [
            ("(a)", [
                {"step": "ω₀ 결정", "points": 2,
                 "detail": "기본 주파수 ω₀ = π (πt, 3πt, 5πt의 GCD). T=2."},
                {"step": "k별 c_k", "points": 6,
                 "detail": "c₀=-4, c_{±1}=2.5e^(±jπ/6) (k=±1), c_{±3}=1.5e^(∓jπ/4) (k=±3), c_{±5}=1·e^(±jπ/2)=±j (k=±5)."},
                {"step": "표 정리", "points": 3,
                 "detail": "k=0,±1,±3,±5의 |c_k|·∠c_k 표."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>c₀=-4, c_{±1}=2.5e^(±jπ/6), c_{±3}=1.5e^(∓jπ/4), c_{±5}=±j.</b>"},
            ]),
            ("(b)", [
                {"step": "|c_k| 값", "points": 5,
                 "detail": "|c₀|=4, |c_{±1}|=2.5, |c_{±3}|=1.5, |c_{±5}|=1."},
                {"step": "Stem 위치", "points": 4,
                 "detail": "ω = 0, ±π, ±3π, ±5π 7개 위치."},
                {"step": "Plot 그리기", "points": 4,
                 "detail": "가로축 ω, 세로축 |c_k|. 7개 stem (각 ω에 막대)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>7-stem magnitude plot. 위 값들 stem 높이로 표시.</b>"},
            ]),
            ("(c)", [
                {"step": "∠c_k 값", "points": 5,
                 "detail": "∠c₀=π (음수 → π), ∠c_{±1}=±π/6, ∠c_{±3}=∓π/4, ∠c_{±5}=±π/2."},
                {"step": "Stem 위치 (동일)", "points": 4,
                 "detail": "ω = 0, ±π, ±3π, ±5π."},
                {"step": "Phase plot 그리기", "points": 4,
                 "detail": "세로축 ∠c_k, [−π, π] 범위. 7개 stem."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>7-stem phase plot. ω 별 위 phase 값.</b>"},
            ]),
            ("(d)", [
                {"step": "정규화 규칙", "points": 3,
                 "detail": "∠c_k가 π 초과·-π 이하면 ±2π 더하기/빼기로 [−π, π) 안에 맞춤."},
                {"step": "각 phase 확인", "points": 4,
                 "detail": "∠c₀=π 는 경계값 — closed [−π, π]에서는 π OK, half-open [−π, π)에서는 −π로 매핑. 나머지 phase는 모두 [−π, π) 안."},
                {"step": "변화 표시", "points": 2,
                 "detail": "∠c₀만 경계 처리 차이. 다른 phase 변화 없음."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>경계 ∠c₀ = π (closed) 또는 −π (half-open). 나머지 모두 [−π, π) 내.</b>"},
            ]),
        ],
        "key": "FS 분해 → magnitude·phase 분리 stem plot → phase 범위 [−π, π) 정규화. 경계 ω=0 phase=π 처리 주의.",
    },
    {
        "num": 2, "time": "20분", "total": 50,
        "title": "LTI H(ω) magnitude·phase 도시 + cos 입력 통과 시각화",
        "intro": (
            "LTI 시스템 H(ω) = 4 / (jω + 2)(jω + 4) 가 주어진다. "
            "입력 x(t) = cos(t) + cos(3t) + cos(6t) 에 대해 다음 물음에 답하라."
        ),
        "subs": [
            ("(a)", 12, "|H(ω)| 와 ∠H(ω) 의 식을 유도하고 ω = 0, 1, 3, 6 에서 값을 계산."),
            ("(b)", 14, "|H(ω)| 의 Bode 풍 magnitude plot (ω = 0 ~ 10 범위) 을 그려라."),
            ("(c)", 14, "∠H(ω) 의 phase plot (ω = 0 ~ 10 범위) 을 그려라."),
            ("(d)", 10, "입력 cos 3개의 ω 위치를 magnitude/phase plot 위에 표시하고 출력 y(t) 의 각 cos 진폭·phase 를 표로 정리."),
        ],
        "solution": [
            ("(a)", [
                {"step": "분모 전개", "points": 2,
                 "detail": "(jω+2)(jω+4) = -ω² + 6jω + 8."},
                {"step": "|H(ω)|", "points": 3,
                 "detail": "|H(ω)| = 4 / [√(ω²+4)·√(ω²+16)]."},
                {"step": "∠H(ω)", "points": 3,
                 "detail": "∠H(ω) = 0 − arctan(ω/2) − arctan(ω/4)."},
                {"step": "수치 값", "points": 3,
                 "detail": "|H(0)|=4/8=0.5, |H(1)|=4/(√5·√17)≈0.434, |H(3)|=4/(√13·√25)≈0.222, |H(6)|=4/(√40·√52)≈0.088."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>위 표 — 4개 ω의 |H|·∠H 값.</b>"},
            ]),
            ("(b)", [
                {"step": "|H(ω)| 형태", "points": 3,
                 "detail": "ω=0에서 0.5 최대, ω 증가 시 단조감소. 2 pole이라 -40dB/decade asymptote."},
                {"step": "주요 점 계산", "points": 6,
                 "detail": "ω=0: 0.5, ω=2: 0.317, ω=4: 0.224, ω=8: 0.058, ω=10: 0.039."},
                {"step": "Plot 그리기", "points": 4,
                 "detail": "가로축 ω∈[0,10], 세로축 |H|. 단조 감소 곡선."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>매끄러운 감소 곡선, ω=0 peak (0.5).</b>"},
            ]),
            ("(c)", [
                {"step": "∠H(ω) 형태", "points": 3,
                 "detail": "ω=0: 0. ω→∞: −π (두 pole 각각 -π/2). 단조 감소 (음수)."},
                {"step": "주요 점 계산", "points": 6,
                 "detail": "ω=0: 0, ω=2: -arctan(1)-arctan(0.5)=-π/4-0.464=-1.249rad, ω=4: -2·arctan(1)−arctan(2)=... ω=10: -2.46rad."},
                {"step": "Plot 그리기", "points": 4,
                 "detail": "가로축 ω, 세로축 ∠H∈[-π, 0]. 단조 감소 S-curve."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>S-curve, 0 → -π 감소.</b>"},
            ]),
            ("(d)", [
                {"step": "입력 cos ω 위치", "points": 3,
                 "detail": "ω=1, 3, 6 — magnitude·phase plot 에 표시."},
                {"step": "출력 cos 진폭", "points": 4,
                 "detail": "cos(ωt) → |H(ω)|cos(ωt + ∠H(ω))."},
                {"step": "표 정리", "points": 2,
                 "detail": "ω=1: 0.434cos(t-0.731), ω=3: 0.222cos(3t-1.546), ω=6: 0.088cos(6t-2.197)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>y(t) ≈ 0.43cos(t-0.73) + 0.22cos(3t-1.55) + 0.088cos(6t-2.20).</b>"},
            ]),
        ],
        "key": "H(ω) magnitude·phase 분리 plot / cos ω 위치 plot 위 표시 / 출력 = |H|·∠H 적용한 cos sum.",
    },
    {
        "num": 3, "time": "20분", "total": 50,
        "title": "FT 성질 결과 스펙트럼 4개 도시",
        "intro": (
            "X(f) = rect(f/20) (진폭 2, |f|≤10), Y(f) = rect((f−15)/10) + rect((f+15)/10) (진폭 1) 가 주어진다. "
            "각 성질의 결과 스펙트럼을 도시하라."
        ),
        "subs": [
            ("(a)", 12, "x(2t) + y(3t) 의 스펙트럼 도시 + BW."),
            ("(b)", 12, "x(t) ∗ y(t) 의 스펙트럼 도시 + BW."),
            ("(c)", 12, "x(t) · y(t) 의 스펙트럼 도시 + BW."),
            ("(d)", 14, "x(t − 1/40) + y(t + 1/20) 의 magnitude·phase 스펙트럼 도시 (phase 식 명시)."),
        ],
        "solution": [
            ("(a)", [
                {"step": "x(2t)", "points": 3,
                 "detail": "진폭 1, |f|≤20."},
                {"step": "y(3t)", "points": 3,
                 "detail": "진폭 1/3, |f|∈[5, 15] + [-15, -5]."},
                {"step": "합산 도시", "points": 5,
                 "detail": "[-20, 20]에 x(2t), [-15,-5]∪[5,15]에 y(3t) 추가. 겹침 시 합산."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>전체 BW = 20.</b>"},
            ]),
            ("(b)", [
                {"step": "Conv ↔ 곱", "points": 3,
                 "detail": "FT{x∗y} = X(f)·Y(f)."},
                {"step": "교집합", "points": 5,
                 "detail": "X 비영 |f|≤10, Y 비영 |f|∈[10, 20]. 교집합 = |f|=10 (점, 측도 0). 실질적 곱 ≈ 0."},
                {"step": "도시", "points": 3,
                 "detail": "거의 빈 스펙트럼 (경계값만)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>BW ≈ 0 (교집합 없음).</b>"},
            ]),
            ("(c)", [
                {"step": "Product ↔ Conv", "points": 3,
                 "detail": "FT{x·y} = X∗Y."},
                {"step": "BW 합산", "points": 4,
                 "detail": "BW_x = 10, BW_y = 20. BW = 30."},
                {"step": "도시 (사다리꼴)", "points": 4,
                 "detail": "convolution 결과 사다리꼴 또는 합성. 중심 0 대칭."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>BW = 30, 사다리꼴 스펙트럼.</b>"},
            ]),
            ("(d)", [
                {"step": "time-shift", "points": 4,
                 "detail": "x(t-1/40) ↔ X(f) e^(-j2πf/40) = X(f) e^(-jπf/20). y(t+1/20) ↔ Y(f) e^(j2πf/20) = Y(f) e^(jπf/10)."},
                {"step": "magnitude 합산", "points": 4,
                 "detail": "|magnitude(f)| = |X(f) e^(...) + Y(f) e^(...)| 합 (다른 영역이라 단순 OR)."},
                {"step": "phase 식", "points": 5,
                 "detail": "X 영역(|f|≤10): ∠ = -πf/20. Y 영역(|f|∈[10,20]): ∠ = πf/10."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>magnitude X·Y 합, phase 영역별 분리.</b>"},
            ]),
        ],
        "key": "scaling = 진폭 1/|a| BW |a| / conv→곱 (교집합) / product→conv (BW 합산) / shift = phase 선형.",
    },
    {
        "num": 4, "time": "20분", "total": 50,
        "title": "샘플링 4 케이스 + x²(t) 스펙트럼 도시",
        "intro": "X(f) = rect(f/30) (|f| ≤ 15 Hz). 이상적 LPF로 재구성.",
        "sol_images": {"(b)": "jindo2_sol_q4_b_oversampling.png",
                       "(d)": "jindo2_sol_q4_d_aliasing.png"},
        "subs": [
            ("(a)", 6, "완전 재구성 fs_min 을 구하라."),
            ("(b)", 10, "fs = 60 Hz (over) — X̃(f) + X̂(f) 도시."),
            ("(c)", 10, "fs = 30 Hz (critical) — X̃(f) + X̂(f) 도시."),
            ("(d)", 12, "fs = 20 Hz (under) — X̃(f) + X̂(f) 도시 + aliasing 영역 빨강 표시."),
            ("(e)", 12, "y(t) = x²(t) 의 Y(f) (X∗X 삼각형) 도시 + fs_min."),
        ],
        "solution": [
            ("(a)", [
                {"step": "BW", "points": 2,
                 "detail": "X(f)=rect(f/30) → BW=15Hz."},
                {"step": "Nyquist", "points": 3,
                 "detail": "fs ≥ 2·15 = 30Hz."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>fs_min = 30 Hz.</b>"},
            ]),
            ("(b)", [
                {"step": "fs=60>2B → 겹침 없음", "points": 3, "detail": "OK."},
                {"step": "X̃(f) 복제", "points": 4,
                 "detail": "±60, ±120 간격 rect 복제."},
                {"step": "X̂(f) 복원", "points": 2,
                 "detail": "LPF cut-off 30 → X(f)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>위 그래프 — 완전 복원.</b>"},
            ]),
            ("(c)", [
                {"step": "critical", "points": 3, "detail": "fs=2B 경계."},
                {"step": "복제 경계 맞닿음", "points": 4,
                 "detail": "±15에서 정확히 맞닿음, 겹침 0."},
                {"step": "X̂", "points": 2,
                 "detail": "이론적 완전 복원."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>X̂ = X (이론).</b>"},
            ]),
            ("(d)", [
                {"step": "under-sampling", "points": 3, "detail": "fs=20<30 → aliasing."},
                {"step": "겹침 영역", "points": 4,
                 "detail": "|f|<5에서 사본 겹침. 빨강 표시."},
                {"step": "X̂ 왜곡", "points": 4,
                 "detail": "LPF 출력 ≠ X(f) (folded)."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>aliasing 발생, X̂ folded.</b>"},
            ]),
            ("(e)", [
                {"step": "x² ↔ X∗X", "points": 3,
                 "detail": "삼각형 스펙트럼 (BW 30)."},
                {"step": "Y(f) 형태", "points": 4,
                 "detail": "중심 0, 진폭 60 (X² 폭), 양 끝 ±30에서 0. 삼각형."},
                {"step": "fs_min", "points": 4,
                 "detail": "2·30 = 60 Hz."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>Y(f) 삼각형 BW=30, fs_min=60 Hz.</b>"},
            ]),
        ],
        "key": "fs ≥ 2B / 복제 주기 fs / aliasing 영역 시각화 / x² → BW 2배 → 삼각형.",
    },
    {
        "num": 5, "time": "20분", "total": 50,
        "title": "Pole-zero plot + impulse h(t) 시간 도시",
        "intro": "H(s) = (s+2) / (s² + 2s + 5) 가 주어진다.",
        "sol_images": {"(a)": "jindo2_sol_q5_b_polezero.png"},
        "subs": [
            ("(a)", 12, "Zero·Pole 을 구하고 s-plane 에 도시."),
            ("(b)", 12, "Inverse Laplace transform h(t) 를 A·e^(−αt)·cos(ω₀t+θ)·u(t) 형태로 구하라."),
            ("(c)", 14, "h(t) 의 시간 도시 (감쇠 진동) — 진폭 envelope 와 영점 위치 표시."),
            ("(d)", 12, "ROC 를 s-plane 에 표시 + 시스템 안정성·인과성 판정."),
        ],
        "solution": [
            ("(a)", [
                {"step": "Zero", "points": 2,
                 "detail": "s+2=0 → s=-2."},
                {"step": "Pole", "points": 5,
                 "detail": "s²+2s+5=0. 판별식 4-20=-16. s=(-2±j4)/2=-1±j2."},
                {"step": "s-plane", "points": 4,
                 "detail": "Zero 'o'@(-2,0), Pole 'x'@(-1,±2). 좌반평면 → 안정."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>Zero -2, Pole -1±j2.</b>"},
            ]),
            ("(b)", [
                {"step": "완성형", "points": 2,
                 "detail": "s²+2s+5 = (s+1)²+4. a=1, ω=2."},
                {"step": "분자 분해", "points": 3,
                 "detail": "s+2 = (s+1) + 1 = (s+1) + ½·2."},
                {"step": "역변환", "points": 5,
                 "detail": "h(t) = e^(-t)cos(2t) + ½·e^(-t)sin(2t)."},
                {"step": "Rcos 합성", "points": 1,
                 "detail": "R=√(1+0.25)=√1.25≈1.118, θ=-arctan(0.5)≈-0.464."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>h(t) = 1.118 · e^(-t) cos(2t − 0.464) u(t).</b>"},
            ]),
            ("(c)", [
                {"step": "Envelope", "points": 4,
                 "detail": "1.118·e^(-t): t=0에서 1.118, t=1에서 0.411, t=3에서 0.056. 점선 감쇠 곡선."},
                {"step": "Cos 진동", "points": 4,
                 "detail": "주기 T = 2π/2 = π. 영점: cos(2t-0.464)=0 → 2t-0.464 = π/2 + kπ → t ≈ 1.02, 2.59, 4.16..."},
                {"step": "Plot 그리기", "points": 5,
                 "detail": "t∈[0, 5] 범위. envelope ±1.118e^(-t) + cos 진동 + 영점 marking."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>감쇠 진동 plot — envelope · cos · 영점 marking.</b>"},
            ]),
            ("(d)", [
                {"step": "ROC", "points": 5,
                 "detail": "Pole 위치 -1±j2 → ROC = Re(s) > -1 (오른쪽 반평면, pole 우측)."},
                {"step": "s-plane 표시", "points": 4,
                 "detail": "Re(s) = -1 수직선 우측 영역 빗금."},
                {"step": "안정성·인과성", "points": 2,
                 "detail": "ROC가 jω축 (Re=0) 포함 → BIBO 안정. ROC가 우측 → causal."},
                {"step": "최종 답", "points": 1, "highlight": True,
                 "detail": "<b>ROC: Re(s) > -1, causal + stable.</b>"},
            ]),
        ],
        "key": "Pole-zero plot / 완성형 → cos·sin 분리 → Rcos / 감쇠진동 도시 (envelope + 영점) / ROC + 안정성·인과성.",
    },
]


# ----- V4, V5 — 다음 응답에서 새 형식으로 재작성 예정 -----
# 임시: V1 5문항 (부록 제거) 그대로 사용
PROBLEMS_V4 = _drop_appendix([copy.deepcopy(p) for p in PROBLEMS_V1])
PROBLEMS_V5 = _drop_appendix([copy.deepcopy(p) for p in PROBLEMS_V1])


# ----- (DEPRECATED) 기존 _make_variant 잔존 — 호환 위해 유지하되 미사용 -----
_V2_PROB1 = {
    "num": 1, "time": "20~22분", "total": 65,
    "title": "Fourier Series & 선스펙트럼 & 평균전력",
    "intro": (
        "주기신호 <b>z(t) = -3 + 6 cos(2πt + π/3) + 4 cos(4πt - π/6) "
        "- 5 cos(6πt + π/4)</b> 에 대해 다음 물음에 답하라. "
        "<i>[워크시트 8주차 풍 변형]</i>"
    ),
    "sol_images": {"(b)": "jindo2_sol_q1_b_linespectrum.png"},
    "subs": [
        ("(a)", 18,
         "Complex exponential FS 계수 c<sub>k</sub><sup>z</sup> 를 모든 k에 대해 구하라. "
         "[k별 분리, 과정 기재]"),
        ("(b)", 15,
         "Two-sided line spectrum (magnitude & phase) 를 ω에 대해 그려라. "
         "[phase는 −π ≤ θ &lt; π]"),
        ("(c)", 12, "시간영역에서 평균전력 P 를 구하라. [구간별 적분식 기재]"),
        ("(d)", 12,
         "주파수영역(Parseval)에서 평균전력 P 를 구하라. [각 c<sub>k</sub>별 합산식]"),
        ("(e)", 8, "DC ~ 2차 고조파까지의 부분 평균전력 P<sub>0→2</sub> 를 구하라."),
    ],
    "solution": [
        ("(a)", [
            {"step": "변환 공식", "points": 3,
             "detail": "cos(at+θ) = ½ e<sup>jθ</sup>e<sup>jat</sup> + ½ e<sup>−jθ</sup>e<sup>−jat</sup>."},
            {"step": "기본 주파수", "points": 2,
             "detail": "ω<sub>0</sub> = 2π → T = 1."},
            {"step": "k=0", "points": 2,
             "detail": "c<sub>0</sub> = -3."},
            {"step": "k=±1 (2πt 항)", "points": 3,
             "detail": "6cos(2πt+π/3) → c<sub>+1</sub>=3e<sup>+jπ/3</sup>, c<sub>−1</sub>=3e<sup>−jπ/3</sup>."},
            {"step": "k=±2 (4πt 항)", "points": 3,
             "detail": "4cos(4πt-π/6) → c<sub>+2</sub>=2e<sup>−jπ/6</sup>, c<sub>−2</sub>=2e<sup>+jπ/6</sup>."},
            {"step": "k=±3 (6πt 항, 부호 음수)", "points": 4,
             "detail": "-5cos(6πt+π/4) → c<sub>±3</sub> = ½·(-5)·e<sup>±jπ/4</sup> = -2.5 e<sup>±jπ/4</sup>."},
            {"step": "최종 답", "points": 1, "highlight": True,
             "detail": "<b>c<sub>0</sub>=-3, c<sub>±1</sub>=3e<sup>±jπ/3</sup>, c<sub>±2</sub>=2e<sup>∓jπ/6</sup>, c<sub>±3</sub>=-2.5e<sup>±jπ/4</sup>.</b>"},
        ]),
        ("(b)", [
            {"step": "각 |c<sub>k</sub>|", "points": 4,
             "detail": "|c<sub>0</sub>|=3, |c<sub>±1</sub>|=3, |c<sub>±2</sub>|=2, |c<sub>±3</sub>|=2.5."},
            {"step": "각 ∠c<sub>k</sub>", "points": 5,
             "detail": "∠c<sub>0</sub>=π (음수), ∠c<sub>±1</sub>=±π/3, ∠c<sub>±2</sub>=∓π/6, ∠c<sub>±3</sub>=±π/4±π (부호 반전)."},
            {"step": "Phase 범위 확인", "points": 2,
             "detail": "모든 phase 를 [−π, π) 또는 [−π, π] 로 정규화."},
            {"step": "Stem plot", "points": 3,
             "detail": "가로축 ω, 7개 위치 (0, ±2π, ±4π, ±6π) 에 magnitude + phase stem."},
            {"step": "최종 답", "points": 1, "highlight": True,
             "detail": "<b>위 stem plot 참조.</b>"},
        ]),
        ("(c)", [
            {"step": "평균전력 정의", "points": 2,
             "detail": "P = (1/T) ∫<sub>T</sub> |z(t)|² dt."},
            {"step": "cos 직교성", "points": 4,
             "detail": "cross-term=0, cos² 평균=½."},
            {"step": "각 항 합산", "points": 5,
             "detail": "DC²: (-3)²=9. cos항: ½(6² + 4² + 5²) = ½(36+16+25) = 38.5."},
            {"step": "최종 답", "points": 1, "highlight": True,
             "detail": "<b>P = 9 + 38.5 = 47.5</b>."},
        ]),
        ("(d)", [
            {"step": "Parseval", "points": 3,
             "detail": "P = Σ|c<sub>k</sub>|²."},
            {"step": "합산", "points": 4,
             "detail": "9 + 2(9 + 4 + 6.25) = 9 + 2·19.25 = 9 + 38.5."},
            {"step": "수치", "points": 4,
             "detail": "= 47.5."},
            {"step": "최종 답", "points": 1, "highlight": True,
             "detail": "<b>P = 47.5</b> — 시간영역 결과와 일치."},
        ]),
        ("(e)", [
            {"step": "범위 식별", "points": 2,
             "detail": "DC ~ 2차 고조파 = k ∈ {0, ±1, ±2}."},
            {"step": "각 |c|²", "points": 3,
             "detail": "|c<sub>0</sub>|²=9, |c<sub>±1</sub>|²=9, |c<sub>±2</sub>|²=4."},
            {"step": "합산", "points": 2,
             "detail": "P<sub>0→2</sub> = 9 + 2·9 + 2·4 = 9 + 18 + 8 = 35."},
            {"step": "최종 답", "points": 1, "highlight": True,
             "detail": "<b>P<sub>0→2</sub> = 35</b> (전체 47.5의 약 74%)."},
        ]),
    ],
    "key": "워크시트 8주차 풍 — cos 합 신호의 FS·Parseval·부분전력. 부호 음수 cos항의 phase 처리 주의.",
}


# ----- V3: [2] ODE 변형 (워크시트 9주차 풍) -----
_V3_PROB2 = copy.deepcopy(PROBLEMS_V1[1])  # 기존 [2] 통째 복사
_V3_PROB2["intro"] = (
    "LTI 시스템이 미분방정식 <b>d²y/dt² + 4 dy/dt + 3 y(t) = "
    "2 dx/dt + 6 x(t)</b> 로 주어진다. <i>[워크시트 9주차 풍 변형 — ODE 계수 다름]</i>"
)
# solution 매개변수 일부 갱신
_V3_PROB2["solution"][0] = ("(a)", [
    {"step": "ODE → 양변 FT", "points": 2,
     "detail": "(jω)² Y + 4jω Y + 3Y = 2jω X + 6X."},
    {"step": "H(ω) 정리", "points": 3,
     "detail": "H(ω) = (2jω + 6) / [(jω+1)(jω+3)] = 2(jω+3) / [(jω+1)(jω+3)] = <b>2/(jω+1)</b>."},
    {"step": "|H(ω)|", "points": 2,
     "detail": "|H(ω)| = 2/√(ω²+1)."},
    {"step": "∠H(ω)", "points": 2,
     "detail": "∠H(ω) = −arctan(ω)."},
    {"step": "최종 답", "points": 1, "highlight": True,
     "detail": "<b>H(ω) = 2/(jω+1), H(0)=2. (pole-zero 상쇄로 1차 시스템 등가)</b>"},
])


# ----- V4: [3] FT BW·진폭 변형 (워크시트 11주차 풍) -----
_V4_PROB3 = copy.deepcopy(PROBLEMS_V1[2])  # 기존 [3] 복사
_V4_PROB3["intro"] = (
    "그림 [Fig. Q3] 의 X(f), Y(f) 가 주어진다. "
    "<b>X(f) = rect(f/30) (진폭 3), Y(f) = rect((f−30)/20) + rect((f+30)/20) (진폭 2)</b>. "
    "<i>[워크시트 11주차 풍 변형 — BW·진폭 다름]</i>"
)
_V4_PROB3["solution"][0] = ("(a)", [
    {"step": "Scaling", "points": 2,
     "detail": "x(at) ↔ (1/|a|) X(f/a)."},
    {"step": "x(3t)", "points": 2,
     "detail": "진폭 3/3 = 1, BW |f| ≤ 45 Hz."},
    {"step": "y(2t)", "points": 2,
     "detail": "진폭 2/2 = 1, |f| ∈ [40, 80]."},
    {"step": "겹침 확인", "points": 1,
     "detail": "x(3t) [−45,45] 와 y(2t) [±40, ±80] — 일부 [40, 45] 겹침."},
    {"step": "최종 답", "points": 1, "highlight": True,
     "detail": "<b>전체 BW = 80</b> (y(2t)의 외곽)."},
])
_V4_PROB3["solution"][4] = ("(e)", [
    {"step": "Parseval", "points": 3,
     "detail": "E = ∫ |X(f)|² df."},
    {"step": "E<sub>x</sub>", "points": 3,
     "detail": "X(f)=rect(f/30)·3, |X|²=9, 폭=30. E<sub>x</sub> = 9·30 = 270."},
    {"step": "E<sub>y</sub>", "points": 3,
     "detail": "Y 두 rect 각 폭 20, |Y|²=4. E<sub>y</sub> = 4·40 = 160."},
    {"step": "단위 확인", "points": 2,
     "detail": "energy 단위 = (진폭)²·Hz."},
    {"step": "최종 답", "points": 1, "highlight": True,
     "detail": "<b>E<sub>x</sub> = 270, E<sub>y</sub> = 160.</b>"},
])


# ----- V5: [4] 샘플링 BW·fs 변형 + [5] pole 변형 (도전, 워크시트 12-13주차 풍) -----
_V5_PROB4 = copy.deepcopy(PROBLEMS_V1[3])
_V5_PROB4["intro"] = (
    "[Fig. Q4] <b>X(f) = rect(f/60) 즉 |f| ≤ 30 Hz 에서 1</b>. "
    "이상적 LPF H<sub>LPF</sub>(f) = rect(f/f<sub>s</sub>) 로 재구성. f<sub>s</sub> 는 샘플링 주파수. "
    "<i>[워크시트 12주차 풍 변형 — BW 30Hz]</i>"
)
_V5_PROB4["subs"] = [
    ("(a)", 6, "완전 재구성 최소 샘플링 주파수 f<sub>s,min</sub> 을 구하라."),
    ("(b)", 8, "f<sub>s</sub> = 120 Hz (over-sampling) 일 때 X̃(f) 와 X̂(f) 를 그려라."),
    ("(c)", 8, "f<sub>s</sub> = 60 Hz (Nyquist, critical) 일 때 X̃(f), X̂(f) 를 그려라."),
    ("(d)", 8, "f<sub>s</sub> = 40 Hz (under-sampling) 일 때 X̃(f), X̂(f) 를 그려라. <b>aliasing 영역 표시.</b>"),
    ("(e)", 10, "y(t) = x²(t) 의 완전 재구성 f<sub>s,min</sub> 과, f<sub>s</sub> = 90 Hz 일 때 Ỹ(f), Ŷ(f) 를 그려라."),
]
_V5_PROB4["solution"][0] = ("(a)", [
    {"step": "BW 식별", "points": 2,
     "detail": "X(f) = rect(f/60) → BW = 30 Hz."},
    {"step": "Nyquist", "points": 2,
     "detail": "f<sub>s</sub> ≥ 2·30 = 60 Hz."},
    {"step": "최종 답", "points": 2, "highlight": True,
     "detail": "<b>f<sub>s,min</sub> = 60 Hz.</b>"},
])
_V5_PROB4["solution"][4] = ("(e)", [
    {"step": "x² → BW 2배", "points": 3,
     "detail": "Y(f) = X∗X, BW<sub>y</sub> = 2·30 = 60 Hz."},
    {"step": "f<sub>s,min</sub>", "points": 2,
     "detail": "= 2·60 = 120 Hz."},
    {"step": "f<sub>s</sub>=90 판정", "points": 2,
     "detail": "90 &lt; 120 → aliasing 발생."},
    {"step": "Ỹ(f) 복제", "points": 2,
     "detail": "±90 간격 복제, |f|&lt;30 영역 겹침."},
    {"step": "최종 답", "points": 1, "highlight": True,
     "detail": "<b>f<sub>s,min</sub> = 120 Hz, fs=90일 때 aliasing.</b>"},
])

_V5_PROB5 = copy.deepcopy(PROBLEMS_V1[4])
_V5_PROB5["intro"] = (
    "Laplace 변환과 역변환을 사용하여 다음 물음에 답하라. "
    "<i>[워크시트 13주차 풍 — pole 위치 다름]</i>"
)
_V5_PROB5["subs"][1] = ("(b)", 8,
    "H(s) = (3s + 18) / (s² + 4s + 13) 의 pole 과 zero 를 구하고 s-plane 에 도시하라.")
_V5_PROB5["subs"][2] = ("(c)", 12,
    "위 H(s) 의 inverse Laplace transform 을 A e<sup>−αt</sup> cos(ω<sub>0</sub>t + θ) u(t) 형태로 구하라.")
_V5_PROB5["solution"][1] = ("(b)", [
    {"step": "Zero", "points": 2,
     "detail": "3s + 18 = 0 → s = -6."},
    {"step": "Pole", "points": 4,
     "detail": "s² + 4s + 13 = 0. 판별식 = 16-52 = -36. s = (-4±j6)/2 = <b>-2±j3</b>."},
    {"step": "s-plane", "points": 2,
     "detail": "Zero 'o' @ (-6, 0), pole 'x' @ (-2, ±3). 좌반평면 → 안정."},
    {"step": "최종 답", "points": 0, "highlight": True,
     "detail": "<b>Zero: s=-6. Poles: s=-2±j3.</b>"},
])
_V5_PROB5["solution"][2] = ("(c)", [
    {"step": "완성형", "points": 2,
     "detail": "s²+4s+13 = (s+2)² + 9 = (s+2)² + 3². a=2, ω=3."},
    {"step": "분자 분해", "points": 3,
     "detail": "3s+18 = 3(s+2) + 12 = 3(s+2) + 4·3."},
    {"step": "역변환", "points": 3,
     "detail": "h(t) = 3 e<sup>-2t</sup>cos(3t) + 4 e<sup>-2t</sup>sin(3t)."},
    {"step": "R cos(·+θ) 합성", "points": 3,
     "detail": "R = √(9+16) = 5, θ = -arctan(4/3)."},
    {"step": "최종 답", "points": 1, "highlight": True,
     "detail": "<b>h(t) = 5 e<sup>-2t</sup> cos(3t - arctan(4/3)) u(t).</b>"},
])


def _make_variant(base, overrides):
    """base PROBLEMS list에서 num matching dict를 overrides로 교체.
    부록 [6α], [6β]는 제거 (V2~V5는 5문항 only)."""
    base_no_appendix = _drop_appendix(base)
    out = []
    for prob in base_no_appendix:
        if prob["num"] in overrides:
            out.append(overrides[prob["num"]])
        else:
            out.append(copy.deepcopy(prob))
    return out


# DEPRECATED — _make_variant 결과는 더 이상 사용하지 않음.
# PROBLEMS_V2/V3은 위에서 직접 정의, V4/V5는 다음 응답에서 재작성.


# VERSIONS: (id, problems, subtitle, variant_nums)
# variant_nums = 표지·페이지 헤더에 ★ 표시 (각 v 차별축은 부제로 통합 명시)
VERSIONS = [
    ("v1", PROBLEMS_V1,
     "v1 — 표준 (시나리오 B: 5문항 + 부록, 종합과제 100%)", set()),
    ("v2", PROBLEMS_V2,
     "v2 — 진도고사1 형식 (4문항 68분 209점, 신호 표현·증명·복소수·line spectrum)",
     set()),
    ("v3", PROBLEMS_V3,
     "v3 — 시각화 중심 (5문항, 모든 sub-q가 도시·plot 강조)", set()),
    ("v4", PROBLEMS_V4,
     "v4 — (작성 예정) 계산 정확도 + 워크시트 25% (5문항)", set()),
    ("v5", PROBLEMS_V5,
     "v5 — (작성 예정) 증명·유도 + 변별형 (5문항)", set()),
]


# =====================================================
# 4. PDF 빌드 — 문제지
# =====================================================

# landscape A4 본문 영역 (좌우 마진 2cm, 상하 마진 1.5cm 기준):
#   가로 25.7cm, 세로 18cm
LANDSCAPE_BODY_W = 25.7 * cm
PROBLEM_COL_W = 22 * cm   # 문항 텍스트 컬럼
SCORE_COL_W = 3 * cm      # +점수 박스 컬럼


def build_problem_pdf(problems, out_path, version_id=None, variant_nums=None):
    """A4 landscape, 표지 1p + 하위문항당 1p + 추가 풀이 공간 2p.

    Args:
        version_id: "v1", "v2", ... (표지·헤더·문항 페이지에 표시)
        variant_nums: 이 버전에서 변형된 문항 번호 set (e.g., {1} 또는 {4, 5})
    """
    doc = SimpleDocTemplate(
        str(out_path), pagesize=landscape(A4),
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=1.5*cm, bottomMargin=1.5*cm,
        title=f"진도고사2 예측 — 문제지 {version_id or ''}".strip(),
        author="신호및시스템",
    )
    story = []
    # 1. 표지 페이지
    story.extend(_build_cover_page(problems, version_id=version_id,
                                    variant_nums=variant_nums))
    story.append(PageBreak())
    # 2. 하위문항 페이지 (각 하위문항이 자기 페이지를 차지)
    n_problems = len(problems)
    variant_nums = variant_nums or set()
    for p_idx, prob in enumerate(problems):
        n_subs = len(prob["subs"])
        is_variant = prob["num"] in variant_nums
        for s_idx, sub in enumerate(prob["subs"]):
            story.extend(_build_subquestion_page(
                prob, sub, sub_idx=s_idx, total_subs=n_subs,
                version_id=version_id, is_variant=is_variant))
            is_very_last = (p_idx == n_problems - 1 and
                            s_idx == n_subs - 1)
            if not is_very_last:
                story.append(PageBreak())
    # 3. 추가 풀이 공간 2장
    for n in (1, 2):
        story.append(PageBreak())
        story.extend(_build_blank_practice_page(n))
    doc.build(story)


def _build_cover_page(problems, version_id=None, variant_nums=None):
    """표지: 헤더 + 고지 + 공통 채점 지시 + 문항 목차.

    version_id: 표지 헤더 가운데에 "v1", "v2" 등 표시.
    variant_nums: 문항 목차에 "★ 변형" 라벨로 표시.
    """
    variant_nums = variant_nums or set()
    items = []
    # 헤더 — 가운데에 version id 큰 글씨로
    version_label = f"진도고사 2 (예측 — <font color='#c0392b'><b>{version_id.upper()}</b></font>)" \
        if version_id else "진도고사 2 (예측)"
    header_tbl = Table(
        [[Paragraph("Signals & Systems", S_HEADER),
          Paragraph(version_label, S_HEADER),
          Paragraph("Jun. 2026", S_HEADER)]],
        colWidths=[9*cm, 8*cm, 8*cm],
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
    # 고지
    items.append(Paragraph(
        "본 문제는 종합과제3·4 및 진도고사1 패턴을 기반으로 한 <b>예측 문제</b>입니다. "
        "실제 시험 출제와 다를 수 있으며, 학습 대비 자료로만 사용하시기 바랍니다.",
        S_NOTICE,
    ))
    # 공통 채점 지시
    items.append(Paragraph(
        "<b>공통 채점 지시.</b> "
        "(1) 최소한의 풀이과정이 기재되지 않으면 정답으로 인정하지 아니함. "
        "(2) 모든 phase 값은 −π ≤ θ &lt; π 또는 −π ≤ θ ≤ π 범위로 표기. "
        "(3) 증명 문항은 단계별 유도 없이는 부분점수 인정 불가. "
        "(4) 수치 답은 과정과 함께, 식 답은 변환 단계 명시.",
        S_NOTICE,
    ))
    items.append(Spacer(1, 0.5*cm))
    # 문항 목차
    items.append(Paragraph("【문항 목차】", S_TOC_TITLE))
    total_score = 0
    time_min, time_max = 0, 0
    for prob in problems:
        # title 끝의 "— 부록" 중복 표기 제거하고 TOC suffix로 통합
        title_clean = prob["title"].replace(" — 부록", "")
        suffix = "  [부록]" if str(prob["num"]).startswith("6") else ""
        # 변형 문항은 빨간색 ★ 라벨
        variant_tag = (" <font color='#c0392b'><b>★ 변형</b></font>"
                       if prob["num"] in variant_nums else "")
        items.append(Paragraph(
            f"<b>[{prob['num']}]</b> ({prob['time']}, {prob['total']}점) "
            f"{title_clean}{suffix}{variant_tag}",
            S_TOC,
        ))
        total_score += prob["total"]
        # "20~22분" 또는 "18분" 파싱
        t = prob["time"].replace("분", "")
        if "~" in t:
            lo, hi = t.split("~")
            time_min += int(lo); time_max += int(hi)
        else:
            time_min += int(t); time_max += int(t)
    items.append(Spacer(1, 0.3*cm))
    items.append(Paragraph(
        f"<b>총점</b> {total_score}점,  "
        f"<b>권장 시간</b> {time_min}~{time_max}분",
        S_TOC_TITLE,
    ))
    # 인쇄 가이드
    items.append(Spacer(1, 0.4*cm))
    items.append(Paragraph(
        "<b>인쇄 안내.</b> 문제지는 하위문항(a)/(b)/(c)... 별로 페이지가 분리되어 있으며, "
        "공통 부분(제목·intro·그림)은 모든 하위문항 페이지에 반복 표시됩니다. "
        "<b>총 약 33페이지 (양면 인쇄 권장: 16~17장).</b> 풀이 공간 부족 시 마지막 "
        "「추가 풀이 공간」 페이지를 활용하세요.",
        S_NOTICE,
    ))
    return items


def _build_subquestion_page(prob, sub, sub_idx, total_subs,
                            version_id=None, is_variant=False):
    """단일 하위문항 페이지 — 공통 부분(제목·intro·그림)을 반복 표시.

    Args:
        prob: PROBLEMS dict 단일 항목.
        sub: (label, score, text) 튜플.
        sub_idx: 0-based 하위문항 index.
        total_subs: 이 문항의 전체 하위문항 수.
        version_id: "v1"~"v5", 페이지 헤더 우측에 표시.
        is_variant: True면 빨간색 "★ 변형" 라벨 추가.
    """
    items = []
    label, score, text = sub
    # 1. 문항 제목 행 + 우측 진행 표시 (+ version + 변형 라벨)
    version_tag = f"<font color='#888'>[{version_id.upper()}]</font> " if version_id else ""
    variant_tag = " <font color='#c0392b'><b>★ 변형</b></font>" if is_variant else ""
    progress = f"{version_tag}<b>{label}</b> / 총 {total_subs}문항{variant_tag}"
    title_row = Table(
        [[Paragraph(f"[{prob['num']}] ({prob['time']}, {prob['total']}점) {prob['title']}",
                    S_PROB_TITLE),
          Paragraph(progress, S_PROGRESS)]],
        colWidths=[19*cm, 6*cm],   # 진행 표시는 줄바꿈 방지 위해 6cm
    )
    title_row.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
    items.append(title_row)
    # 2. 공통 intro
    items.append(Paragraph(prob["intro"], S_PROB_BODY))
    # 3. 공통 그림 (있다면 반복)
    has_image = bool(prob.get("image"))
    if has_image:
        img_path = TEMP / prob["image"]
        if img_path.exists():
            items.append(Spacer(1, 0.15*cm))
            items.append(Image(str(img_path), width=10*cm, height=3.3*cm,
                               kind="proportional"))
            items.append(Spacer(1, 0.15*cm))
    # 4. 공통/하위문항 구분선 (0.5pt 회색 가로선)
    items.append(Spacer(1, 0.2*cm))
    items.append(HRFlowable(width="100%", thickness=0.5,
                            color=HexColor("#999"), spaceBefore=0, spaceAfter=0))
    items.append(Spacer(1, 0.3*cm))
    # 5. 의존성 hint (depends dict가 있고 현재 label이 포함된 경우)
    depends = prob.get("depends", {})
    if label in depends:
        items.append(Paragraph(
            f"<b>참조.</b> {depends[label]}", S_DEPENDS,
        ))
    # 6. 현재 하위문항 (크게 강조)
    sub_row = Table(
        [[Paragraph(f"<b>{label}</b> ({score}점) {text}", S_SUB_LARGE),
          Paragraph(f"+{score}", S_SCORE)]],
        colWidths=[22*cm, 3*cm],   # 점수 박스는 3cm 유지
    )
    sub_row.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
    items.append(sub_row)
    return items


def _build_blank_practice_page(n):
    """추가 풀이 공간 페이지 (헤더만 있는 빈 페이지)."""
    items = []
    items.append(Spacer(1, 0.5*cm))
    items.append(Paragraph(
        f"【추가 풀이 공간 — {n}】", S_BLANK_HEADER,
    ))
    return items


def _build_sol_block(prob, label):
    """해설 dict에서 label 매칭되는 step list 추출."""
    if "solution" not in prob:
        return []
    for sol_label, steps in prob["solution"]:
        if sol_label == label:
            out = [Paragraph("<b>Sol)</b>", S_SOL_LABEL)]
            for i, step in enumerate(steps, 1):
                out.append(Paragraph(f"({i}) {step}", S_SOL_STEP))
            return out
    return []


# =====================================================
# 5. PDF 빌드 — 해설지
# =====================================================

def _validate_score_sums(problems):
    """각 sub-q의 step points 합산이 sub score와 일치하는지 검증."""
    errors = []
    for prob in problems:
        for sub, sol_pair in zip(prob["subs"], prob.get("solution", [])):
            label, score, _ = sub
            sol_label, steps = sol_pair
            if label != sol_label:
                errors.append(f"[{prob['num']}] sub/sol label mismatch: "
                              f"{label} vs {sol_label}")
                continue
            if not steps:
                errors.append(f"[{prob['num']}] {label}: solution steps 비어 있음")
                continue
            if not isinstance(steps[0], dict):
                errors.append(f"[{prob['num']}] {label}: solution 은 dict list 형식이어야 함 (str deprecated)")
                continue
            total = sum(s.get("points", 0) for s in steps)
            if total != score:
                errors.append(f"[{prob['num']}] {label}: step 합 {total} ≠ sub score {score}")
    return errors


def _build_sol_cheatsheet_page():
    """해설지 p.1 — step별 공식 + 부호 함정 경고 (학습계획 cheatsheet와 차별화)."""
    items = []
    items.append(Paragraph(
        "진도고사 2 — Step별 자주 쓰이는 공식 + 부호 함정 경고",
        S_HEADER))
    items.append(Spacer(1, 0.2*cm))
    items.append(Paragraph(
        "각 문항 풀이 중 즉시 참조 가능한 공식과, 실제 채점에서 학생이 자주 깎이는 "
        "<b>부호·범위 함정</b>을 한 페이지에 정리.",
        S_PROB_BODY,
    ))
    items.append(Spacer(1, 0.3*cm))
    # 1. FS 분해
    items.append(Paragraph("【FS 분해 (Step 변환공식)】", S_FORMULA_TITLE))
    items.append(Paragraph(
        "cos(at+θ) = ½ e<sup>jθ</sup>e<sup>jat</sup> + ½ e<sup>−jθ</sup>e<sup>−jat</sup>",
        S_FORMULA))
    items.append(Paragraph(
        "c<sub>+k</sub> = ½ A e<sup>+jθ</sup>,  c<sub>−k</sub> = ½ A e<sup>−jθ</sup>",
        S_FORMULA))
    items.append(Paragraph(
        "함정: cos 항 진폭 A가 <b>음수</b>이면 → phase에 ±π 추가 (예: −8 cos(... + π/2) → ∠c=−π/2 not +π/2).",
        S_TRAP))
    # 2. Parseval
    items.append(Paragraph("【Parseval】", S_FORMULA_TITLE))
    items.append(Paragraph(
        "주기: P = Σ |c<sub>k</sub>|² = (1/T)∫<sub>T</sub>|x|²dt",
        S_FORMULA))
    items.append(Paragraph(
        "비주기: E = ∫ |X(f)|² df  (T 분모 없음, 단위 다름)",
        S_FORMULA))
    items.append(Paragraph(
        "함정: k=0 단일항, k≠0은 2배 (±k 양쪽). 평균전력과 에너지 혼동 금지.",
        S_TRAP))
    # 3. FT 6 성질
    items.append(Paragraph("【FT 6 성질】", S_FORMULA_TITLE))
    items.append(Paragraph(
        "scaling: x(at) ↔ (1/|a|) X(f/a) | shift: x(t−t₀) ↔ X(f) e<sup>−j2πf t₀</sup>",
        S_FORMULA))
    items.append(Paragraph(
        "conv·product: x*y ↔ X·Y / x·y ↔ X*Y (양쪽 모두 BW = BW<sub>x</sub> + BW<sub>y</sub>)",
        S_FORMULA))
    items.append(Paragraph(
        "modulation: x·cos(2πf₀t) ↔ ½[X(f−f₀) + X(f+f₀)]",
        S_FORMULA))
    items.append(Paragraph(
        "함정: scaling에서 |a|는 진폭·BW 모두에 적용. shift는 phase 부호 −2πf t₀ (양수 t₀이면 음의 기울기).",
        S_TRAP))
    # 4. LTI
    items.append(Paragraph("【LTI 주파수응답】", S_FORMULA_TITLE))
    items.append(Paragraph(
        "ODE → jω 대입 → H(ω) = 분자다항/분모다항",
        S_FORMULA))
    items.append(Paragraph(
        "cos(ωt+θ) → |H(ω)| cos(ωt + θ + ∠H(ω))",
        S_FORMULA))
    items.append(Paragraph(
        "함정: ∠H 계산 시 분자·분모 phase 모두 누락 없이 합·차. arctan(ω/a) 형태로 일관 표기.",
        S_TRAP))
    # 5. Sampling
    items.append(Paragraph("【샘플링·재구성】", S_FORMULA_TITLE))
    items.append(Paragraph(
        "fs ≥ 2B (Nyquist). x²(t) → BW 2배. anti-aliasing LPF cut-off = fs/2.",
        S_FORMULA))
    items.append(Paragraph(
        "함정: BW와 fs,min 혼동. fs=2B는 critical (이론적), fs<2B는 aliasing.",
        S_TRAP))
    # 6. Laplace
    items.append(Paragraph("【Laplace + PFE】", S_FORMULA_TITLE))
    items.append(Paragraph(
        "ℒ{e<sup>−at</sup>u(t)} = 1/(s+a), ROC: Re(s) &gt; −a",
        S_FORMULA))
    items.append(Paragraph(
        "복소공액 pole (a ± jb): (s+a)² + b² → A cos + B sin = R cos(bt + θ), "
        "R = √(A² + B²), θ = −arctan(B/A)",
        S_FORMULA))
    items.append(Paragraph(
        "함정: PFE 시 분자 차수 ≥ 분모면 상수항 분리 필요. ROC 명시 누락 = 0점.",
        S_TRAP))
    # 7. RLC
    items.append(Paragraph("【RLC Phasor】", S_FORMULA_TITLE))
    items.append(Paragraph(
        "Z_R = R, Z_C = 1/(jωC), Z_L = jωL. 공진 ω₀ = 1/√(LC). 직렬: H = Z_out/ΣZ.",
        S_FORMULA))
    items.append(Paragraph(
        "함정: 크기 100배 이상 작은 성분 무시 조건. DC는 L 양단 출력 시 항상 0.",
        S_TRAP))
    # 8. AM
    items.append(Paragraph("【AM 변조/복조】", S_FORMULA_TITLE))
    items.append(Paragraph(
        "변조: x·cos(2πf₀t) ↔ ½[X(f−f₀) + X(f+f₀)]",
        S_FORMULA))
    items.append(Paragraph(
        "복조: ×cos → ±f₀ shift 추가 발생 (baseband + ±2f₀). LPF로 baseband 추출, HPF로 DC 제거.",
        S_FORMULA))
    items.append(Paragraph(
        "함정: AM with carrier ([1+x]·cos)에서 baseband에는 δ(f) + X(f) — 1은 DC 임펄스로 남음.",
        S_TRAP))
    items.append(PageBreak())
    return items


def build_solution_pdf(problems, out_path):
    """A4 landscape, 본문 가독성을 위해 좌우 마진 확대 (줄 길이 22cm 제한)."""
    doc = SimpleDocTemplate(
        str(out_path), pagesize=landscape(A4),
        leftMargin=3.85*cm, rightMargin=3.85*cm,   # 본문 폭 ≈ 22cm
        topMargin=1.5*cm, bottomMargin=1.5*cm,
        title="진도고사2 예측 — 해설", author="신호및시스템",
    )
    story = []
    # 0. 핵심 공식 + 부호 함정 페이지 (해설지 p.1)
    story.extend(_build_sol_cheatsheet_page())
    # 1. 헤더
    header_tbl = Table(
        [[Paragraph("Signals & Systems", S_HEADER),
          Paragraph("진도고사 2 (예측) — 해설", S_HEADER),
          Paragraph("Jun. 2026", S_HEADER)]],
        colWidths=[8*cm, 6*cm, 8*cm],
    )
    header_tbl.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("ALIGN", (0,0), (0,0), "LEFT"),
        ("ALIGN", (1,0), (1,0), "CENTER"),
        ("ALIGN", (2,0), (2,0), "RIGHT"),
    ]))
    story.append(header_tbl)
    story.append(Spacer(1, 0.2*cm))
    story.append(Paragraph(
        "본 해설은 진도고사2 예측 문제지의 풀이 단계 + 채점 키를 제공합니다. "
        "정답 자체보다 <b>풀이 단계의 흐름과 부분점수 분포</b>를 학습 목적으로 활용하세요.",
        S_NOTICE,
    ))
    for prob in problems:
        story.extend(_build_prob_with_solution(prob))
    doc.build(story)


def _build_prob_with_solution(prob):
    """문항당 1~2 페이지 자세한 해설 (step + detail + 점수 + 그림)."""
    items = []
    items.append(Paragraph(
        f"[{prob['num']}] ({prob['time']}, {prob['total']}점) {prob['title']}",
        S_PROB_TITLE))
    items.append(Paragraph(prob["intro"], S_PROB_BODY))
    # 공통 문제 정의 그림 (기존)
    if prob.get("image"):
        img_path = TEMP / prob["image"]
        if img_path.exists():
            items.append(Spacer(1, 0.1*cm))
            items.append(Image(str(img_path), width=10*cm, height=3.3*cm,
                               kind="proportional"))
            items.append(Spacer(1, 0.1*cm))
    sol_images = prob.get("sol_images", {})
    for sub in prob["subs"]:
        label, score, text = sub
        # 하위문항 헤더 (큰 글씨 + 점수)
        sub_row = Table(
            [[Paragraph(f"<b>{label}</b> ({score}점) {text}", S_SUB),
              Paragraph(f"+{score}", S_SCORE)]],
            colWidths=[19*cm, 3*cm],
        )
        sub_row.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
        items.append(sub_row)
        # Sol) 라벨
        items.append(Paragraph("<b>Sol)</b>", S_SOL_LABEL))
        # Step list — dict 형식 (str 호환 deprecated)
        sol_steps = _find_solution_steps(prob, label)
        for i, step in enumerate(sol_steps, 1):
            # solution 은 항상 dict list (str 호환 제거됨)
            if step.get("highlight"):
                # 최종 답 박스
                items.append(Paragraph(
                    f"<b>최종 답.</b> {step['detail']}",
                    S_SOL_FINAL,
                ))
            else:
                # Step N. 제목 + (P점) 우측 + detail
                step_row = Table(
                    [[Paragraph(f"<b>Step {i}.</b> {step['step']}",
                                S_SOL_STEP_TITLE),
                      Paragraph(f"({step['points']}점)", S_POINTS)]],
                    colWidths=[19*cm, 3*cm],
                )
                step_row.setStyle(TableStyle([
                    ("VALIGN", (0,0), (-1,-1), "TOP"),
                ]))
                items.append(step_row)
                items.append(Paragraph(step["detail"], S_SOL_DETAIL))
        # 해당 sub-q 그래프
        if label in sol_images:
            img_path = TEMP / sol_images[label]
            if img_path.exists():
                items.append(Spacer(1, 0.15*cm))
                items.append(Image(str(img_path), width=14*cm, height=6*cm,
                                   kind="proportional"))
                items.append(Spacer(1, 0.15*cm))
    # 채점 키
    if prob.get("key"):
        items.append(Paragraph(f"<b>채점 키.</b> {prob['key']}", S_KEY))
    # 문항 사이 페이지 분리
    items.append(PageBreak())
    return items


def _find_solution_steps(prob, label):
    """solution dict에서 label 매칭되는 step list 추출."""
    if "solution" not in prob:
        return []
    for sol_label, steps in prob["solution"]:
        if sol_label == label:
            return steps
    return []


# =====================================================
# 6. 검증
# =====================================================

def verify_pdf(path, expected_keywords, label, expected_pages=None):
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    n_pages = len(reader.pages)
    text = "\n".join(p.extract_text() or "" for p in reader.pages)
    missing = [kw for kw in expected_keywords if kw not in text]
    print(f"  [{label}] 페이지 수: {n_pages}, 크기: {path.stat().st_size/1024:.1f} KB")
    if missing:
        print(f"  [{label}] WARNING — 누락 키워드: {missing}")
    else:
        print(f"  [{label}] OK — 모든 핵심 키워드 검출.")
    if expected_pages is not None:
        lo, hi = expected_pages
        if not (lo <= n_pages <= hi):
            print(f"  [{label}] WARNING — 페이지 수 budget [{lo}, {hi}] 벗어남 ({n_pages})")
        else:
            print(f"  [{label}] OK — 페이지 수 budget [{lo}, {hi}] 내.")
    return n_pages, len(missing) == 0


# =====================================================
# 7. main
# =====================================================

def _normalize_problems(problems):
    """모든 문자열 필드에 _fix_glyphs 적용."""
    for prob in problems:
        for k in ("title", "intro", "key"):
            if k in prob:
                prob[k] = _fix_glyphs(prob[k])
        prob["subs"] = [(lbl, sc, _fix_glyphs(txt)) for (lbl, sc, txt) in prob["subs"]]
        if "solution" in prob:
            new_sol = []
            for lbl, steps in prob["solution"]:
                new_sol.append((lbl, [_fix_glyphs(s) for s in steps]))
            prob["solution"] = new_sol
    return problems


def main():
    print("=== 진도고사2 예측 PDF 생성 시작 ===")
    print("0) 글리프 정규화 (5개 버전)...")
    for v_id, probs, _, _ in VERSIONS:
        _normalize_problems(probs)
    print("   OK")
    print("1) 그래프 생성...")
    # 문제 정의 그림 (4장)
    make_fig_q3_xy()
    make_fig_q4_xf()
    make_fig_q6a_rlc()
    make_fig_q6b_message()
    # 해설 그래프 (9장)
    make_sol_q1_b_linespectrum()
    make_sol_q3_a_scaling()
    make_sol_q3_b_conv()
    make_sol_q3_c_product()
    make_sol_q4_b_oversampling()
    make_sol_q4_d_aliasing()
    make_sol_q4_e_xsquared()
    make_sol_q5_b_polezero()
    make_sol_q6b_amseq()
    print("   OK — 문제정의 4장 + 해설 9장 = 13장 PNG 생성")
    # 점수 합산 검증 (모든 버전)
    print("1.5) 점수 합산 검증 (5개 버전)...")
    any_error = False
    for v_id, probs, _, _ in VERSIONS:
        errors = _validate_score_sums(probs)
        if errors:
            any_error = True
            for e in errors:
                print(f"   ERROR [{v_id}] — {e}")
    if any_error:
        raise SystemExit("점수 합산 불일치 — solution dict 수정 필요")
    print("   OK — 모든 버전의 step points 합 일치")

    # 5개 버전 빌드 (try/except로 한 개 실패해도 나머지 진행)
    build_summary = []
    for v_id, probs, subtitle, variant_nums in VERSIONS:
        prob_pdf = OUT_DIR / f"진도고사2_예측_{v_id}.pdf"
        sol_pdf = OUT_DIR / f"진도고사2_예측_{v_id}_답.pdf"
        # 문제지
        print(f"2-{v_id}) 문제지 PDF 생성 [{subtitle}]...")
        try:
            build_problem_pdf(probs, prob_pdf,
                              version_id=v_id, variant_nums=variant_nums)
            print(f"   OK — {prob_pdf.name}")
        except Exception as e:
            print(f"   ERROR — {prob_pdf.name}: {e}")
            build_summary.append((v_id, "FAIL-prob"))
            continue
        # 해설지
        print(f"3-{v_id}) 해설지 PDF 생성...")
        try:
            build_solution_pdf(probs, sol_pdf)
            print(f"   OK — {sol_pdf.name}")
        except Exception as e:
            print(f"   ERROR — {sol_pdf.name}: {e}")
            build_summary.append((v_id, "FAIL-sol"))
            continue
        build_summary.append((v_id, "OK"))

    # 검증
    print("4) 검증 (5개 버전)...")
    prob_keys_v1 = ["[1]", "[2]", "[3]", "[4]", "[5]", "[6α]", "[6β]",
                    "문항 목차", "추가 풀이 공간", "참조"]
    prob_keys_v2plus = ["[1]", "[2]", "[3]", "[4]", "[5]",
                       "문항 목차", "추가 풀이 공간", "워크시트"]
    sol_keys = ["[1]", "[2]", "[3]", "[4]", "[5]", "Sol)", "Step", "최종 답"]
    # v1: 33p (표지 1 + 7문항 30 sub + 풀이 2), v2~v5: 약 24p (표지 1 + 5문항 23 sub + 풀이 2)
    for v_id, status in build_summary:
        if status != "OK":
            continue
        prob_pdf = OUT_DIR / f"진도고사2_예측_{v_id}.pdf"
        sol_pdf = OUT_DIR / f"진도고사2_예측_{v_id}_답.pdf"
        if v_id == "v1":
            verify_pdf(prob_pdf, prob_keys_v1, f"{v_id} 문제지",
                       expected_pages=(30, 36))
            verify_pdf(sol_pdf, sol_keys, f"{v_id} 해설지",
                       expected_pages=(12, 24))
        else:
            verify_pdf(prob_pdf, prob_keys_v2plus, f"{v_id} 문제지",
                       expected_pages=(20, 30))
            verify_pdf(sol_pdf, sol_keys, f"{v_id} 해설지",
                       expected_pages=(8, 20))

    print("=== 완료 ===")
    print("빌드 요약:")
    for v_id, status in build_summary:
        print(f"  {v_id}: {status}")


if __name__ == "__main__":
    main()
