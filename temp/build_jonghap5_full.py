# -*- coding: utf-8 -*-
"""generated/ 진도고사5 통합본 — 종합과제5 전 39문항을 1번부터 순서대로 한 시험지에.

build_jonghap5_exams.py 의 조판 기계(폰트·스타일·그림·make_prob·_build_subpage)를
그대로 재사용하고, 표지(목차/안내)만 '발췌'가 아닌 '전 문항' 문구로 재작성한다.
테마 블록이 번호순으로 정렬돼 있어(A:1-12, B:13-19, C:20-27, D:28-34, E:35-39)
1->39 순서 그대로 두면 목차의 테마 구분이 자연스럽게 유지된다.

산출물: generated/진도고사5_전체_연습.pdf
의존성: reportlab, build_jonghap5_exams (동일 temp/ 폴더)
"""
import math

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Spacer, PageBreak, Table, TableStyle, Image,
)
from reportlab.platypus.flowables import HRFlowable

import build_jonghap5_exams as B   # 폰트·스타일·PROB·FIGMAP·make_prob 재사용
# 주의: 통합본은 시간·배점 미표시 → B._build_subpage 대신 아래 _build_subpage_noscore 사용

# 39문항 목차를 표지 1장에 담기 위한 컴팩트 스타일 (2단 배치)
S_TOC_C = ParagraphStyle("TOCc", parent=B.S_TOC, fontSize=8.7, leading=10.8,
                         leftIndent=10, spaceAfter=0)
S_THEME_C = ParagraphStyle("THc", parent=B.S_THEME, fontSize=10, leading=11.5,
                           spaceBefore=2, spaceAfter=1)


# ---------- 전 39문항을 번호순으로, 테마는 번호 블록으로 ----------
def theme_of(n):
    if n <= 12:
        return B.TA
    if n <= 19:
        return B.TB
    if n <= 27:
        return B.TC
    if n <= 34:
        return B.TD
    return B.TE


ITEMS = [(theme_of(n), n) for n in range(1, 40)]

VERSION = {
    "out": "진도고사5_전체_연습.pdf",
    "header": "진도고사 5 — 전 문항 (1~39)",
}


# ---------- 통합본 표지 (B._build_cover 를 '전 문항' 문구로 재작성) ----------
def build_cover(probs):
    items = []
    n_pages = 1 + sum(len(p["subs"]) for p in probs) + 2
    n_sheets = math.ceil(n_pages / 2)
    header_tbl = Table(
        [[B._P("Signals &amp; Systems", B.S_HEADER),
          B._P(f"{VERSION['header']} (종합과제5 "
               f"<font color='#c0392b'><b>전 문항 · 연습</b></font>)", B.S_HEADER),
          B._P("2026", B.S_HEADER)]],
        colWidths=[9 * cm, 11 * cm, 5 * cm])
    header_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (0, 0), "LEFT"), ("ALIGN", (1, 0), (1, 0), "CENTER"),
        ("ALIGN", (2, 0), (2, 0), "RIGHT"), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    items.append(header_tbl)
    items.append(Spacer(1, 0.2 * cm))
    items.append(B._P(
        "본 문제는 <b>종합과제5 전 39문항</b>을 원 번호 순서(1→39)대로 한 시험지에 묶은 "
        "<b>통합 연습본</b>입니다. 각 문항은 종합과제5 원본의 <b>번호를 그대로 사용</b>하며, "
        "풀이는 <font color='#1F3A93'><b>종합과제5_sol.pdf 의 동일 번호</b></font>를 참조하세요. "
        "(분량이 많으므로 1회 시험이 아니라 <b>전범위 점검·분할 응시용</b>으로 활용하세요.)",
        B.S_NOTICE))
    items.append(B._P(
        "<b>공통 채점 지시.</b> (1) 최소한의 풀이과정 없이는 정답 불인정. "
        "(2) 시간응답 문항은 영입력·영상태(또는 과도·정상) 분해를 명시. "
        "(3) 모든 위상(phase) 값은 -π ≤ θ &lt; π (또는 ≤ π) 범위로 표기. "
        "(4) 극·영점도(pole-zero) 및 plot 문항은 축·위치·크기 표기 없이는 부분점수 불가.",
        B.S_NOTICE))
    items.append(Spacer(1, 0.25 * cm))
    items.append(B._P("【문항 목차】 (테마 A~E · 전 39문항)", B.S_TOC_TITLE))
    left, right = [], []          # 좌단 A·B(1~19) / 우단 C·D·E(20~39)
    cur_l = cur_r = None
    for (theme, num), prob in zip(ITEMS, probs):
        line = B._P(f"<b>[{num}]</b> {prob['title']}", S_TOC_C)
        if num <= 19:
            if theme != cur_l:
                left.append(B._P(theme, S_THEME_C)); cur_l = theme
            left.append(line)
        else:
            if theme != cur_r:
                right.append(B._P(theme, S_THEME_C)); cur_r = theme
            right.append(line)
    toc_tbl = Table([[left, right]], colWidths=[12.6 * cm, 12.6 * cm])
    toc_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
    items.append(toc_tbl)
    items.append(Spacer(1, 0.2 * cm))
    items.append(B._P(
        f"<b>총 {n_pages}페이지</b> <font color='#555'>(양면 권장 {n_sheets}장, 소문항별 "
        f"페이지 분리·공통부 반복, 마지막 2면 추가 풀이 공간)</font>", B.S_TOC_TITLE))
    return items


# ---------- 통합본 소문항 페이지 (시간·배점 표시 제거판) ----------
def _build_subpage_noscore(prob, label, text, total_subs):
    """B._build_subpage 와 동일하나 제목의 (N분, N점) 태그와 우측 +배점 뱃지를 뺀다."""
    items = []
    progress = f"<b>[{prob['num']}]</b> {label or '·'} / 총 {total_subs}문항"
    title_row = Table(
        [[B._P(f"[{prob['num']}] {prob['title']}", B.S_PROB_TITLE),
          B._P(progress, B.S_PROGRESS)]], colWidths=[19 * cm, 6 * cm])
    title_row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    items.append(title_row)
    if prob["intro"]:
        items.append(B._P(prob["intro"], B.S_PROB_BODY))
    if prob.get("image"):
        img = B.FIG_DIR / prob["image"]
        if img.exists():
            items.append(Spacer(1, 0.12 * cm))
            items.append(Image(str(img), width=prob["image_w_cm"] * cm,
                               height=prob["image_h_cm"] * cm, kind="proportional"))
            items.append(Spacer(1, 0.12 * cm))
    items.append(Spacer(1, 0.2 * cm))
    items.append(HRFlowable(width="100%", thickness=0.5, color=HexColor("#999")))
    items.append(Spacer(1, 0.3 * cm))
    body = f"<b>{label}</b> {text}" if label else text
    items.append(B._P(body, B.S_SUB_LARGE))
    return items


def build_full():
    probs = [B.make_prob(num) for _, num in ITEMS]
    out_pdf = B.OUT_DIR / VERSION["out"]
    doc = SimpleDocTemplate(
        str(out_pdf), pagesize=landscape(A4),
        leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.5 * cm, bottomMargin=1.5 * cm,
        title="진도고사5 종합과제5 전문항 연습", author="신호및시스템")
    story = []
    story.extend(build_cover(probs))
    story.append(PageBreak())
    flat = [(p, lbl, txt) for p in probs for (lbl, txt) in p["subs"]]
    for i, (p, lbl, txt) in enumerate(flat):
        story.extend(_build_subpage_noscore(p, lbl, txt, len(p["subs"])))
        if i != len(flat) - 1:
            story.append(PageBreak())
    for n in (1, 2):
        story.append(PageBreak())
        story.extend([Spacer(1, 0.5 * cm), B._P(f"【추가 풀이 공간 — {n}】", B.S_BLANK_HEADER)])
    doc.build(story)
    return out_pdf, 1 + len(flat) + 2, sum(p["total"] for p in probs)


def main():
    missing = [f for (f, *_rest) in B.FIGMAP.values() if not (B.FIG_DIR / f).exists()]
    if missing:
        raise SystemExit(f"[ERROR] 누락된 그림: {missing} (먼저 crop_figs.py 실행)")
    out, n_pages, total = build_full()
    print(f"Generated: {out.name}  ({n_pages}p, {total}점, 문항 {len(ITEMS)}개)")


if __name__ == "__main__":
    main()
