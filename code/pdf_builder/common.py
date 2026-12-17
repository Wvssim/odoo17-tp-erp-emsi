"""Shared ReportLab styling, replicating build_lab3_report.py's house style."""
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Table, TableStyle

pdfmetrics.registerFont(TTFont("Arial", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleL3", fontName="Arial-Bold", fontSize=19, leading=23, alignment=TA_CENTER, textColor=colors.HexColor("#17354c"), spaceAfter=8))
styles.add(ParagraphStyle(name="SubL3", fontName="Arial", fontSize=10, leading=14, alignment=TA_CENTER, textColor=colors.HexColor("#4d6575"), spaceAfter=12))
styles.add(ParagraphStyle(name="H1L3", fontName="Arial-Bold", fontSize=11, leading=14, textColor=colors.HexColor("#17354c"), spaceBefore=9, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyL3", fontName="Arial", fontSize=9, leading=13, spaceAfter=5))
styles.add(ParagraphStyle(name="SmallL3", fontName="Arial", fontSize=8, leading=11))
styles.add(ParagraphStyle(name="CapL3", fontName="Arial-Bold", fontSize=10, leading=13, textColor=colors.HexColor("#17354c"), spaceAfter=6))

def p(s, style="BodyL3"):
    return Paragraph(s, styles[style])

def tab(rows, widths):
    t = Table([[p(str(x), "SmallL3") for x in row] for row in rows], colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#dfeaf1")),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f6f9fb")]),
        ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#b3c3cf")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
        ("RIGHTPADDING", (0,0), (-1,-1), 6),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ]))
    return t

def build(out_path, story, figures, footer_text):
    for title, filename in figures:
        story.extend([PageBreak(), p(title, "CapL3"), Image(filename, width=260*mm, height=162.5*mm)])

    def footer(canvas, doc):
        canvas.setFont("Arial", 7)
        canvas.setFillColor(colors.HexColor("#567080"))
        canvas.drawString(16*mm, 9*mm, footer_text)
        canvas.drawRightString(landscape(A4)[0]-16*mm, 9*mm, f"Page {doc.page}")

    doc = SimpleDocTemplate(str(out_path), pagesize=landscape(A4), leftMargin=16*mm, rightMargin=16*mm, topMargin=13*mm, bottomMargin=16*mm)
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(out_path)
