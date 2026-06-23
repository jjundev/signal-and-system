# -*- coding: utf-8 -*-
import re, html
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, Preformatted, KeepTogether)

# ---- fonts (Korean + math glyphs) ----
pdfmetrics.registerFont(TTFont('Malgun', r'C:\Windows\Fonts\malgun.ttf'))
pdfmetrics.registerFont(TTFont('MalgunB', r'C:\Windows\Fonts\malgunbd.ttf'))
pdfmetrics.registerFontFamily('Malgun', normal='Malgun', bold='MalgunB',
                              italic='Malgun', boldItalic='MalgunB')

SRC = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\DTFT_곱셈_주기합성곱_핵심.md'
OUT = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\DTFT_곱셈_주기합성곱_핵심.pdf'

# ---- styles ----
body = ParagraphStyle('body', fontName='Malgun', fontSize=10.5, leading=16,
                      spaceAfter=5)
h1 = ParagraphStyle('h1', fontName='MalgunB', fontSize=17, leading=22,
                    spaceBefore=6, spaceAfter=10, textColor=colors.HexColor('#1a1a1a'))
h2 = ParagraphStyle('h2', fontName='MalgunB', fontSize=13, leading=18,
                    spaceBefore=12, spaceAfter=6, textColor=colors.HexColor('#234'))
quote = ParagraphStyle('quote', parent=body, leftIndent=8, textColor=colors.HexColor('#555'),
                       fontSize=9.5, leading=14)
bullet = ParagraphStyle('bullet', parent=body, leftIndent=14, bulletIndent=2, spaceAfter=2)
codest = ParagraphStyle('code', fontName='Malgun', fontSize=9, leading=13.5)

def inline(t):
    t = html.escape(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'`(.+?)`', r'<font face="Malgun" backColor="#eef0f2">\1</font>', t)
    return t

# Malgun lacks U+2212 (minus), U+2217 (asterisk op), U+2080-2089 (subscript digits)
_SUBS = {0x2212: '-', 0x2217: '*'}
for d in range(10):
    _SUBS[0x2080 + d] = str(d)
_raw = open(SRC, encoding='utf-8').read().translate(_SUBS)
lines = _raw.split('\n')
flow = []
i = 0
n = len(lines)
while i < n:
    ln = lines[i]
    # code fence
    if ln.strip().startswith('```'):
        i += 1
        buf = []
        while i < n and not lines[i].strip().startswith('```'):
            buf.append(lines[i]); i += 1
        i += 1
        txt = '\n'.join(buf)
        pre = Preformatted(txt, codest)
        tbl = Table([[pre]], colWidths=[165*mm])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f5f6f7')),
            ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#d0d3d6')),
            ('LEFTPADDING', (0, 0), (-1, -1), 7),
            ('RIGHTPADDING', (0, 0), (-1, -1), 7),
            ('TOPPADDING', (0, 0), (-1, -1), 5),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ]))
        flow.append(tbl); flow.append(Spacer(1, 5))
        continue
    # table
    if ln.strip().startswith('|') and i+1 < n and set(lines[i+1].strip()) <= set('|-: '):
        rows = []
        while i < n and lines[i].strip().startswith('|'):
            cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
            rows.append(cells); i += 1
        header = rows[0]
        data = [r for j, r in enumerate(rows) if j != 1]  # drop separator
        prows = [[Paragraph(inline(c), ParagraphStyle('tc', parent=body, fontSize=9, leading=12)) for c in r] for r in data]
        ncol = len(header)
        tbl = Table(prows, colWidths=[165*mm/ncol]*ncol)
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e8ebee')),
            ('FONTNAME', (0, 0), (-1, 0), 'MalgunB'),
            ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#bbcccc')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 5),
            ('RIGHTPADDING', (0, 0), (-1, -1), 5),
            ('TOPPADDING', (0, 0), (-1, -1), 3),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ]))
        flow.append(tbl); flow.append(Spacer(1, 6))
        continue
    s = ln.strip()
    if not s:
        i += 1; continue
    if s.startswith('## '):
        flow.append(Paragraph(inline(s[3:]), h2))
    elif s.startswith('# '):
        flow.append(Paragraph(inline(s[2:]), h1))
    elif s.startswith('> '):
        flow.append(Paragraph(inline(s[2:]), quote))
    elif s.startswith('- '):
        item = s[2:]
        item = re.sub(r'^\[ \]\s*', '☐ ', item)
        item = re.sub(r'^\[x\]\s*', '☑ ', item)
        flow.append(Paragraph('• ' + inline(item), bullet))
    else:
        flow.append(Paragraph(inline(s), body))
    i += 1

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=18*mm, bottomMargin=18*mm)
doc.build(flow)
print("Saved:", OUT)
