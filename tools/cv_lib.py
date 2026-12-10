"""One-page ATS CV builder. build(out, spec) with spec keys:
headline, summary, sections: list of (title, items) where items are
('job', company, place, [(role, dates, [bullets])]) | ('para', text) | ('sub', text) | ('bullets', [..]) | ('edu',)
"""
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus.flowables import HRFlowable
import json, os

_HERE = os.path.dirname(os.path.abspath(__file__))
_PROFILE_PATH = os.environ.get("JOBSEARCH_PROFILE",
                               os.path.join(os.path.dirname(_HERE), "profile.json"))
try:
    with open(_PROFILE_PATH, encoding="utf-8") as _f:
        PROFILE = json.load(_f)
except FileNotFoundError:
    raise SystemExit(
        "Falta profile.json.\n"
        "Copia profile.example.json a profile.json y rellenalo antes de generar CVs.")
ID = PROFILE["identity"]

F, FB, FI = "Helvetica", "Helvetica-Bold", "Helvetica-Oblique"
S = 9.6
name = ParagraphStyle("n", fontName=FB, fontSize=17, alignment=TA_CENTER, leading=20)
contact = ParagraphStyle("c", fontName=F, fontSize=8.4, alignment=TA_CENTER, leading=11)
sec = ParagraphStyle("s", fontName=FB, fontSize=10.5, leading=13, spaceBefore=6)
body = ParagraphStyle("b", fontName=F, fontSize=S, leading=12)
bullet = ParagraphStyle("bu", parent=body, leftIndent=12, bulletIndent=3)
left_b = ParagraphStyle("lb", fontName=FB, fontSize=S, leading=12)
left_i = ParagraphStyle("li", fontName=FI, fontSize=S, leading=12)
right_b = ParagraphStyle("rb", parent=left_b, alignment=2)
right_i = ParagraphStyle("ri", parent=left_i, alignment=2)
W = A4[0] - 2 * 40

EDU = [tuple(e) for e in PROFILE["education"]]


def build(out, spec):
    story = []

    def section(t):
        story.append(Paragraph(t, sec))
        story.append(HRFlowable(width="100%", thickness=0.8, color="black", spaceBefore=1, spaceAfter=3))

    def row(l, r, ls, rs, lw=0.72):
        t = Table([[Paragraph(l, ls), Paragraph(r, rs)]], colWidths=[W * lw, W * (1 - lw)])
        t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                               ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                               ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        story.append(t)

    story.append(Paragraph(ID["full_name"].upper(), name))
    if spec.get("headline"):
        story.append(Paragraph(spec["headline"], contact))
    story.append(Paragraph(" | ".join([ID["city"], ID["phone"], ID["email"], ID["linkedin"]]), contact))
    section("PROFESSIONAL SUMMARY")
    story.append(Paragraph(spec["summary"], body))
    for title, items in spec["sections"]:
        section(title)
        for it in items:
            k = it[0]
            if k == "job":
                _, comp, place, roles = it
                row(comp, place, left_b, right_b)
                for role, dates, bl in roles:
                    row(role, dates, left_i, right_i)
                    for b in bl:
                        story.append(Paragraph(b, bullet, bulletText="•"))
                story.append(Spacer(1, 3))
            elif k == "para":
                story.append(Paragraph(it[1], body))
                story.append(Spacer(1, 2))
            elif k == "sub":
                story.append(Paragraph(it[1], left_b))
            elif k == "bullets":
                for b in it[1]:
                    story.append(Paragraph(b, bullet, bulletText="•"))
            elif k == "edu":
                for l, r, lw, d in EDU:
                    row(l, r, left_b, right_b, lw)
                    story.append(Paragraph(d, body))
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=40, rightMargin=40, topMargin=34, bottomMargin=30,
                            title=ID["full_name"] + " - CV", author=ID["full_name"])
    doc.build(story)
    from pypdf import PdfReader
    return len(PdfReader(out).pages)
