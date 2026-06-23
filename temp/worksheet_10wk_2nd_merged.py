# -*- coding: utf-8 -*-
"""
10주차 2교시 워크시트 답안 비교/통합 결과 PDF — 흑백 미니멀 디자인
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Malgun',   'C:/Windows/Fonts/malgun.ttf'))
pdfmetrics.registerFont(TTFont('MalgunBd', 'C:/Windows/Fonts/malgunbd.ttf'))

OUT = r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\worksheet_10wk_2nd_merged.pdf"

# Grayscale palette
BLACK    = colors.black
INK      = colors.HexColor('#1a1a1a')
GRAY_70  = colors.HexColor('#4d4d4d')
GRAY_50  = colors.HexColor('#808080')
GRAY_30  = colors.HexColor('#b3b3b3')
GRAY_15  = colors.HexColor('#d9d9d9')
GRAY_05  = colors.HexColor('#f5f5f5')
WHITE    = colors.white

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=2.4*cm, rightMargin=2.4*cm,
    topMargin=2.2*cm, bottomMargin=2.2*cm,
    title="10주차 2교시 워크시트 통합 최종 답안",
)

base = getSampleStyleSheet()

H1 = ParagraphStyle('H1', parent=base['Heading1'],
                    fontName='MalgunBd', fontSize=18, leading=24,
                    spaceBefore=0, spaceAfter=4, textColor=BLACK)
SUB = ParagraphStyle('SUB', parent=base['Normal'],
                     fontName='Malgun', fontSize=10, leading=14,
                     textColor=GRAY_70, spaceAfter=2)
H2 = ParagraphStyle('H2', parent=base['Heading2'],
                    fontName='MalgunBd', fontSize=13, leading=18,
                    spaceBefore=18, spaceAfter=8, textColor=BLACK)
H3 = ParagraphStyle('H3', parent=base['Heading3'],
                    fontName='MalgunBd', fontSize=11, leading=16,
                    spaceBefore=14, spaceAfter=6, textColor=INK)
LABEL = ParagraphStyle('LABEL', parent=base['Normal'],
                       fontName='MalgunBd', fontSize=10, leading=14,
                       textColor=INK, spaceBefore=8, spaceAfter=2)
BODY = ParagraphStyle('BODY', parent=base['Normal'],
                      fontName='Malgun', fontSize=10, leading=15,
                      spaceAfter=3, alignment=TA_LEFT, textColor=INK)
EQ = ParagraphStyle('EQ', parent=BODY, fontName='Malgun', fontSize=10.5,
                    leading=16, alignment=TA_CENTER,
                    spaceBefore=4, spaceAfter=4, textColor=BLACK,
                    leftIndent=20, rightIndent=20)
RESULT = ParagraphStyle('RESULT', parent=EQ, fontName='MalgunBd', fontSize=11,
                        leading=18, spaceBefore=6, spaceAfter=6,
                        borderWidth=0.5, borderColor=BLACK,
                        borderPadding=8, leftIndent=0, rightIndent=0)
NOTE = ParagraphStyle('NOTE', parent=BODY, fontName='Malgun', fontSize=9,
                      leading=13, textColor=GRAY_70,
                      leftIndent=0, spaceBefore=2, spaceAfter=8)

def hr(thickness=0.4, color=GRAY_30, space_before=2, space_after=8):
    return HRFlowable(width="100%", thickness=thickness, color=color,
                      spaceBefore=space_before, spaceAfter=space_after)

def thick_hr():
    return HRFlowable(width="100%", thickness=1.2, color=BLACK,
                      spaceBefore=2, spaceAfter=10)

# Cell paragraph styles
cell  = ParagraphStyle('cell', parent=BODY, fontName='Malgun',
                       fontSize=9, leading=12, textColor=INK)
cellc = ParagraphStyle('cellc', parent=cell, alignment=TA_CENTER)
hdrc  = ParagraphStyle('hdrc', parent=BODY, fontName='MalgunBd',
                       fontSize=9.5, leading=13, alignment=TA_CENTER, textColor=BLACK)

# Minimal table style: top + header-bottom + bottom rules only (no vertical lines)
def minimal_table_style(n_rows):
    return TableStyle([
        ('LINEABOVE',  (0, 0),  (-1, 0),  1.0, BLACK),
        ('LINEBELOW',  (0, 0),  (-1, 0),  0.5, BLACK),
        ('LINEBELOW',  (0, -1), (-1, -1), 1.0, BLACK),
        ('VALIGN',     (0, 0),  (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0),  (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING',  (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ])

story = []

# ============================================================
# Title block
# ============================================================
story.append(Paragraph("10주차 2교시 워크시트", SUB))
story.append(Paragraph("통합 최종 답안", H1))
story.append(Paragraph("Signals &amp; Systems · 학생 답안 비교 분석 (민석님 / 동욱님 / 현준님)", SUB))
story.append(thick_hr())

# ============================================================
# Section 1 — 채택 표
# ============================================================
story.append(Paragraph("01.  문제별 답안 채택", H2))

adopt = [
    ["문제", "채택", "사유"],
    ["[1] (a)  입력/출력 페이저",            "동욱님",       "y(t) 페이저를 |H(ω)|·∠H(ω)까지 결합한 표현으로 가장 풍부"],
    ["[1] (b)  RLC 임피던스",                "공통",         "3명 동일: R, jωL, 1/(jωC)"],
    ["[1] (c)  출력 페이저 표현식",          "공통",         "3명 동일한 분압형 표현"],
    ["[1] (d)  주파수 응답 H(ω)",           "현준님",       "표준형 정리 후 |H|·∠H 분리까지 완료"],
    ["[1] (e)  L=100mH, C=10μF",             "현준님",       "|H|와 ∠H를 분리·체계적으로 계산, 결과 정확"],
    ["[1] (f)  L=100mH, C=1000μF",           "현준님",       "|H(100)|=0, |H(1000)|=1/√2 모두 정확"],
    ["[2] (a)  입력신호 표현식",             "민석님",       "복소 지수 형태까지 확장, (d) 풀이와 연결"],
    ["[2] (b)  주파수 성분별 H(ω)",         "민석님",       "|H(4)|=1/√2 정확 (현준님 4/√2 오류)"],
    ["[2] (c)  출력신호 y(t)",               "민석님",       "(b) 결과로 √2 cos(4t−π/4) 정확"],
    ["[2] (d)  주기·푸리에 계수",            "민석님",       "T=2π와 복소 푸리에 계수 모두 명시"],
    ["[3]      비주기 입력 응답",            "민석님",       "1/(1+jω)² ↔ t·e⁻ᵗu(t) 합성곱으로 직접 유도"],
    ["[4] (a)  동작 기반 성질",              "현준님",       "원하는 대역 통과/차단 동작 원리 명료"],
    ["[4] (b)  무왜곡 조건",                 "현준님",       "시간 도메인 → 주파수 도메인 조건 유도"],
    ["[4] (c)  현실 필터 완화 요소",         "현준님",       "통과/저지/천이대역 3요소 수식 비교"],
]
wrapped = []
for i, row in enumerate(adopt):
    if i == 0:
        wrapped.append([Paragraph(c, hdrc) for c in row])
    else:
        wrapped.append([
            Paragraph(row[0], cell),
            Paragraph(row[1], cellc),
            Paragraph(row[2], cell),
        ])
t = Table(wrapped, colWidths=[5.4*cm, 2.2*cm, 8.4*cm], repeatRows=1)
t.setStyle(minimal_table_style(len(wrapped)))
story.append(t)

story.append(PageBreak())

# ============================================================
# Section 2 — 통합 최종 답안지
# ============================================================
story.append(Paragraph("02.  최종 답안", H2))

# ---------- [1] ----------
story.append(Paragraph("[1]  LTI System Analysis — Phasor Approach", H3))

story.append(Paragraph("(a)  입력/출력 페이저   ·   동욱님", LABEL))
story.append(Paragraph("x⃗(t) = A · e<super>jθ</super>", EQ))
story.append(Paragraph("y⃗(t) = A · |H(ω)| · e<super>j ( θ + ∠H(ω) )</super>", EQ))
story.append(Paragraph("H(ω)와 결합한 출력 페이저까지 명시해 정보량이 가장 풍부하다.", NOTE))

story.append(Paragraph("(b)  RLC 임피던스   ·   공통", LABEL))
story.append(Paragraph("Z<sub>R</sub> = R&nbsp;&nbsp;&nbsp;Z<sub>L</sub> = jωL&nbsp;&nbsp;&nbsp;"
                       "Z<sub>C</sub> = 1 / (jωC)", EQ))
story.append(Paragraph("표준 임피던스 정의 그대로, 3명 답안 일치.", NOTE))

story.append(Paragraph("(c)  출력 페이저 표현식   ·   공통", LABEL))
story.append(Paragraph("y⃗ = [ jωL + 1/(jωC) ] / [ R + jωL + 1/(jωC) ] · x⃗", EQ))
story.append(Paragraph("LC 직렬분에 대한 분압 형태로 3명 동일.", NOTE))

story.append(Paragraph("(d)  주파수 응답 H(ω)   ·   현준님", LABEL))
story.append(Paragraph("H(ω) = (1 − ω²LC) / [ (1 − ω²LC) + jωRC ]", EQ))
story.append(Paragraph("|H(ω)| = |1 − ω²LC| / √( (1−ω²LC)² + (ωRC)² )", EQ))
story.append(Paragraph("∠H(ω) = − tan⁻¹( ωRC / (1 − ω²LC) )", EQ))
story.append(Paragraph("표준형 변환 후 진폭/위상을 분리해 도출, (e)·(f) 풀이 토대로 가장 적합.", NOTE))

story.append(Paragraph("(e)  R = 100Ω,  L = 100 mH,  C = 10 μF   ·   현준님", LABEL))
story.append(Paragraph("RC = 10⁻³,&nbsp;&nbsp;LC = 10⁻⁶", BODY))
story.append(Paragraph("ω₁ = 10:&nbsp;&nbsp;|H(10)| ≈ 1,&nbsp;&nbsp;∠H(10) ≈ 0", BODY))
story.append(Paragraph("ω₂ = 1000:&nbsp;&nbsp;분자 = 1 − 10⁶·10⁻⁶ = 0&nbsp;&nbsp;⇒&nbsp;&nbsp;|H(1000)| = 0", BODY))
story.append(Paragraph("y(t) = cos(10t + π/2)", RESULT))

story.append(Paragraph("(f)  R = 100Ω,  L = 100 mH,  C = 1000 μF   ·   현준님", LABEL))
story.append(Paragraph("RC = 0.1,&nbsp;&nbsp;LC = 10⁻⁴", BODY))
story.append(Paragraph("ω₁ = 100:&nbsp;&nbsp;분자 = 1 − 10⁴·10⁻⁴ = 0&nbsp;&nbsp;⇒&nbsp;&nbsp;|H(100)| = 0", BODY))
story.append(Paragraph("ω₂ = 1000:&nbsp;&nbsp;|H(1000)| = 10² / √(10⁴ + 10⁴) = 1/√2,&nbsp;&nbsp;"
                       "∠H(1000) ≈ tan⁻¹(1) = π/4", BODY))
story.append(Paragraph("y(t) = (1/√2) · cos(1000t)", RESULT))

story.append(PageBreak())

# ---------- [2] ----------
story.append(Paragraph("[2]  LTI System Response to Periodic Inputs", H3))

story.append(Paragraph("(a)  입력신호 표현식   ·   민석님", LABEL))
story.append(Paragraph("x(t) = 6 + 5 cos(3t − π/2) + 2 cos(4t − π/2)", EQ))
story.append(Paragraph(
    "= 6 + (5/2) e<super>j(3t−π/2)</super> + (5/2) e<super>−j(3t−π/2)</super> "
    "+ e<super>j(4t−π/2)</super> + e<super>−j(4t−π/2)</super>", EQ))
story.append(Paragraph("복소 지수 확장까지 작성해 (d)의 푸리에 계수 도출과 직결.", NOTE))

story.append(Paragraph("(b)  주파수 성분별 H(ω)   ·   민석님", LABEL))
b_data = [
    ["ω", "H(ω)", "|H|", "∠H"],
    ["0", "0", "0", "—"],
    ["3", "j3 / (4 + j3)", "3 / 5", "π/2 − tan⁻¹(3/4)"],
    ["4", "j4 / (4 + j4) = j / (1 + j)", "1/√2", "π / 4"],
]
b_p = []
for i, row in enumerate(b_data):
    style_use = hdrc if i == 0 else cellc
    b_p.append([Paragraph(c, style_use) for c in row])
b_t = Table(b_p, colWidths=[1.6*cm, 5.6*cm, 2.0*cm, 4.0*cm])
b_t.setStyle(minimal_table_style(len(b_p)))
story.append(b_t)
story.append(Paragraph("|H(4)| = 1/√2로 정확 (현준님은 약분 누락으로 4/√2 오류).", NOTE))

story.append(Paragraph("(c)  출력신호 y(t)   ·   민석님", LABEL))
story.append(Paragraph(
    "y(t) = 6·0  +  5·(3/5) cos( 3t − π/2 + π/2 − tan⁻¹(3/4) )  "
    "+  2·(1/√2) cos( 4t − π/2 + π/4 )", EQ))
story.append(Paragraph("y(t) = 3 cos( 3t − tan⁻¹(3/4) ) + √2 · cos( 4t − π/4 )", RESULT))
story.append(Paragraph("(b)의 정확한 |H(4)|=1/√2를 사용해 진폭 √2 도출 (현준님은 4√2로 잘못).", NOTE))

story.append(Paragraph("(d)  출력신호 주기 · 푸리에 계수   ·   민석님", LABEL))
story.append(Paragraph("ω₀ = gcd(3, 4) = 1&nbsp;&nbsp;⇒&nbsp;&nbsp;T = 2π / ω₀ = 2π", EQ))

d_data = [
    ["k",        "C<sub>k</sub><super>y</super> = H(kω₀) · C<sub>k</sub><super>x</super>"],
    ["0",        "0"],
    ["+ 3",      "(3/2) · e<super>− j tan⁻¹(3/4)</super>"],
    ["− 3",      "(3/2) · e<super>+ j tan⁻¹(3/4)</super>"],
    ["+ 4",      "(1/√2) · e<super>− j π/4</super>"],
    ["− 4",      "(1/√2) · e<super>+ j π/4</super>"],
    ["그 외 k",  "0"],
]
d_p = []
for i, row in enumerate(d_data):
    style_use = hdrc if i == 0 else cellc
    d_p.append([Paragraph(c, style_use) for c in row])
d_t = Table(d_p, colWidths=[2.4*cm, 8.4*cm])
d_t.setStyle(minimal_table_style(len(d_p)))
story.append(d_t)
story.append(Paragraph(
    "코사인 형식 — Y₀ = 0,&nbsp;&nbsp;Y₃ = 3,&nbsp;&nbsp;Y₄ = √2,&nbsp;&nbsp;"
    "φ₃ = − tan⁻¹(3/4),&nbsp;&nbsp;φ₄ = − π/4", BODY))
story.append(Paragraph("주기·복소 계수·코사인 계수를 모두 정확히 제시 (동욱님은 T만 적어 부족).", NOTE))

story.append(PageBreak())

# ---------- [3] ----------
story.append(Paragraph("[3]  LTI System Response to Aperiodic Inputs   ·   민석님", H3))
story.append(Paragraph("입력 :&nbsp;&nbsp;x(t) = e<super>−t</super> u(t)", BODY))
story.append(Paragraph("X(ω) = 1 / (1 + jω)", EQ))
story.append(Paragraph(
    "Y(ω) = H(ω) · X(ω) = jω / (1 + jω)² "
    "= [ (1 + jω) − 1 ] / (1 + jω)² "
    "= 1 / (1 + jω)  −  1 / (1 + jω)²", EQ))
story.append(Paragraph("1/(1+jω)² 항은 합성곱으로 도출:", BODY))
story.append(Paragraph(
    "F⁻¹{ 1 / (1 + jω)² } = e<super>−t</super>u(t) ∗ e<super>−t</super>u(t) "
    "= ∫₀ᵗ e<super>−τ</super> · e<super>−(t−τ)</super> dτ "
    "= e<super>−t</super> · ∫₀ᵗ dτ = t · e<super>−t</super> u(t)", EQ))
story.append(Paragraph(
    "y(t) = e<super>−t</super>u(t) − t · e<super>−t</super>u(t) "
    "= (1 − t) · e<super>−t</super> u(t)", RESULT))
story.append(Paragraph("1/(1+jω)² ↔ t·e⁻ᵗu(t) 변환을 합성곱으로 직접 유도해 가장 완전.", NOTE))

# ---------- [4] ----------
story.append(Paragraph("[4]  CT Filters", H3))

story.append(Paragraph("(a)  동작 기반 성질   ·   현준님", LABEL))
story.append(Paragraph(
    "CT LTI 필터는 푸리에 변환의 <b>합성곱 성질(Convolution Property)</b>에 기반을 두고 동작한다.", BODY))
story.append(Paragraph("Y(ω) = H(ω) · X(ω)", EQ))
story.append(Paragraph(
    "이 관계로부터 입력 중 원하는 주파수 대역만 통과시키고 원하지 않는 대역은 차단한다.", BODY))
story.append(Paragraph("합성곱 성질의 결과로 원하는 대역만 통과/차단된다는 동작 원리 명료.", NOTE))

story.append(Paragraph("(b)  무왜곡 조건   ·   현준님", LABEL))
story.append(Paragraph(
    "y(t) = x<sub>g</sub>(t − t<sub>d</sub>)&nbsp;&nbsp;⇔&nbsp;&nbsp;"
    "Y(ω) = X(ω) · e<super>− jω t<sub>d</sub></super>&nbsp;&nbsp;⇒&nbsp;&nbsp;"
    "H(ω) = e<super>− jω t<sub>d</sub></super>", EQ))
story.append(Paragraph("①  진폭&nbsp;&nbsp;|H(ω)| = 1 (passband),&nbsp;&nbsp;|H(ω)| = 0 (stopband)", BODY))
story.append(Paragraph("②  위상&nbsp;&nbsp;∠H(ω) = − ω · t<sub>d</sub>&nbsp;&nbsp;"
                       "(passband 내, 모든 성분이 동일한 시간 지연)", BODY))
story.append(Paragraph("시간 도메인 무왜곡 조건을 출발점으로 주파수 도메인 조건을 체계적으로 유도.", NOTE))

story.append(Paragraph("(c)  현실 필터의 완화 요소   ·   현준님", LABEL))
c_data = [
    ["항목",                            "Real-world",                    "Ideal"],
    ["①  통과대역 이득 허용오차",       "1 − δ₁ ≤ |H(ω)| ≤ 1 + δ₁",     "|H(ω)| = 1"],
    ["②  저지대역 감쇠 허용오차",       "|H(ω)| ≤ δ₂",                   "|H(ω)| = 0"],
    ["③  통과 ↔ 저지 천이대역",          "부드러운(유한 폭) 천이",        "즉시(0폭) 천이"],
]
c_p = []
for i, row in enumerate(c_data):
    if i == 0:
        c_p.append([Paragraph(x, hdrc) for x in row])
    else:
        c_p.append([Paragraph(row[0], cell), Paragraph(row[1], cellc), Paragraph(row[2], cellc)])
c_t = Table(c_p, colWidths=[5.4*cm, 6.0*cm, 4.6*cm])
c_t.setStyle(minimal_table_style(len(c_p)))
story.append(c_t)
story.append(Paragraph("통과대역·저지대역·천이대역의 3요소를 수식과 ideal 비교까지 포함해 가장 완전.", NOTE))

# ============================================================
# Section 3 — 채택 횟수
# ============================================================
story.append(Paragraph("03.  채택 횟수", H2))

sum_data = [
    ["학생",            "채택"],
    ["현준님",          "6"],
    ["민석님",          "5"],
    ["동욱님",          "1"],
    ["공통 (3명 동일)",  "2"],
    ["합계",            "14"],
]
sum_p = []
for i, row in enumerate(sum_data):
    bold = (i == 0) or (i == len(sum_data) - 1)
    fname = 'MalgunBd' if bold else 'Malgun'
    st_l = ParagraphStyle('sl', parent=cell, fontName=fname,
                          fontSize=10.5, leading=14, alignment=TA_LEFT)
    st_r = ParagraphStyle('sr', parent=cell, fontName=fname,
                          fontSize=10.5, leading=14, alignment=TA_CENTER)
    sum_p.append([Paragraph(row[0], st_l), Paragraph(row[1], st_r)])
sum_t = Table(sum_p, colWidths=[8.0*cm, 3.0*cm])
sum_t.setStyle(minimal_table_style(len(sum_p)))
story.append(sum_t)

story.append(Spacer(1, 18))
story.append(hr(thickness=0.3, color=GRAY_30))
story.append(Paragraph(
    "평가 우선순위 :&nbsp;&nbsp;정확성 → 완전성 → 명료성 → 형식.&nbsp;&nbsp;"
    "본 답안지는 위 기준에 따라 문제별 최적 답안을 선정·통합한 결과입니다.", NOTE))

doc.build(story)
print(f"PDF generated: {OUT}")
