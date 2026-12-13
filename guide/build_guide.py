# -*- coding: utf-8 -*-
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.platypus.flowables import HRFlowable

INK   = colors.HexColor("#15202B")
MUTED = colors.HexColor("#5B6B7C")
ACC   = colors.HexColor("#0B5FA5")
RULE  = colors.HexColor("#C9D4DE")
BOXBG = colors.HexColor("#EEF4F9")
WARNBG= colors.HexColor("#FDF3E7")
WARNED= colors.HexColor("#C2721A")

S = {}
S['h1']   = ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=17, leading=21,
                           textColor=INK, spaceBefore=16, spaceAfter=2)
S['h2']   = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=11.5, leading=15,
                           textColor=ACC, spaceBefore=12, spaceAfter=4)
S['body'] = ParagraphStyle('body', fontName='Helvetica', fontSize=9.6, leading=14.2,
                           textColor=INK, spaceAfter=7, alignment=TA_LEFT)
S['lead'] = ParagraphStyle('lead', fontName='Helvetica', fontSize=11, leading=16,
                           textColor=MUTED, spaceAfter=10)
S['bul']  = ParagraphStyle('bul', parent=S['body'], leftIndent=11, bulletIndent=1,
                           spaceAfter=4.5)
S['box']  = ParagraphStyle('box', fontName='Helvetica', fontSize=9.4, leading=13.6,
                           textColor=INK)
S['boxh'] = ParagraphStyle('boxh', fontName='Helvetica-Bold', fontSize=9.6, leading=13.6,
                           textColor=INK, spaceAfter=3)
S['cell'] = ParagraphStyle('cell', fontName='Helvetica', fontSize=8.7, leading=12, textColor=INK)
S['cellb']= ParagraphStyle('cellb', fontName='Helvetica-Bold', fontSize=8.7, leading=12, textColor=INK)
S['cvtitle'] = ParagraphStyle('cvtitle', fontName='Helvetica-Bold', fontSize=27, leading=32,
                              textColor=INK, alignment=TA_CENTER)
S['cvsub']   = ParagraphStyle('cvsub', fontName='Helvetica', fontSize=12.5, leading=18,
                              textColor=MUTED, alignment=TA_CENTER)
S['cvnote']  = ParagraphStyle('cvnote', fontName='Helvetica', fontSize=9, leading=13,
                              textColor=MUTED, alignment=TA_CENTER)
S['foot'] = ParagraphStyle('foot', fontName='Helvetica', fontSize=7.5, textColor=MUTED)

def P(t, st='body'): return Paragraph(t, S[st])
def B(t): return Paragraph(t, S['bul'], bulletText='•')
def NUM(n, t): return Paragraph(t, S['bul'], bulletText=f'{n}.')
def RULEF(): return HRFlowable(width='100%', thickness=0.7, color=RULE,
                               spaceBefore=3, spaceAfter=9)

def box(title, lines, bg=BOXBG, edge=ACC):
    inner = [Paragraph(title, S['boxh'])]
    for l in lines:
        inner.append(Spacer(1, 5) if not l.strip() else Paragraph(l, S['box']))
    t = Table([[inner]], colWidths=[165*mm])
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,-1),bg),
        ('LEFTPADDING',(0,0),(-1,-1),10), ('RIGHTPADDING',(0,0),(-1,-1),10),
        ('TOPPADDING',(0,0),(-1,-1),8),   ('BOTTOMPADDING',(0,0),(-1,-1),8),
        ('LINEBEFORE',(0,0),(0,-1),2.5,edge),
    ]))
    return KeepTogether([Spacer(1,3), t, Spacer(1,9)])

def table(rows, widths):
    data = [[Paragraph(c, S['cellb'] if i == 0 else S['cell']) for c in r]
            for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#E4ECF3")),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),6), ('RIGHTPADDING',(0,0),(-1,-1),6),
        ('TOPPADDING',(0,0),(-1,-1),5),  ('BOTTOMPADDING',(0,0),(-1,-1),5),
        ('LINEBELOW',(0,0),(-1,-2),0.4,RULE),
        ('BOX',(0,0),(-1,-1),0.6,RULE),
    ]))
    return KeepTogether([Spacer(1,2), t, Spacer(1,9)])

def build(path, title, subtitle, note, blocks, footer, meta_title=None):
    doc = BaseDocTemplate(path, pagesize=A4,
                          leftMargin=22*mm, rightMargin=23*mm,
                          topMargin=18*mm, bottomMargin=17*mm,
                          title=(meta_title or title.replace('<br/>', ' ')),
                          author='israel-job-pipeline')
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='n')
    def deco(canvas, d):
        canvas.saveState()
        if canvas.getPageNumber() > 1:
            canvas.setFont('Helvetica', 7.5)
            canvas.setFillColor(MUTED)
            canvas.drawString(doc.leftMargin, 11*mm, footer)
            canvas.drawRightString(A4[0]-doc.rightMargin, 11*mm, str(canvas.getPageNumber()))
            canvas.setStrokeColor(RULE); canvas.setLineWidth(0.5)
            canvas.line(doc.leftMargin, 14*mm, A4[0]-doc.rightMargin, 14*mm)
        canvas.restoreState()
    doc.addPageTemplates([PageTemplate(id='all', frames=[frame], onPage=deco)])
    story = [Spacer(1, 48*mm), P(title,'cvtitle'), Spacer(1,5), P(subtitle,'cvsub'),
             Spacer(1,14), HRFlowable(width='42%', thickness=1.2, color=ACC,
                                      hAlign='CENTER'),
             Spacer(1,14), P(note,'cvnote'), PageBreak()]
    story += blocks
    doc.build(story)
    return path
