# -*- coding: utf-8 -*-
"""
진도고사 4종(3 / 3_2 / 4 / 4_2) 해설지(모범답안) PDF 생성.

전략: 수식 재전사 없이, 각 소스 PDF에 이미 들어 있는 풀이 섹션(벡터)을 그대로
추출하고 앞에 reportlab 표지를 붙여 pypdf로 병합한다.

소스 구조 (모두 동일): [문제 1~3p | 풀이 4~Np]  ← 0-index slice
  진도고사3.pdf   11p  풀이 (3,11)
  진도고사3_2.pdf  9p  풀이 (3, 9)
  진도고사4.pdf   10p  풀이 (3,10)
  진도고사4_2.pdf 10p  풀이 (3,10)

산출물 (진도고사/):
  진도고사3_해설.pdf  진도고사3_2_해설.pdf  진도고사4_해설.pdf  진도고사4_2_해설.pdf

의존성: reportlab, pypdf
"""
import unicodedata
from io import BytesIO
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from pypdf import PdfReader, PdfWriter


# ---------- 경로 ----------
ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
SRC_DIR = ROOT / "from_the_past"
OUT_DIR = ROOT / "진도고사"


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
    for k, v in [("−", "-"), ("∗", "*"), ("ℒ", "L"), ("ℱ", "F")]:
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
S_TOC = ParagraphStyle("TOC", parent=STYLES["Normal"], fontName="Malgun",
                       fontSize=11, leading=18, leftIndent=12, spaceAfter=2)
S_TOC_TITLE = ParagraphStyle("TOCTitle", parent=STYLES["Normal"], fontName="MalgunBd",
                             fontSize=12, spaceBefore=8, spaceAfter=4, leading=16)


# ---------- 시험지별 메타 ----------
# (src, sol_slice(0-index, end exclusive), out, header, notice, toc[(num,time,total,title)])
EXAMS = [
    {
        "src": "진도고사3.pdf", "sol": (3, 11), "out": "진도고사3_해설.pdf",
        "header": "진도고사 3",
        "notice": "본 해설지는 진도고사3 <b>과거 기출</b>의 <b>모범답안</b>입니다. 원본 풀이를 그대로 수록했습니다.",
        "toc": [
            (1, "20분", 60, "주기신호 Fourier Series 표현 · 평균전력"),
            (2, "20분", 60, "LTI 주파수응답 · 정현입력 · 에너지 밀도 스펙트럼"),
            (3, "22분", 67, "스펙트럼 변조 · 시간이동 · 합성"),
        ],
    },
    {
        "src": "진도고사3_2.pdf", "sol": (3, 9), "out": "진도고사3_2_해설.pdf",
        "header": "진도고사 3-2",
        "notice": "본 해설지는 진도고사3(ver.2) <b>과거 기출</b>의 <b>모범답안</b>입니다. 원본 풀이를 그대로 수록했습니다.",
        "toc": [
            (1, "18분", 54, "주기신호 Fourier Series (해석식) · 평균전력"),
            (2, "22분", 66, "LTI 주파수응답 · 출력신호 · FT (곱 성질)"),
            (3, "20분", 60, "스펙트럼 스케일링 · 시간이동 · 합성"),
        ],
    },
    {
        "src": "진도고사4.pdf", "sol": (3, 10), "out": "진도고사4_해설.pdf",
        "header": "진도고사 4",
        "notice": "본 해설지는 진도고사4 <b>과거 기출</b>의 <b>모범답안</b>입니다. 원본 풀이를 그대로 수록했습니다.",
        "toc": [
            (1, "18분", 54, "LTI ODE 시스템 출력 (cos 입력 + 지수 입력)"),
            (2, "16분", 48, "Impulse 샘플링 · 복원 · Anti-aliasing"),
            (3, "28분", 84, "Laplace 변환 종합 (시간이동 · 미분 · 합성)"),
        ],
    },
    {
        "src": "진도고사4_2.pdf", "sol": (3, 10), "out": "진도고사4_2_해설.pdf",
        "header": "진도고사 4-2",
        "notice": "본 해설지는 진도고사4(ver.2) <b>과거 기출</b>의 <b>모범답안</b>입니다. 원본 풀이를 그대로 수록했습니다.",
        "toc": [
            (1, "23분", 69, "LTI ODE 시스템 출력 (정현 · 계단 · 펄스 입력)"),
            (2, "13분", 40, "Impulse 샘플링 · 복원 · Anti-aliasing"),
            (3, "26분", 78, "Laplace 변환 종합 (스케일링 · 시간이동 · 부분분수)"),
        ],
    },
]


def _build_cover_bytes(exam, n_sol):
    """표지 1페이지(세로 A4)를 BytesIO PDF로 반환."""
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm, topMargin=1.8*cm, bottomMargin=1.8*cm,
        title=f"{exam['header']} 과거 기출 해설", author="신호및시스템",
    )
    story = []
    header_tbl = Table(
        [[_P("Signals & Systems", S_HEADER),
          _P(f"{exam['header']} (과거 기출 — <font color='#c0392b'><b>해설</b></font>)", S_HEADER),
          _P("2026", S_HEADER)]],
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
    story.append(_P(exam["notice"], S_NOTICE))
    story.append(_P(
        "<b>표기 안내.</b> 각 문항은 [문제 재서술 → 단계별 풀이 → 최종 답] 순으로 전개됩니다. "
        "<font color='#c0392b'><b>빨간 +N</b></font>은 배점(부분점수), "
        "<font color='#2e7d32'><b>녹색 주석</b></font>은 채점 기준(채점자용)입니다.",
        S_NOTICE,
    ))
    story.append(Spacer(1, 0.5*cm))
    story.append(_P("【문항 목차】", S_TOC_TITLE))
    total_score = 0
    total_time = 0
    for num, time, total, title in exam["toc"]:
        story.append(_P(f"<b>[{num}]</b> ({time}, {total}점) {title}", S_TOC))
        total_score += total
        total_time += int(time.replace("분", ""))
    story.append(Spacer(1, 0.3*cm))
    story.append(_P(f"<b>총점</b> {total_score}점,  <b>권장 시간</b> {total_time}분", S_TOC_TITLE))
    story.append(Spacer(1, 0.4*cm))
    story.append(_P(
        f"<b>구성.</b> 표지 1면 + 원본 풀이 {n_sol}면 (대응 시험지: "
        f"{exam['out'].replace('_해설', '_연습')}).",
        S_NOTICE,
    ))
    doc.build(story)
    buf.seek(0)
    return buf


def build_solution_pdf(exam):
    src_path = SRC_DIR / exam["src"]
    out_path = OUT_DIR / exam["out"]
    start, end = exam["sol"]

    src_reader = PdfReader(str(src_path))
    n_total = len(src_reader.pages)
    if end > n_total:
        raise ValueError(f"{exam['src']}: 풀이 범위 {exam['sol']} > 총 {n_total}p")
    n_sol = end - start

    cover_buf = _build_cover_bytes(exam, n_sol)
    cover_reader = PdfReader(cover_buf)

    writer = PdfWriter()
    for p in cover_reader.pages:
        writer.add_page(p)
    for i in range(start, end):
        writer.add_page(src_reader.pages[i])

    with open(out_path, "wb") as f:
        writer.write(f)
    return out_path, len(writer.pages), n_sol


def main():
    for exam in EXAMS:
        out, n_pages, n_sol = build_solution_pdf(exam)
        print(f"Generated: {out}  ({n_pages}p = 표지1 + 풀이{n_sol})")


if __name__ == "__main__":
    main()
