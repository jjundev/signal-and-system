# -*- coding: utf-8 -*-
"""
진도고사2_학습계획.md → 진도고사2_학습계획.pdf 변환 스크립트.

generate_jindo2.py의 폰트·글리프 정규화 로직 재사용.
간단한 마크다운 파서 (제목 / 표 / 코드블록 / 리스트 / 굵게 / 인용)로
reportlab Flowable 시퀀스를 생성.
"""

import re
import unicodedata
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether, Preformatted,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


# ---------- 경로 ----------
ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
MD_PATH = ROOT / "진도고사" / "진도고사2_학습계획.md"
PDF_PATH = ROOT / "진도고사" / "진도고사2_학습계획.pdf"

# ---------- 폰트 ----------
pdfmetrics.registerFont(TTFont("Malgun", r"C:\Windows\Fonts\malgun.ttf"))
pdfmetrics.registerFont(TTFont("MalgunBd", r"C:\Windows\Fonts\malgunbd.ttf"))
pdfmetrics.registerFont(TTFont("Consolas", r"C:\Windows\Fonts\consola.ttf"))


# ---------- 글리프 정규화 (NFD) ----------
def fix_glyphs(s):
    if not isinstance(s, str):
        return s
    out = unicodedata.normalize("NFD", s)
    out = out.replace("̃", "~").replace("̂", "^")
    out = "".join(ch for ch in out
                  if not (0x0300 <= ord(ch) <= 0x036F))
    out = unicodedata.normalize("NFC", out)
    # 단일문자 치환 — 맑은 고딕 미지원 글리프
    for k, v in [
        ("−", "-"),       # − minus → ASCII
        ("∗", "*"),       # ∗ → ASCII
        ("✗", "×"),       # ✗ ballot X (Malgun 미지원) → × multiplication (CJK 지원)
        ("✓", "○"),       # ✓ check (Malgun 미지원) → ○ large circle (CJK 지원)
        ("✕", "×"),       # ✕ heavy ballot X (도 미지원) → ×
        ("✔", "○"),       # ✔ heavy check → ○
    ]:
        out = out.replace(k, v)
    return out


# ---------- 스타일 ----------
STYLES = getSampleStyleSheet()

S_H1 = ParagraphStyle(
    "H1", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=18, leading=24, spaceBefore=6, spaceAfter=10,
    textColor=HexColor("#003366"),
)
S_H2 = ParagraphStyle(
    "H2", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=14, leading=20, spaceBefore=14, spaceAfter=6,
    textColor=HexColor("#005599"),
    borderPadding=(0, 0, 4, 0),
)
S_H3 = ParagraphStyle(
    "H3", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=12, leading=16, spaceBefore=10, spaceAfter=4,
    textColor=HexColor("#0a7"),
)
S_BODY = ParagraphStyle(
    "Body", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=10, leading=14, spaceAfter=4,
)
S_LIST = ParagraphStyle(
    "List", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=10, leading=14, leftIndent=14, bulletIndent=4, spaceAfter=2,
)
S_QUOTE = ParagraphStyle(
    "Quote", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=10, leading=14, leftIndent=10, spaceAfter=6,
    textColor=HexColor("#444"),
    borderColor=HexColor("#bbb"), borderWidth=0,
    backColor=HexColor("#f4f4f4"), borderPadding=6,
)
S_CODE = ParagraphStyle(
    "Code", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=9, leading=12,
    backColor=HexColor("#f4f4f4"), borderPadding=6,
    borderColor=HexColor("#ccc"), borderWidth=0.3,
    textColor=HexColor("#222"),
)
S_TABLE_HDR = ParagraphStyle(
    "TableHdr", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=9.5, leading=12, alignment=0,
)
S_TABLE_CELL = ParagraphStyle(
    "TableCell", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=9.5, leading=12,
)


# ---------- 인라인 마크다운 변환 ----------
def md_inline(text):
    """마크다운 인라인 (**bold**, `code`, [link](url)) → reportlab XML."""
    text = fix_glyphs(text)
    # XML 특수문자 escape
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # **bold**
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    # `code` — Consolas는 한글 글리프 없으므로 본문 폰트 + 색·배경만 강조
    text = re.sub(r"`([^`]+?)`",
                  r'<font color="#660000" backColor="#f0f0f0">\1</font>',
                  text)
    return text


# ---------- 마크다운 → Flowables ----------
def parse_md(md_text):
    lines = md_text.split("\n")
    flowables = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # 1. 코드블록 ```
        if stripped.startswith("```"):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(fix_glyphs(lines[i]))
                i += 1
            code_text = "\n".join(code_lines)
            flowables.append(Preformatted(code_text, S_CODE))
            flowables.append(Spacer(1, 0.2*cm))
            i += 1
            continue

        # 2. 헤딩
        m = re.match(r"^(#{1,3})\s+(.+)$", stripped)
        if m:
            level = len(m.group(1))
            text = md_inline(m.group(2))
            style = {1: S_H1, 2: S_H2, 3: S_H3}[level]
            flowables.append(Paragraph(text, style))
            i += 1
            continue

        # 3. 표 (| ... | ... |)
        if stripped.startswith("|") and stripped.endswith("|"):
            table_lines = []
            while (i < len(lines) and lines[i].strip().startswith("|")
                   and lines[i].strip().endswith("|")):
                table_lines.append(lines[i].strip())
                i += 1
            tbl = build_table(table_lines)
            if tbl is not None:
                flowables.append(tbl)
                flowables.append(Spacer(1, 0.2*cm))
            continue

        # 4. blockquote (>)
        if stripped.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            quote_text = " ".join(quote_lines)
            flowables.append(Paragraph(md_inline(quote_text), S_QUOTE))
            continue

        # 5. 리스트 (- 또는 숫자.)
        m_ul = re.match(r"^[-*]\s+(.+)$", stripped)
        m_ol = re.match(r"^(\d+)\.\s+(.+)$", stripped)
        if m_ul or m_ol:
            if m_ul:
                bullet = "•"
                content = m_ul.group(1)
            else:
                bullet = m_ol.group(1) + "."
                content = m_ol.group(2)
            flowables.append(Paragraph(
                f'<bullet>{bullet}</bullet> {md_inline(content)}',
                S_LIST,
            ))
            i += 1
            continue

        # 6. 수평선 ---
        if stripped == "---":
            flowables.append(Spacer(1, 0.3*cm))
            i += 1
            continue

        # 7. 빈 줄
        if not stripped:
            flowables.append(Spacer(1, 0.15*cm))
            i += 1
            continue

        # 8. 일반 본문
        flowables.append(Paragraph(md_inline(stripped), S_BODY))
        i += 1

    return flowables


def build_table(lines):
    """| a | b | / |---|---| / | x | y | 형식 파싱."""
    if len(lines) < 2:
        return None
    # 두 번째 줄은 separator
    rows = []
    for ln in lines:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        rows.append(cells)
    # separator 확인
    sep = rows[1]
    if not all(re.match(r"^:?-+:?$", c) for c in sep):
        # separator 없으면 모든 행 데이터로 처리
        header = rows[0]
        body = rows[1:]
    else:
        header = rows[0]
        body = rows[2:]
    n_cols = len(header)
    # 셀 너비: 17cm 분할
    col_w = 17.0 / n_cols * cm
    col_widths = [col_w] * n_cols
    # 셀 렌더링
    data = []
    data.append([Paragraph(md_inline(c), S_TABLE_HDR) for c in header])
    for row in body:
        # 부족한 cell 채우기
        while len(row) < n_cols:
            row.append("")
        data.append([Paragraph(md_inline(c), S_TABLE_CELL)
                     for c in row[:n_cols]])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#e8eef5")),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#888")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


# ---------- 메인 빌드 ----------
def build_pdf(md_path, pdf_path):
    md_text = md_path.read_text(encoding="utf-8")
    doc = SimpleDocTemplate(
        str(pdf_path), pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=1.5*cm, bottomMargin=1.5*cm,
        title="진도고사2 학습계획", author="신호및시스템",
    )
    story = parse_md(md_text)
    doc.build(story)


# ---------- 검증 ----------
def verify(path):
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    n_pages = len(reader.pages)
    text = "\n".join(p.extract_text() or "" for p in reader.pages)
    keywords = ["Day 1", "Day 6", "모의시험", "115분", "워밍업",
                "cheatsheet", "자신감 체크리스트", "시간 Budget"]
    missing = [k for k in keywords if k not in text]
    print(f"  페이지 수: {n_pages}, 크기: {path.stat().st_size/1024:.1f} KB")
    if missing:
        print(f"  WARNING — 누락 키워드: {missing}")
    else:
        print(f"  OK — 모든 핵심 키워드 검출.")


def main():
    print("=== 학습계획 PDF 생성 ===")
    print(f"  입력: {MD_PATH}")
    print(f"  출력: {PDF_PATH}")
    build_pdf(MD_PATH, PDF_PATH)
    print("  빌드 완료. 검증 중...")
    verify(PDF_PATH)
    print("=== 완료 ===")


if __name__ == "__main__":
    main()
