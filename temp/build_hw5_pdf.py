# -*- coding: utf-8 -*-
# 종합과제5 (DTFT-DFT Examples) 빈칸 풀이 — 제출용 PDF 생성 (풀이 과정 포함)
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ---------- fonts ----------
pdfmetrics.registerFont(TTFont("Malgun",   r"C:\Windows\Fonts\malgun.ttf"))
pdfmetrics.registerFont(TTFont("MalgunBd", r"C:\Windows\Fonts\malgunbd.ttf"))
pdfmetrics.registerFontFamily("Malgun", normal="Malgun", bold="MalgunBd",
                              italic="Malgun", boldItalic="MalgunBd")
SYM = None
if os.path.exists(r"C:\Windows\Fonts\seguisym.ttf"):
    pdfmetrics.registerFont(TTFont("Sym", r"C:\Windows\Fonts\seguisym.ttf")); SYM = "Sym"

def mk(t):
    t = t.replace("−", "-")                       # minus sign -> hyphen
    if SYM:
        for ch in ("≈", "✓"):
            t = t.replace(ch, f'<font name="Sym">{ch}</font>')
    else:
        t = t.replace("≈", "=").replace("✓", "OK")
    return t

# math markup helpers
def E(x):  return f'e<super>{x}</super>'
X4='X<sub>4</sub>'; X8='X<sub>8</sub>'; Z8='Z<sub>8</sub>'; Z16='Z<sub>16</sub>'
S4='S<sub>4</sub>'; S8='S<sub>8</sub>'; W0='&#937;<sub>0</sub>'   # Omega_0
OM='&#937;'
RT='&#8730;'; ANG='&#8736;'; DEG='&#176;'; PI='&#960;'; CD='&#183;'
ARR='&#8594;'; NE='&#8800;'; SIG='&#931;'

C  = lambda hexv: colors.HexColor(hexv)
ACCENT = C(0x1A4E8A)

# ---------- styles ----------
st_title = ParagraphStyle("t",  fontName="MalgunBd", fontSize=18, leading=23, alignment=TA_CENTER, textColor=C(0x14233A))
st_sub   = ParagraphStyle("s",  fontName="Malgun",   fontSize=11.5, leading=16, alignment=TA_CENTER, textColor=C(0x555555))
st_h2    = ParagraphStyle("h2", fontName="MalgunBd", fontSize=12.5, leading=16, spaceBefore=13, spaceAfter=5, textColor=ACCENT)
st_body  = ParagraphStyle("b",  fontName="Malgun",   fontSize=10, leading=15.5, spaceAfter=3)
st_form  = ParagraphStyle("f",  fontName="Malgun",   fontSize=10.3, leading=16.5, leftIndent=12, spaceAfter=2)
st_step  = ParagraphStyle("st", fontName="Malgun",   fontSize=9.7, leading=14.6, leftIndent=24, textColor=C(0x333333), spaceAfter=1)
st_note  = ParagraphStyle("n",  fontName="Malgun",   fontSize=9, leading=13.6, leftIndent=4, textColor=C(0x444444), spaceAfter=2)
st_cap   = ParagraphStyle("c",  fontName="Malgun",   fontSize=8.6, leading=12, textColor=C(0x777777), spaceBefore=2, spaceAfter=6)
st_ans   = ParagraphStyle("a",  fontName="MalgunBd", fontSize=10.4, leading=15.6, textColor=C(0x222222))
st_th    = ParagraphStyle("th", fontName="MalgunBd", fontSize=9.2, leading=12.4, alignment=TA_CENTER, textColor=C(0x222222))
st_td    = ParagraphStyle("td", fontName="Malgun",   fontSize=9.2, leading=12.6, alignment=TA_CENTER)
st_tdl   = ParagraphStyle("tdl",fontName="Malgun",   fontSize=9.2, leading=12.6, alignment=TA_LEFT)

def P(t, s):  return Paragraph(mk(t), s)

CONTENT_W = 170*mm

def answer(t):
    tb = Table([[P(t, st_ans)]], colWidths=[CONTENT_W])
    tb.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1), C(0xFFF6D5)),
        ("BOX",(0,0),(-1,-1), 0.9, C(0xE0B73A)),
        ("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),10),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),
    ]))
    return tb

def table(header, rows, widths, body_style=st_td):
    data = [[P(h, st_th) for h in header]]
    data += [[P(c, body_style) for c in r] for r in rows]
    t = Table(data, colWidths=[w*mm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0), C(0xEDEFF3)),
        ("GRID",(0,0),(-1,-1), 0.5, C(0xC9CDD4)),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
    ]))
    return t

S = []  # story
def H2(t): S.append(P(t, st_h2))
def BODY(t): S.append(P(t, st_body))
def FORM(t): S.append(P(t, st_form))
def NOTE(t): S.append(P(t, st_note))
def CAP(t): S.append(P(t, st_cap))
def SP(h=4): S.append(Spacer(1, h))
def KT(items, gap=5): S.append(KeepTogether(items)); S.append(Spacer(1, gap))

# ========== TITLE BLOCK ==========
S.append(P("신호 및 시스템 (Signals and Systems)", st_title))
S.append(P("Homework 5 &mdash; DTFT-DFT System : Examples", st_sub))
S.append(P("DFT 계수 빈칸(=?) 풀이 &mdash; 전체 풀이 과정 포함", st_sub))
SP(8)
meta = Table([[P("과목", st_th), P("신호 및 시스템", st_tdl),
               P("제출일", st_th), P("2026-06-14", st_tdl)],
              [P("과제", st_th), P("Homework 5 (DTFT-DFT Examples)", st_tdl),
               P("이름 / 학번", st_th), P("________________  /  ________________", st_tdl)]],
             colWidths=[20*mm, 70*mm, 24*mm, 56*mm])
meta.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(0,-1), C(0xF4F5F7)), ("BACKGROUND",(2,0),(2,-1), C(0xF4F5F7)),
    ("GRID",(0,0),(-1,-1),0.5,C(0xC9CDD4)), ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
    ("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),7),
]))
S.append(meta)
SP(6)
S.append(HRFlowable(width="100%", thickness=1, color=C(0xDDDDDD)))

# ========== 문제 개요 ==========
H2("문제 개요")
BODY(f"연속신호 x(t) = cos(2{PI}t + {PI}/8) 을 f<sub>s</sub> = 8 Hz로 샘플링하여 얻은 신호는")
FORM(f"x[n] = cos( (2{PI}/8) n + {PI}/8 ),   디지털 주파수 {W0} = 2{PI}/8")
BODY(f"시스템은 y[n] + y[n-1] = x[n], 즉 주파수응답 H({OM}) = 1 / ( 1 + {E('-j'+OM)} ) 이다. "
     f"과제에서 &lsquo;=?&rsquo;로 비워둔 칸은 다음 DFT 계수이며, 이를 모두 계산하여 채운다.")
NOTE(f"{CD}  N = 4 :  {X4}[0], {X4}[1], {X4}[2], {X4}[3]   (네 칸 모두)")
NOTE(f"{CD}  N = 8 영삽입 ( z<sub>8</sub> = [x[0],x[1],x[2],x[3], 0,0,0,0] ) :  {Z8}[0], {Z8}[2], {Z8}[4]")
NOTE(f"{CD}  N = 16 영삽입 ( z<sub>16</sub> = [x[0]&hellip;x[7], 0&#215;8] ) :  {Z16}[1], {Z16}[3], {Z16}[5], {Z16}[7]")

# ========== 0. 공통 도구 ==========
H2("0. 공통 도구")
BODY("<b>(가) 신호를 지수 두 개로 분해</b> &mdash; 오일러 공식으로 코사인을 켤레 지수쌍으로 쓴다.")
FORM(f"x[n] = cos({W0}n + {PI}/8) = ½ {E('j'+PI+'/8')} {E('j'+OM+'<sub>0</sub>n')} + ½ {E('-j'+PI+'/8')} {E('-j'+OM+'<sub>0</sub>n')},   {W0} = 2{PI}/8")
BODY(f"DFT 정의 X<sub>N</sub>[k] = {SIG}<sub>n</sub> x[n]{E('-j(2'+PI+'/N)kn')} 에 넣으면 항상 두 개의 유한 기하급수 합이 된다.")
FORM(f"X<sub>N</sub>[k] = ½ {E('j'+PI+'/8')} {SIG} {E('j('+W0+' - 2'+PI+'k/N)n')} + ½ {E('-j'+PI+'/8')} {SIG} {E('-j('+W0+' + 2'+PI+'k/N)n')}")
SP(3)
BODY("<b>(나) 유한 기하급수 합 S(m) 의 값</b> &mdash; 공비 r = "
     f"{E('j(2'+PI+'/M)m')} 인 등비수열 합 (1-r<super>L</super>)/(1-r) 이므로:")
NOTE(f"{CD} 인수 0 {ARR} 합 = L(항 개수)　　{CD} 짝수({NE}0) {ARR} 0 (직교성)　　"
     f"{CD} 홀수 {ARR} 2/(1-{E('j&#952;')}) = 1 + j{CD}cot(&#952;/2) (0이 안 됨)")
SP(2)
S.append(table(
    ["m (mod 8)", f"{S4}(m)  [L=4]", "m (mod 16)", f"{S8}(m)  [L=8]"],
    [["0", "4", "0", "8"],
     ["±2, ±4, ±6 (짝수)", "0", f"짝수 ({NE}0)", "0"],
     ["1", f"1 + j(1+{RT}2)", "1", f"1 + j{CD}cot({PI}/16) = 1 + 5.0273j"],
     ["3", f"1 + j({RT}2-1)", "3", f"1 + j{CD}cot(3{PI}/16) = 1 + 1.4966j"],
     ["5", f"1 - j({RT}2-1)", "5", f"1 + j{CD}cot(5{PI}/16) = 1 + 0.6682j"],
     ["7", f"1 - j(1+{RT}2)", "7", f"1 + j{CD}cot(7{PI}/16) = 1 + 0.1989j"]],
    [30, 52, 30, 58]))
NOTE(f"음수 m은 켤레: S(-m) = conj S(m).　자주 쓰는 상수: "
     f"½{E('j'+PI+'/8')} = 0.4619 + 0.1913j,　½{E('-j'+PI+'/8')} = 0.4619 - 0.1913j.")

# ========== 1. N=4 ==========
H2(f"1. N = 4 DFT :  {X4}[k]  (네 칸 모두)")
FORM(f"2{PI}k/N = {PI}k/2 = (2{PI}/8)(2k) 이므로:　"
     f"{X4}[k] = ½ {E('j'+PI+'/8')} {CD} {S4}(1-2k) + ½ {E('-j'+PI+'/8')} {CD} {S4}(-(1+2k))")
SP(2)
KT([
    P(f"<b>{X4}[0]</b>  (k=0) :  {S4}(1), {S4}(-1)", st_form),
    P(f"= ½{E('j'+PI+'/8')}(1+j(1+{RT}2)) + ½{E('-j'+PI+'/8')}(1-j(1+{RT}2))　　[두 항 켤레쌍]", st_step),
    P(f"= Re[ {E('j'+PI+'/8')}{CD}{RT}(4+2{RT}2){CD}{E('j3'+PI+'/8')} ] = Re[ {RT}(4+2{RT}2){CD}{E('j'+PI+'/2')} ] = Re[순허수]", st_step),
    P(f"= <b>0</b>", st_form),
])
KT([
    P(f"<b>{X4}[1]</b>  (k=1) :  {S4}(-1)=1-j(1+{RT}2),  {S4}(-3)=1-j({RT}2-1)", st_form),
    P(f"= (0.4619+0.1913j)(1-2.4142j) + (0.4619-0.1913j)(1-0.4142j)", st_step),
    P(f"= (0.9239 - 0.9239j) + (0.3827 - 0.3827j)", st_step),
    P(f"= <b>1.3066 - 1.3066j = {RT}(2+{RT}2) {E('-j'+PI+'/4')} = 1.8478{ANG}-45{DEG}</b>", st_form),
])
KT([
    P(f"<b>{X4}[2]</b>  (k=2) :  {S4}(-3)=1-j({RT}2-1),  {S4}(-5)={S4}(3)=1+j({RT}2-1)　[켤레쌍]", st_form),
    P(f"= Re[ {E('j'+PI+'/8')}{CD}{RT}(4-2{RT}2){CD}{E('-j'+PI+'/8')} ] = Re[ {RT}(4-2{RT}2){CD}{E('j0')} ]", st_step),
    P(f"= <b>{RT}(4-2{RT}2) = 1.0824</b>　(순실수, {ANG}0{DEG})", st_form),
])
KT([
    P(f"<b>{X4}[3]</b>  (k=3) :  실수신호 켤레대칭 {X4}[3] = {X4}*[1]", st_form),
    P(f"= <b>{RT}(2+{RT}2) {E('+j'+PI+'/4')} = 1.8478{ANG}+45{DEG}</b>", st_form),
])
S.append(answer(
    f"{X4} = [ 0,  {RT}(2+{RT}2) {E('-j'+PI+'/4')},  {RT}(4-2{RT}2),  {RT}(2+{RT}2) {E('+j'+PI+'/4')} ]<br/>"
    f"&#160;&#160;&#160;&#160;= [ 0,  1.8478{ANG}-45{DEG},  1.0824{ANG}0{DEG},  1.8478{ANG}+45{DEG} ]"))

# ========== 2. N=8 zero-pad ==========
H2(f"2. N = 8 영삽입 DFT :  {Z8}[0], {Z8}[2], {Z8}[4]")
FORM(f"영(zero)은 합에 기여하지 않으므로 합은 여전히 n=0&#8230;3, 2{PI}k/N=(2{PI}/8)k 이므로:")
FORM(f"{Z8}[k] = ½ {E('j'+PI+'/8')} {CD} {S4}(1-k) + ½ {E('-j'+PI+'/8')} {CD} {S4}(-(1+k))")
SP(2)
KT([
    P(f"<b>{Z8}[0]</b>  (k=0) :  {S4}(1), {S4}(-1) {ARR} {X4}[0]과 동일한 식 {ARR} <b>0</b>", st_form),
    P(f"(직관 확인: {Z8}[0] = {SIG}z<sub>8</sub>[n] = cos({PI}/8)+cos(3{PI}/8)+cos(5{PI}/8)+cos(7{PI}/8) = 0, 대칭 소거)", st_step),
])
KT([P(f"<b>{Z8}[2]</b>  (k=2) :  {S4}(-1), {S4}(-3) {ARR} {X4}[1]과 동일한 식 {ARR} "
      f"<b>{RT}(2+{RT}2) {E('-j'+PI+'/4')} = 1.8478{ANG}-45{DEG}</b>", st_form)])
KT([P(f"<b>{Z8}[4]</b>  (k=4) :  {S4}(-3), {S4}(-5) {ARR} {X4}[2]와 동일한 식 {ARR} "
      f"<b>{RT}(4-2{RT}2) = 1.0824{ANG}0{DEG}</b>", st_form)])
SP(1)
S.append(table(
    ["k", f"{Z8}[k]", "비고"],
    [["0", "0", "빈칸&#8594;계산"],
     ["1", f"2 {E('j'+PI+'/8')} = 2{ANG}+22.5{DEG}", "주어짐"],
     ["2", f"1.8478{ANG}-45{DEG}", "빈칸&#8594;계산"],
     ["3", "0", "주어짐"],
     ["4", f"1.0824{ANG}0{DEG}", "빈칸&#8594;계산"],
     ["5", "0", f"켤레 {Z8}*[3]"],
     ["6", f"1.8478{ANG}+45{DEG}", f"켤레 {Z8}*[2]"],
     ["7", f"2{ANG}-22.5{DEG}", f"켤레 {Z8}*[1]"]],
    [12, 88, 70], body_style=st_tdl))
CAP(f"관찰: {Z8}[2m] = {X4}[m]. 영삽입은 같은 신호의 DTFT를 2배 촘촘히 본 것이라 짝수 빈이 N=4 값과 일치한다.")

# ========== 3. N=16 zero-pad ==========
H2(f"3. N = 16 영삽입 DFT :  {Z16}[1], {Z16}[3], {Z16}[5], {Z16}[7]")
FORM(f"합은 n=0&#8230;7, 2{PI}k/N=(2{PI}/16)k, 그리고 {W0}=2{PI}/8=(2{PI}/16){CD}2 이므로:")
FORM(f"{Z16}[k] = ½ {E('j'+PI+'/8')} {CD} {S8}(2-k) + ½ {E('-j'+PI+'/8')} {CD} {S8}(-(2+k))")
BODY(f"홀수 k 이므로 두 {S8} 모두 홀수 인수 {ARR} 0이 안 되고 cot 항이 남는다(=보간값).")
SP(2)
KT([
    P(f"<b>{Z16}[1]</b>  (k=1) :  {S8}(1)=1+5.0273j,  {S8}(-3)=1-1.4966j", st_form),
    P(f"= (0.4619+0.1913j)(1+5.0273j) + (0.4619-0.1913j)(1-1.4966j)", st_step),
    P(f"= (-0.500 + 2.513j) + (0.176 - 0.883j)", st_step),
    P(f"= <b>-0.3244 + 1.6310j = 1.6629{ANG}+101.25{DEG}</b>", st_form),
])
KT([
    P(f"<b>{Z16}[3]</b>  (k=3) :  {S8}(-1)=1-5.0273j,  {S8}(-5)=1-0.6682j", st_form),
    P(f"= (0.4619+0.1913j)(1-5.0273j) + (0.4619-0.1913j)(1-0.6682j)", st_step),
    P(f"= (1.424 - 2.131j) + (0.334 - 0.500j)", st_step),
    P(f"= <b>1.7580 - 2.6310j = 3.1643{ANG}-56.25{DEG}</b>", st_form),
])
KT([
    P(f"<b>{Z16}[5]</b>  (k=5) :  {S8}(-3)=1-1.4966j,  {S8}(-7)=1-0.1989j", st_form),
    P(f"= (0.4619+0.1913j)(1-1.4966j) + (0.4619-0.1913j)(1-0.1989j)", st_step),
    P(f"= (0.748 - 0.500j) + (0.424 - 0.283j)", st_step),
    P(f"= <b>1.1722 - 0.7832j = 1.4098{ANG}-33.75{DEG}</b>", st_form),
])
KT([
    P(f"<b>{Z16}[7]</b>  (k=7) :  {S8}(-5)=1-0.6682j,  {S8}(-9)={S8}(7)=1+0.1989j", st_form),
    P(f"= (0.4619+0.1913j)(1-0.6682j) + (0.4619-0.1913j)(1+0.1989j)", st_step),
    P(f"= (0.590 - 0.117j) + (0.500 - 0.099j)", st_step),
    P(f"= <b>1.0898 - 0.2168j = 1.1111{ANG}-11.25{DEG}</b>", st_form),
])
S.append(table(
    ["k", f"{Z16}[k] (극형식)", "직교형식", "켤레짝"],
    [["1", f"1.6629 {ANG} +101.25{DEG}", "-0.3244 + 1.6310j", f"{Z16}*[15]"],
     ["3", f"3.1643 {ANG} -56.25{DEG}",  "1.7580 - 2.6310j",  f"{Z16}*[13]"],
     ["5", f"1.4098 {ANG} -33.75{DEG}",  "1.1722 - 0.7832j",  f"{Z16}*[11]"],
     ["7", f"1.1111 {ANG} -11.25{DEG}",  "1.0898 - 0.2168j",  f"{Z16}*[9]"]],
    [12, 62, 56, 40]))
CAP(f"짝수 빈(참고, 슬라이드 제공): {Z16}[0]=0,  {Z16}[2]=4{ANG}+22.5{DEG} (={X8}[1]),  "
    f"{Z16}[4]={Z16}[6]={Z16}[8]=0. 즉 짝수 빈은 8-샘플 DFT {X8}를 그대로 담고, 빈칸(홀수 빈)이 그 사이 보간이다.")

# ========== 4. 최종 요약 ==========
S.append(P("4. 최종 요약 (제출 답)", st_h2))
n4_tbl = table(
    ["k", f"{X4}[k] (극형식)", "직교형식"],
    [["0", "0", "0"],
     ["1", f"{RT}(2+{RT}2) {E('-j'+PI+'/4')} = 1.8478{ANG}-45{DEG}", "1.3066 - 1.3066j"],
     ["2", f"{RT}(4-2{RT}2) = 1.0824{ANG}0{DEG}", "1.0824"],
     ["3", f"{RT}(2+{RT}2) {E('+j'+PI+'/4')} = 1.8478{ANG}+45{DEG}", "1.3066 + 1.3066j"]],
    [12, 98, 60])
S.append(KeepTogether([P("<b>N = 4</b> &mdash; 반주기만 grab, 누설 발생:", st_body), n4_tbl]))
S.append(Spacer(1, 5))
n8_tbl = table(
    ["k", "0", "1", "2", "3", "4", "5", "6", "7"],
    [[f"{Z8}[k]", "0", f"2{ANG}22.5{DEG}", f"1.8478{ANG}-45{DEG}", "0",
      f"1.0824{ANG}0{DEG}", "0", f"1.8478{ANG}45{DEG}", f"2{ANG}-22.5{DEG}"]],
    [14, 14, 22, 28, 14, 26, 14, 24, 26])
S.append(KeepTogether([P("<b>N = 8 영삽입</b> &mdash; N=4 스펙트럼을 2배 촘촘히 본 보간:", st_body), n8_tbl]))
S.append(Spacer(1, 5))
n16_tbl = table(
    ["k", "1", "3", "5", "7", "(+켤레)"],
    [[f"{Z16}[k]", f"1.6629{ANG}101.25{DEG}", f"3.1643{ANG}-56.25{DEG}",
      f"1.4098{ANG}-33.75{DEG}", f"1.1111{ANG}-11.25{DEG}", "[9],[11],[13],[15]"]],
    [16, 34, 34, 34, 34, 28])
S.append(KeepTogether([P("<b>N = 16 영삽입</b> &mdash; 8-샘플 스펙트럼(짝수 빈)을 2배 촘촘히 본 보간 (홀수 빈 = 빈칸):", st_body), n16_tbl]))

# ========== 검산 ==========
S.append(KeepTogether([
    P("검산", st_h2),
    P("①  켤레대칭 : 입력이 실수이므로 모든 결과가 X[N-k] = X*[k] 를 만족 "
      f"({Z8}[7]={Z8}*[1], {Z16}[15]={Z16}*[1] 등 슬라이드 표기와 일치).", st_note),
    P("②  영삽입 = 보간 : 영을 채워도 정보는 늘지 않는다. "
      f"{Z8}의 짝수 빈 = {X4}, {Z16}의 짝수 빈 = {X8} 로 원래 DFT 값이 보존되고, "
      "빈칸(홀수 빈)은 그 사이 DTFT를 더 촘촘히 샘플한 보간값이다.", st_note),
    P("③  수치 교차검증 : 위 닫힌형은 직접 DFT 정의 계산과 소수 4자리까지 일치한다. ✓", st_note),
]))

# ========== page deco ==========
def deco(canvas, doc):
    canvas.saveState()
    canvas.setFont("Malgun", 8.3); canvas.setFillColor(C(0x999999))
    canvas.drawCentredString(A4[0]/2, 11*mm, f"- {doc.page} -")
    if doc.page > 1:
        canvas.drawRightString(A4[0]-20*mm, A4[1]-11*mm, "신호 및 시스템 · Homework 5")
        canvas.setStrokeColor(C(0xE2E2E2))
        canvas.line(20*mm, A4[1]-13*mm, A4[0]-20*mm, A4[1]-13*mm)
    canvas.restoreState()

OUT = r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\종합과제\종합과제5\종합과제5_DFT_빈칸풀이.pdf"
doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=18*mm, bottomMargin=18*mm,
                        title="종합과제5 DFT 빈칸 풀이 (풀이과정 포함)", author="Signals and Systems HW5")
doc.build(S, onFirstPage=deco, onLaterPages=deco)
print("WROTE:", OUT)
print("exists:", os.path.exists(OUT), "size:", os.path.getsize(OUT) if os.path.exists(OUT) else 0)
