# -*- coding: utf-8 -*-
"""
generated/ 진도고사3·4 해설 8종 생성 (종합과제3·4 발췌, 버전별 1:1).

전략(build_4solutions.py 계승): 수식 재전사 없이 종합과제N_sol.pdf 의 풀이
페이지(typeset vector)를 그대로 추출해 reportlab 표지(버전 매핑표 포함) 뒤에
pypdf 로 병합. 페이지 공유 시 인접 문항 풀이가 일부 동반될 수 있음(표지에 명시).

산출물 (generated/):
  진도고사3_해설.pdf  진도고사3_2_해설.pdf  진도고사3_3_해설.pdf  진도고사3_4_해설.pdf
  진도고사4_해설.pdf  진도고사4_2_해설.pdf  진도고사4_3_해설.pdf  진도고사4_4_해설.pdf

의존성: reportlab, pypdf
"""
import unicodedata
from io import BytesIO
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from pypdf import PdfReader, PdfWriter


# ---------- 경로 ----------
ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
OUT_DIR = ROOT / "generated"
OUT_DIR.mkdir(parents=True, exist_ok=True)
SRC3 = ROOT / "종합과제" / "종합과제3" / "종합과제3_sol.pdf"
SRC4 = ROOT / "종합과제" / "종합과제4" / "종합과제4_sol.pdf"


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
    # Malgun Gothic 미지원 첨자(₄~₉, ⁴~⁹ 등) → 일반 숫자로 정규화
    subs = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
            "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9"}
    sups = {"⁰": "0", "⁴": "4", "⁵": "5", "⁶": "6",
            "⁷": "7", "⁸": "8", "⁹": "9"}
    for k, v in {**subs, **sups}.items():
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
S_THEME = ParagraphStyle("Theme", parent=STYLES["Normal"], fontName="MalgunBd",
                         fontSize=11, spaceBefore=7, spaceAfter=2, leading=15,
                         textColor=HexColor("#1F3A93"))
S_MAP = ParagraphStyle("Map", parent=STYLES["Normal"], fontName="Malgun",
                       fontSize=10, leading=15, leftIndent=12, spaceAfter=1)
S_TOC_TITLE = ParagraphStyle("TOCTitle", parent=STYLES["Normal"], fontName="MalgunBd",
                             fontSize=12, spaceBefore=8, spaceAfter=4, leading=16)


# =====================================================
# 문항 제목 사전
# =====================================================
TITLE3 = {
    1: "펄스열 신호 복소지수 FS 표현", 2: "구형파 신호 복소지수 FS 표현",
    3: "z=x|τ=T/2 의 FS", 4: "y=x(t−T/4)|τ=T/2 계수 유도",
    5: "z₁~z₅ 복소지수 FS 계수", 6: "x|τ=T/2 양측 선스펙트럼",
    7: "y 양측 선스펙트럼", 8: "z₁,z₂,z₅ 양측 선스펙트럼",
    9: "x|τ=T/2 평균전력(시간영역)", 10: "y 평균전력(시간영역)",
    11: "z₁,z₂ 평균전력(시간영역)", 12: "x|τ=T/2 평균전력(주파수영역)",
    13: "y 부분합 평균전력", 14: "z₁,z₂ 평균전력(주파수영역)",
    15: "H(ω) FS입력 출력 (dc~5고조파)", 16: "H(ω) z₁ 출력",
    17: "[16] 출력 평균전력", 20: "X(ω) 진폭·위상 스펙트럼",
    22: "x(2t) 스펙트럼·대역폭", 23: "x(t/2) 스펙트럼·대역폭",
    24: "y(2t) 스펙트럼·대역폭", 25: "y(t/2) 스펙트럼·대역폭",
    26: "x(3t)+y(2t) 스펙트럼·대역폭", 27: "y(t−1/60) 진폭·위상 스펙트럼",
    28: "x(t)·2cos 변조 스펙트럼", 29: "LTI 시스템 설계 H(f)",
    30: "e^{−at}u(t−t₀) FT 진폭·위상", 31: "감쇠지수 x(t) FT",
    32: "x(2t)∗y(t) 스펙트럼·대역폭", 33: "x(t)y(t) 스펙트럼·대역폭",
    34: "AM 변·복조 (LPF/HPF 복원)", 35: "LTI y=x−x(t−1/10) H·Y 스펙트럼",
    36: "h=e^{−t}u(t) 임펄스응답·출력", 37: "x,y 에너지 (Parseval)",
    38: "y 진폭 스펙트럼", 39: "x_d,y_d 시간이동·차신호 진폭/위상",
    40: "LTI ODE H(ω)·h(t)·출력",
}
TITLE4 = {
    3: "e^{−4t}cos2t·u 진폭·위상", 4: "시간영역 합성곱 출력",
    5: "주파수영역 합성곱 출력", 6: "Y(ω) 진폭·위상",
    7: "e^{−t/2}쌍 시간 합성곱", 8: "e^{−t/2}쌍 주파수 합성곱",
    9: "Y(ω) 진폭·위상", 10: "다항 입력 출력",
    11: "3차 ODE H·진폭·위상", 12: "3차 ODE H·진폭·위상",
    13: "2차 ODE H·진폭·위상", 14: "e^{−3t}u 출력 스펙트럼",
    15: "e^{−3t}u 출력신호", 16: "e^{−t}u 출력 스펙트럼",
    17: "e^{−t}u 출력신호", 18: "정현 입력 출력 스펙트럼",
    19: "정현 입력 출력신호", 23: "FS 입력 출력 (1차 LPF)",
    24: "FS 입력 출력 (이상 LPF)", 27: "샘플링·복원 (기본)",
    "27-1": "샘플링·복원 (Ts 이득)", 28: "샘플링·복원·Anti-aliasing",
    29: "x² 샘플링·복원", "29-1": "x² 샘플링 (Ts)",
    30: "z=x∗y 합성곱 샘플링", 31: "LT·ROC·FT·합성곱",
    32: "ROC of 1/(s(s+1)³)", 33: "역LT of 1/(s(s+1)³)",
    34: "극·영점 도식", 35: "극·영점 도식",
    36: "역LT (cos+sin 형)", 37: "역LT (cos+θ 형)",
    38: "Y(s)=X(s)(1−e^{−st₀})", 39: "램프 신호 LT 4종",
    40: "e^{−αt}cos LT 증명", 41: "s-영역 합성곱 출력",
    42: "s-영역 합성곱 출력", 43: "역LT (s+2)/(s²+2s+5)",
    44: "역LT (s+4)/(s²+2s+5)²",
}


def _rng(pages):
    if len(pages) == 1:
        return f"p.{pages[0]}"
    return f"pp.{pages[0]}–{pages[-1]}"


# =====================================================
# 시험지별 정의
#   items: [(theme, src_num, [pages 1-indexed]), ...]
# =====================================================
EXAMS = [
    # ---------- 진도고사3 (← 종합과제3) ----------
    {"out": "진도고사3_해설.pdf", "header": "진도고사 3", "src": SRC3, "titles": TITLE3,
     "subtitle": "종합과제3 발췌 · 원본 미러 (FS·전력 / 주파수응답 / 변조·합성)",
     "items": [
        ("A. 주기신호 FS · 선스펙트럼 · 평균전력", 5, [5, 6]),
        ("A. 주기신호 FS · 선스펙트럼 · 평균전력", 8, [9, 10]),
        ("A. 주기신호 FS · 선스펙트럼 · 평균전력", 11, [11, 12]),
        ("A. 주기신호 FS · 선스펙트럼 · 평균전력", 14, [17]),
        ("B. LTI 주파수응답 · 임펄스응답", 40, [42]),
        ("B. LTI 주파수응답 · 임펄스응답", 36, [38]),
        ("C. 스펙트럼 시간이동 · 변조", 39, [40, 41]),
        ("C. 스펙트럼 시간이동 · 변조", 28, [26]),
     ]},
    {"out": "진도고사3_2_해설.pdf", "header": "진도고사 3-2", "src": SRC3, "titles": TITLE3,
     "subtitle": "종합과제3 발췌 · 펄스열 FS / FS-입력 응답 / 스케일링",
     "items": [
        ("A. 주기신호 FS · 선스펙트럼 · 평균전력", 1, [1, 2]),
        ("A. 주기신호 FS · 선스펙트럼 · 평균전력", 6, [7]),
        ("A. 주기신호 FS · 선스펙트럼 · 평균전력", 12, [15]),
        ("A. 주기신호 FS · 선스펙트럼 · 평균전력", 13, [15, 16]),
        ("B. LTI 주파수응답 (FS 입력)", 15, [18]),
        ("C. 스펙트럼 시간이동 · 스케일링 · 에너지", 27, [25]),
        ("C. 스펙트럼 시간이동 · 스케일링 · 에너지", 22, [22]),
        ("C. 스펙트럼 시간이동 · 스케일링 · 에너지", 23, [22]),
        ("C. 스펙트럼 시간이동 · 스케일링 · 에너지", 37, [39]),
     ]},
    {"out": "진도고사3_3_해설.pdf", "header": "진도고사 3-3", "src": SRC3, "titles": TITLE3,
     "subtitle": "종합과제3 발췌 · 구형파·선스펙트럼 / 위상 스펙트럼 / AM",
     "items": [
        ("A. 주기신호 FS · 선스펙트럼", 2, [3]),
        ("A. 주기신호 FS · 선스펙트럼", 7, [8]),
        ("A. 주기신호 FS · 선스펙트럼", 38, [39]),
        ("B. LTI 응답 · 진폭/위상 스펙트럼", 16, [19]),
        ("B. LTI 응답 · 진폭/위상 스펙트럼", 17, [19]),
        ("B. LTI 응답 · 진폭/위상 스펙트럼", 20, [20]),
        ("B. LTI 응답 · 진폭/위상 스펙트럼", 30, [30]),
        ("C. AM 변복조 · 스케일링", 34, [33, 34, 35]),
        ("C. AM 변복조 · 스케일링", 24, [23]),
        ("C. AM 변복조 · 스케일링", 25, [23]),
     ]},
    {"out": "진도고사3_4_해설.pdf", "header": "진도고사 3-4", "src": SRC3, "titles": TITLE3,
     "subtitle": "종합과제3 발췌 · 스케일링·합성곱 / 시간이동 FT / 설계",
     "items": [
        ("A. FS · 평균전력", 3, [4]),
        ("A. FS · 평균전력", 4, [4]),
        ("A. FS · 평균전력", 9, [10]),
        ("A. FS · 평균전력", 10, [10]),
        ("B. 스케일링 · 합성·합성곱", 26, [24]),
        ("B. 스케일링 · 합성·합성곱", 32, [31]),
        ("B. 스케일링 · 합성·합성곱", 33, [32]),
        ("C. 시스템 설계 · 감쇠지수 FT · LTI 차분", 29, [27, 28, 29]),
        ("C. 시스템 설계 · 감쇠지수 FT · LTI 차분", 31, [30]),
        ("C. 시스템 설계 · 감쇠지수 FT · LTI 차분", 35, [36, 37]),
     ]},

    # ---------- 진도고사4 (← 종합과제4) ----------
    {"out": "진도고사4_해설.pdf", "header": "진도고사 4", "src": SRC4, "titles": TITLE4,
     "subtitle": "종합과제4 발췌 · 원본 미러 (LTI ODE 출력 / 샘플링 / Laplace)",
     "items": [
        ("A. LTI ODE 주파수응답 · 출력 (공유 시스템)", 13, [9]),
        ("A. LTI ODE 주파수응답 · 출력 (공유 시스템)", 14, [9]),
        ("A. LTI ODE 주파수응답 · 출력 (공유 시스템)", 15, [9]),
        ("A. LTI ODE 주파수응답 · 출력 (공유 시스템)", 16, [10]),
        ("A. LTI ODE 주파수응답 · 출력 (공유 시스템)", 17, [10]),
        ("A. LTI ODE 주파수응답 · 출력 (공유 시스템)", 18, [11]),
        ("A. LTI ODE 주파수응답 · 출력 (공유 시스템)", 19, [12]),
        ("B. Impulse 샘플링·복원·Anti-aliasing", 28, [23, 24]),
        ("C. Laplace 변환 종합", 31, [31, 32]),
     ]},
    {"out": "진도고사4_2_해설.pdf", "header": "진도고사 4-2", "src": SRC4, "titles": TITLE4,
     "subtitle": "종합과제4 발췌 · 3차 ODE / 샘플링 / 복소극 역변환",
     "items": [
        ("A. LTI 주파수응답 · 출력", 11, [7]),
        ("A. LTI 주파수응답 · 출력", 12, [8]),
        ("A. LTI 주파수응답 · 출력", 10, [5, 6]),
        ("B. Impulse 샘플링·복원", 27, [19, 20]),
        ("B. Impulse 샘플링·복원", "27-1", [21, 22]),
        ("C. Laplace 역변환", 36, [35]),
        ("C. Laplace 역변환", 37, [35]),
        ("C. Laplace 역변환", 38, [35]),
        ("C. Laplace 역변환", 44, [38]),
     ]},
    {"out": "진도고사4_3_해설.pdf", "header": "진도고사 4-3", "src": SRC4, "titles": TITLE4,
     "subtitle": "종합과제4 발췌 · 합성곱 / x² 샘플링 / 극·영점",
     "items": [
        ("A. 진폭/위상 · 합성곱", 3, [1]),
        ("A. 진폭/위상 · 합성곱", 4, [2]),
        ("A. 진폭/위상 · 합성곱", 5, [2]),
        ("A. 진폭/위상 · 합성곱", 6, [3]),
        ("B. x² 샘플링·복원", 29, [25, 26, 27]),
        ("B. x² 샘플링·복원", "29-1", [27, 28]),
        ("C. 극·영점 · ROC · 역변환", 34, [34]),
        ("C. 극·영점 · ROC · 역변환", 35, [34]),
        ("C. 극·영점 · ROC · 역변환", 32, [33]),
        ("C. 극·영점 · ROC · 역변환", 33, [33]),
     ]},
    {"out": "진도고사4_4_해설.pdf", "header": "진도고사 4-4", "src": SRC4, "titles": TITLE4,
     "subtitle": "종합과제4 발췌 · e^{−t/2}쌍·FS입력 / 합성곱 샘플링 / 램프·s-합성곱",
     "items": [
        ("A. 합성곱 · FS 입력", 7, [4]),
        ("A. 합성곱 · FS 입력", 8, [4]),
        ("A. 합성곱 · FS 입력", 9, [4]),
        ("A. 합성곱 · FS 입력", 23, [17]),
        ("A. 합성곱 · FS 입력", 24, [17]),
        ("B. 합성곱 신호 샘플링", 30, [29, 30]),
        ("C. 램프 LT · s-영역 합성곱 · 역변환", 39, [36]),
        ("C. 램프 LT · s-영역 합성곱 · 역변환", 40, [36]),
        ("C. 램프 LT · s-영역 합성곱 · 역변환", 41, [36]),
        ("C. 램프 LT · s-영역 합성곱 · 역변환", 42, [37]),
        ("C. 램프 LT · s-영역 합성곱 · 역변환", 43, [37]),
     ]},
]


def _build_cover_bytes(exam, hw_label, uniq_pages):
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
        title=f"{exam['header']} 종합과제 발췌 해설", author="신호및시스템",
    )
    story = []
    header_tbl = Table(
        [[_P("Signals & Systems", S_HEADER),
          _P(f"{exam['header']} (종합과제 발췌 — <font color='#c0392b'><b>해설</b></font>)", S_HEADER),
          _P("2026", S_HEADER)]],
        colWidths=[5.5 * cm, 9.5 * cm, 2.2 * cm],
    )
    header_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (0, 0), "LEFT"),
        ("ALIGN", (1, 0), (1, 0), "CENTER"),
        ("ALIGN", (2, 0), (2, 0), "RIGHT"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(header_tbl)
    story.append(Spacer(1, 0.25 * cm))
    story.append(_P(
        f"본 해설지는 <b>{hw_label}</b>에서 발췌한 문항의 <b>모범답안</b>입니다 "
        f"({exam['subtitle']}). 원본 풀이(typeset 벡터)를 그대로 수록했습니다.",
        S_NOTICE))
    story.append(_P(
        "<b>표기 안내.</b> 각 문항은 종합과제 원본의 번호·소문항 구조를 그대로 따릅니다. "
        "대응 시험지(<b>" + exam['out'].replace('_해설', '_연습') + "</b>)의 문항과 "
        "<font color='#1F3A93'><b>원본 번호 기준 1:1로 대응</b></font>합니다. "
        "한 페이지에 여러 문항이 함께 조판된 경우 인접 문항 풀이가 일부 동반될 수 있습니다.",
        S_NOTICE))
    story.append(Spacer(1, 0.3 * cm))
    story.append(_P("【수록 문항 ↔ 원본 풀이 페이지】", S_TOC_TITLE))
    cur = None
    for theme, num, pages in exam["items"]:
        if theme != cur:
            story.append(_P(theme, S_THEME))
            cur = theme
        title = exam["titles"].get(num, "")
        story.append(_P(
            f"<b>[{num}]</b> {title} &nbsp;<font color='#666'>— 원본 {_rng(pages)}</font>",
            S_MAP))
    story.append(Spacer(1, 0.35 * cm))
    story.append(_P(
        f"<b>구성.</b> 표지 1면 + 원본 풀이 {len(uniq_pages)}면 "
        f"(중복 페이지 1회 수록, 오름차순 병합).",
        S_NOTICE))
    doc.build(story)
    buf.seek(0)
    return buf


def build_solution_pdf(exam):
    src_reader = PdfReader(str(exam["src"]))
    n_total = len(src_reader.pages)

    uniq = sorted({p for _, _, pages in exam["items"] for p in pages})
    for p in uniq:
        if p > n_total:
            raise ValueError(f"{exam['out']}: 페이지 {p} > 총 {n_total}p ({exam['src'].name})")

    hw_label = "종합과제3" if exam["src"] == SRC3 else "종합과제4"
    cover_reader = PdfReader(_build_cover_bytes(exam, hw_label, uniq))

    writer = PdfWriter()
    for p in cover_reader.pages:
        writer.add_page(p)
    for p in uniq:
        writer.add_page(src_reader.pages[p - 1])  # 1-index -> 0-index

    out_path = OUT_DIR / exam["out"]
    with open(out_path, "wb") as f:
        writer.write(f)
    return out_path, len(writer.pages), len(uniq)


def main():
    for exam in EXAMS:
        out, n_pages, n_sol = build_solution_pdf(exam)
        print(f"Generated: {out.name}  ({n_pages}p = 표지1 + 풀이{n_sol})")


if __name__ == "__main__":
    main()
