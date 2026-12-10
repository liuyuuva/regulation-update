#!/usr/bin/env python3
"""Build one PDF summary per UN Regulation from regulation_data.py.

Usage: python3 tools/build_summaries.py [output_dir]
Requires: reportlab
"""
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (KeepTogether, ListFlowable, ListItem, Paragraph,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

import regulation_data as data

INK = colors.HexColor("#1b2733")
MUTED = colors.HexColor("#5b6875")
RULE = colors.HexColor("#d5dbe1")
BAND = colors.HexColor("#17324d")
PALE = colors.HexColor("#f3f6f9")

STATUS = {
    "IN FORCE": ("#1f6f43", "In force"),
    "ADOPTED": ("#1d5fa8", "Adopted by WP.29"),
    "VOTED": ("#6a4fb3", "Sent to WP.29 vote"),
    "GR APPROVED": ("#b06a00", "Approved by working party"),
    "PROPOSED": ("#8a5a2b", "Proposed"),
    "IN WORK": ("#5b6875", "In development"),
}
ORDER = ["IN FORCE", "ADOPTED", "VOTED", "GR APPROVED", "PROPOSED", "IN WORK"]

S = dict(
    h2=ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12.5, leading=16,
                      textColor=BAND, spaceBefore=12, spaceAfter=6, keepWithNext=1),
    body=ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13.5,
                        textColor=INK, alignment=TA_LEFT),
    small=ParagraphStyle("small", fontName="Helvetica", fontSize=8.5, leading=12,
                         textColor=MUTED),
    cell=ParagraphStyle("cell", fontName="Helvetica", fontSize=8.5, leading=11.5,
                        textColor=INK),
    cellb=ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=8.5, leading=11.5,
                         textColor=INK),
    th=ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=8, leading=10,
                      textColor=colors.white),
    item=ParagraphStyle("item", fontName="Helvetica-Bold", fontSize=10.5, leading=14,
                        textColor=INK, spaceBefore=8, spaceAfter=1),
    meta=ParagraphStyle("meta", fontName="Helvetica", fontSize=8.5, leading=12,
                        textColor=MUTED, spaceAfter=3),
)


def tag(status):
    color, label = STATUS[status]
    return '<font color="%s"><b>%s</b></font>' % (color, label.upper())


def bullets(lines, style="body"):
    return ListFlowable(
        [ListItem(Paragraph(escape(t), S[style]), leftIndent=14) for t in lines],
        bulletType="bullet", bulletFontSize=6, bulletOffsetY=-2, leftIndent=14,
        bulletColor=MUTED)


def page_frame(reg):
    def draw(canvas, doc):
        w, h = letter
        canvas.saveState()
        if doc.page == 1:
            canvas.setFillColor(BAND)
            canvas.rect(0, h - 1.45 * inch, w, 1.45 * inch, stroke=0, fill=1)
            canvas.setFillColor(colors.white)
            canvas.setFont("Helvetica", 9)
            canvas.drawString(0.75 * inch, h - 0.5 * inch,
                              "UN REGULATION UPDATE  |  " + data.WINDOW.upper())
            canvas.setFont("Helvetica-Bold", 22)
            canvas.drawString(0.75 * inch, h - 0.88 * inch, "UN Regulation No. " + reg["num"])
            canvas.setFont("Helvetica", 12)
            canvas.drawString(0.75 * inch, h - 1.13 * inch, reg["title"])
            canvas.setFont("Helvetica", 8.5)
            canvas.drawString(0.75 * inch, h - 1.32 * inch, reg["scope"])
        else:
            canvas.setFillColor(MUTED)
            canvas.setFont("Helvetica", 8)
            canvas.drawString(0.75 * inch, h - 0.5 * inch,
                              "UN Regulation No. %s  |  %s" % (reg["num"], reg["title"]))
            canvas.setStrokeColor(RULE)
            canvas.line(0.75 * inch, h - 0.57 * inch, w - 0.75 * inch, h - 0.57 * inch)
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(0.75 * inch, 0.5 * inch, "Prepared " + data.PREPARED +
                          ". Secondary-source summary; verify against UNECE texts before use.")
        canvas.drawRightString(w - 0.75 * inch, 0.5 * inch, "Page %d" % doc.page)
        canvas.restoreState()
    return draw


def build(reg, outdir):
    path = os.path.join(outdir, "%s_update_2026-06_to_2026-12.pdf" % reg["slug"])
    doc = SimpleDocTemplate(
        path, pagesize=letter, leftMargin=0.75 * inch, rightMargin=0.75 * inch,
        topMargin=0.8 * inch, bottomMargin=0.8 * inch,
        title="UN Regulation No. %s update, %s" % (reg["num"], data.WINDOW),
        author="Regulation update", subject=reg["title"])
    story = [Spacer(1, 0.85 * inch)]

    story.append(Paragraph("Key points", S["h2"]))
    story.append(bullets(reg["headline"]))

    items = sorted(reg["items"], key=lambda i: ORDER.index(i[0]))

    story.append(Paragraph("Status at a glance", S["h2"]))
    rows = [[Paragraph(t, S["th"]) for t in ("Stage", "Change", "When", "Document")]]
    for status, title, when, docref, _ in items:
        rows.append([Paragraph(tag(status), S["cell"]), Paragraph(escape(title), S["cellb"]),
                     Paragraph(escape(when), S["cell"]), Paragraph(escape(docref), S["cell"])])
    table = Table(rows, colWidths=[1.15 * inch, 2.45 * inch, 1.85 * inch, 1.55 * inch],
                  repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BAND),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE]),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(table)

    lead = [Paragraph("Detail", S["h2"])]
    for status, title, when, docref, lines in items:
        head = lead + [Paragraph(escape(title), S["item"]),
                Paragraph("%s &nbsp;|&nbsp; %s &nbsp;|&nbsp; %s"
                          % (tag(status), escape(when), escape(docref)), S["meta"])]
        story.append(KeepTogether(head + [bullets(lines[:1])]))
        lead = []
        if lines[1:]:
            story.append(bullets(lines[1:]))

    story.append(Paragraph("Verification notes", S["h2"]))
    story.append(bullets(reg["notes"] + data.COMMON_NOTES))

    story.append(Paragraph("Sources", S["h2"]))
    story.append(Paragraph(
        "GAR = globalautoregs.com, an independent tracker of WP.29 documents. Official texts "
        "are published by UNECE.", S["small"]))
    story.append(Spacer(1, 4))
    for name, url in reg["sources"]:
        story.append(Paragraph(
            '%s<br/><font color="#1d5fa8"><link href="%s">%s</link></font>'
            % (escape(name), escape(url), escape(url)), S["small"]))
        story.append(Spacer(1, 3))

    draw = page_frame(reg)
    doc.build(story, onFirstPage=draw, onLaterPages=draw)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "summaries/2026-12"
    os.makedirs(out, exist_ok=True)
    for reg in data.REGS:
        print(build(reg, out))
