# -*- coding: utf-8 -*-
"""
진도고사5_5일_공부계획.md → .pdf 변환.

generate_study_plan.py의 마크다운 파서·폰트 로직을 재사용하되,
- 위첨자/아래첨자 유니코드(e⁻²ᵗ, Ω₀ ...) → reportlab <super>/<sub> 태그 변환
- Malgun 미지원 글리프(이모지 등) 방어 치환 + fontTools cmap 사전 검사
를 추가.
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
MD_PATH = ROOT / "generated" / "진도고사5_5일_공부계획.md"
PDF_PATH = ROOT / "generated" / "진도고사5_5일_공부계획.pdf"

# ---------- 폰트 ----------
pdfmetrics.registerFont(TTFont("Malgun", r"C:\Windows\Fonts\malgun.ttf"))
pdfmetrics.registerFont(TTFont("MalgunBd", r"C:\Windows\Fonts\malgunbd.ttf"))


# ---------- 위/아래 첨자 매핑 ----------
SUP_MAP = {
    '⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9',
    '⁻':'-','⁺':'+','⁼':'=','⁽':'(','⁾':')','ⁿ':'n','ⁱ':'i',
    'ᵃ':'a','ᵇ':'b','ᶜ':'c','ᵈ':'d','ᵉ':'e','ᶠ':'f','ᵍ':'g','ʰ':'h','ʲ':'j','ᵏ':'k',
    'ˡ':'l','ᵐ':'m','ᵒ':'o','ᵖ':'p','ʳ':'r','ˢ':'s','ᵗ':'t','ᵘ':'u','ᵛ':'v','ʷ':'w','ˣ':'x','ʸ':'y','ᶻ':'z',
}
SUB_MAP = {
    '₀':'0','₁':'1','₂':'2','₃':'3','₄':'4','₅':'5','₆':'6','₇':'7','₈':'8','₉':'9',
    '₊':'+','₋':'-','₌':'=','₍':'(','₎':')',
    'ₐ':'a','ₑ':'e','ₒ':'o','ₓ':'x','ₕ':'h','ₖ':'k','ₗ':'l','ₘ':'m','ₙ':'n','ₚ':'p','ₛ':'s','ₜ':'t',
}


def conv_super_sub(text):
    """연속된 위/아래첨자 유니코드 런을 <super>/<sub>...로 묶어 변환."""
    out, i, n = [], 0, len(text)
    while i < n:
        ch = text[i]
        if ch in SUP_MAP:
            run = []
            while i < n and text[i] in SUP_MAP:
                run.append(SUP_MAP[text[i]]); i += 1
            out.append("<super>" + "".join(run) + "</super>")
        elif ch in SUB_MAP:
            run = []
            while i < n and text[i] in SUB_MAP:
                run.append(SUB_MAP[text[i]]); i += 1
            out.append("<sub>" + "".join(run) + "</sub>")
        else:
            out.append(ch); i += 1
    return "".join(out)


def strip_super_sub(text):
    """글리프 검사용: 첨자를 base 문자로 평탄화."""
    return "".join(SUP_MAP.get(c, SUB_MAP.get(c, c)) for c in text)


# ---------- 글리프 정규화 ----------
def fix_glyphs(s):
    if not isinstance(s, str):
        return s
    out = unicodedata.normalize("NFD", s)
    out = out.replace("̃", "~").replace("̂", "^")
    out = "".join(ch for ch in out if not (0x0300 <= ord(ch) <= 0x036F))
    out = unicodedata.normalize("NFC", out)
    for k, v in [
        ("−", "-"),       # 마이너스 기호 → ASCII
        ("∗", "*"),
        ("️", ""),   # 이모지 variation selector 제거
        ("🔁", "▶"), ("🔗", ""), ("⚠", "※"),  # 방어: 이모지 → Malgun 안전 기호
        ("✗", "×"), ("✓", "○"), ("✕", "×"), ("✔", "○"),
    ]:
        out = out.replace(k, v)
    return out


# ---------- 스타일 ----------
STYLES = getSampleStyleSheet()
S_H1 = ParagraphStyle("H1", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=19, leading=25, spaceBefore=4, spaceAfter=10, textColor=HexColor("#003366"))
S_H2 = ParagraphStyle("H2", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=14, leading=20, spaceBefore=15, spaceAfter=6, textColor=HexColor("#005599"))
S_H3 = ParagraphStyle("H3", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=12, leading=16, spaceBefore=10, spaceAfter=4, textColor=HexColor("#0a7"))
S_BODY = ParagraphStyle("Body", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=10, leading=15, spaceAfter=4)
S_LIST = ParagraphStyle("List", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=10, leading=15, leftIndent=14, bulletIndent=4, spaceAfter=3)
S_QUOTE = ParagraphStyle("Quote", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=10, leading=15, leftIndent=10, spaceAfter=6, textColor=HexColor("#333"),
    backColor=HexColor("#eef3f8"), borderPadding=8)
S_TABLE_HDR = ParagraphStyle("TableHdr", parent=STYLES["Normal"], fontName="MalgunBd",
    fontSize=9.5, leading=12, alignment=0)
S_TABLE_CELL = ParagraphStyle("TableCell", parent=STYLES["Normal"], fontName="Malgun",
    fontSize=9.5, leading=12)


# ---------- 인라인 변환 ----------
def md_inline(text):
    text = fix_glyphs(text)
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`([^`]+?)`",
                  r'<font color="#660000" backColor="#f0f0f0">\1</font>', text)
    text = conv_super_sub(text)   # 위/아래 첨자 → super/sub
    return text


# ---------- 마크다운 → Flowables ----------
def parse_md(md_text):
    lines = md_text.split("\n")
    flowables, i = [], 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        m = re.match(r"^(#{1,3})\s+(.+)$", stripped)
        if m:
            level = len(m.group(1))
            style = {1: S_H1, 2: S_H2, 3: S_H3}[level]
            flowables.append(Paragraph(md_inline(m.group(2)), style))
            i += 1; continue

        if stripped.startswith("|") and stripped.endswith("|"):
            table_lines = []
            while (i < len(lines) and lines[i].strip().startswith("|")
                   and lines[i].strip().endswith("|")):
                table_lines.append(lines[i].strip()); i += 1
            tbl = build_table(table_lines)
            if tbl is not None:
                flowables.append(tbl); flowables.append(Spacer(1, 0.2*cm))
            continue

        if stripped.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip()); i += 1
            flowables.append(Paragraph(md_inline(" ".join(quote_lines)), S_QUOTE))
            continue

        m_ul = re.match(r"^[-*]\s+(.+)$", stripped)
        m_ol = re.match(r"^(\d+)\.\s+(.+)$", stripped)
        if m_ul or m_ol:
            if m_ul:
                bullet, content = "•", m_ul.group(1)
            else:
                bullet, content = m_ol.group(1) + ".", m_ol.group(2)
            flowables.append(Paragraph(
                f'<bullet>{bullet}</bullet> {md_inline(content)}', S_LIST))
            i += 1; continue

        if stripped == "---":
            flowables.append(Spacer(1, 0.25*cm)); i += 1; continue
        if not stripped:
            flowables.append(Spacer(1, 0.12*cm)); i += 1; continue

        flowables.append(Paragraph(md_inline(stripped), S_BODY))
        i += 1
    return flowables


def build_table(lines):
    if len(lines) < 2:
        return None
    rows = [[c.strip() for c in ln.strip("|").split("|")] for ln in lines]
    sep = rows[1]
    if all(re.match(r"^:?-+:?$", c) for c in sep):
        header, body = rows[0], rows[2:]
    else:
        header, body = rows[0], rows[1:]
    n_cols = len(header)
    # 1열 좁게, 2·3열 넓게 (일차 / 문항 / 연결고리)
    if n_cols == 3:
        col_widths = [2.0*cm, 7.3*cm, 7.7*cm]
    else:
        col_widths = [17.0/n_cols*cm] * n_cols
    data = [[Paragraph(md_inline(c), S_TABLE_HDR) for c in header]]
    for row in body:
        while len(row) < n_cols:
            row.append("")
        data.append([Paragraph(md_inline(c), S_TABLE_CELL) for c in row[:n_cols]])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#dce6f2")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#ffffff"), HexColor("#f6f9fc")]),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#9bb0c8")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


# ---------- 빌드 ----------
def build_pdf(md_path, pdf_path):
    md_text = md_path.read_text(encoding="utf-8")
    doc = SimpleDocTemplate(
        str(pdf_path), pagesize=A4,
        leftMargin=1.8*cm, rightMargin=1.8*cm,
        topMargin=1.5*cm, bottomMargin=1.5*cm,
        title="진도고사5 5일 공부 계획", author="신호및시스템")
    doc.build(parse_md(md_text))


# ---------- 검사 ----------
def check_glyphs(md_path):
    try:
        from fontTools.ttLib import TTFont as FTFont
    except ImportError:
        print("  (fontTools 미설치 — 글리프 검사 생략)")
        return
    cmap = FTFont(r"C:\Windows\Fonts\malgun.ttf").getBestCmap()
    drawn = strip_super_sub(fix_glyphs(md_path.read_text(encoding="utf-8")))
    missing = sorted({c for c in drawn
                      if ord(c) > 0x7F and ord(c) not in cmap and c not in "\n\r\t"})
    if missing:
        print("  [!] Malgun 미지원 글리프: " +
              ", ".join(f"{c!r}({hex(ord(c))})" for c in missing))
    else:
        print("  OK — 모든 비ASCII 글리프가 Malgun에 존재.")


def verify(path):
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    text = "\n".join(p.extract_text() or "" for p in reader.pages)
    keywords = ["1일차", "5일차", "interleaving", "공진", "에일리어싱",
                "주파수응답", "BIBO", "한눈에 보는 5일", "3습관"]
    missing = [k for k in keywords if k not in text]
    print(f"  페이지 수: {len(reader.pages)}, 크기: {path.stat().st_size/1024:.1f} KB")
    print("  " + ("OK — 모든 핵심 키워드 검출." if not missing
                  else f"[!] 누락 키워드: {missing}"))


def main():
    print("=== 진도고사5 공부계획 PDF 생성 ===")
    print(f"  입력: {MD_PATH.name}")
    print("  글리프 사전검사...")
    check_glyphs(MD_PATH)
    build_pdf(MD_PATH, PDF_PATH)
    print(f"  빌드 완료 → {PDF_PATH.name}")
    verify(PDF_PATH)
    print("=== 완료 ===")


if __name__ == "__main__":
    main()
