#!/usr/bin/env python3
"""
Generate detailed SEO audit PDF for hexaaiagency.com
Uses ReportLab for professional PDF output.
"""

import os
import re
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm, cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

# ─── BRAND COLOURS ──────────────────────────────────────────────────────────
BRAND_DARK   = HexColor('#0F172A')   # near-black
BRAND_ACCENT = HexColor('#6366F1')   # indigo
BRAND_LIGHT  = HexColor('#EEF2FF')   # soft indigo bg
BRAND_GREEN  = HexColor('#16A34A')
BRAND_ORANGE = HexColor('#EA580C')
BRAND_RED    = HexColor('#DC2626')
BRAND_YELLOW = HexColor('#CA8A04')
BRAND_GREY   = HexColor('#64748B')
BRAND_LGREY  = HexColor('#F1F5F9')
WHITE        = colors.white

PAGE_W, PAGE_H = A4
MARGIN = 20 * mm

# ─── STYLES ─────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()

def S(name, **kw):
    """Create a ParagraphStyle."""
    return ParagraphStyle(name, **kw)

styles = {
    'cover_agency': S('cover_agency',
        fontName='Helvetica', fontSize=11, textColor=BRAND_ACCENT,
        spaceAfter=4, alignment=TA_CENTER),
    'cover_title': S('cover_title',
        fontName='Helvetica-Bold', fontSize=28, textColor=WHITE,
        spaceAfter=8, leading=34, alignment=TA_CENTER),
    'cover_subtitle': S('cover_subtitle',
        fontName='Helvetica', fontSize=13, textColor=HexColor('#CBD5E1'),
        spaceAfter=6, alignment=TA_CENTER),
    'cover_meta': S('cover_meta',
        fontName='Helvetica', fontSize=10, textColor=HexColor('#94A3B8'),
        alignment=TA_CENTER),
    'section_label': S('section_label',
        fontName='Helvetica-Bold', fontSize=9, textColor=BRAND_ACCENT,
        spaceBefore=14, spaceAfter=2, letterSpacing=1.5),
    'h1': S('h1',
        fontName='Helvetica-Bold', fontSize=20, textColor=BRAND_DARK,
        spaceBefore=18, spaceAfter=8, leading=26),
    'h2': S('h2',
        fontName='Helvetica-Bold', fontSize=14, textColor=BRAND_DARK,
        spaceBefore=14, spaceAfter=5, leading=18,
        borderPad=(0,0,4,0)),
    'h3': S('h3',
        fontName='Helvetica-Bold', fontSize=11, textColor=BRAND_ACCENT,
        spaceBefore=10, spaceAfter=3, leading=15),
    'h4': S('h4',
        fontName='Helvetica-Bold', fontSize=10, textColor=BRAND_GREY,
        spaceBefore=8, spaceAfter=2),
    'body': S('body',
        fontName='Helvetica', fontSize=9.5, textColor=BRAND_DARK,
        spaceAfter=5, leading=15, alignment=TA_LEFT),
    'body_justify': S('body_justify',
        fontName='Helvetica', fontSize=9.5, textColor=BRAND_DARK,
        spaceAfter=5, leading=15, alignment=TA_JUSTIFY),
    'bullet': S('bullet',
        fontName='Helvetica', fontSize=9.5, textColor=BRAND_DARK,
        leftIndent=14, spaceAfter=3, leading=14,
        bulletIndent=4),
    'code': S('code',
        fontName='Courier', fontSize=8, textColor=HexColor('#1E293B'),
        backColor=BRAND_LGREY, leftIndent=10, rightIndent=10,
        spaceBefore=4, spaceAfter=4, leading=12,
        borderPad=6, borderColor=HexColor('#CBD5E1'),
        borderWidth=0.5, borderRadius=3),
    'score_big': S('score_big',
        fontName='Helvetica-Bold', fontSize=36, textColor=BRAND_ACCENT,
        alignment=TA_CENTER),
    'score_label': S('score_label',
        fontName='Helvetica', fontSize=10, textColor=BRAND_GREY,
        alignment=TA_CENTER),
    'caption': S('caption',
        fontName='Helvetica-Oblique', fontSize=8, textColor=BRAND_GREY,
        alignment=TA_CENTER, spaceAfter=8),
    'footer': S('footer',
        fontName='Helvetica', fontSize=7.5, textColor=BRAND_GREY,
        alignment=TA_CENTER),
    'tag_critical': S('tag_critical',
        fontName='Helvetica-Bold', fontSize=8, textColor=WHITE,
        backColor=BRAND_RED),
    'callout': S('callout',
        fontName='Helvetica', fontSize=9.5, textColor=BRAND_DARK,
        backColor=BRAND_LIGHT, leftIndent=12, rightIndent=12,
        spaceBefore=6, spaceAfter=6, leading=14,
        borderPad=8, borderColor=BRAND_ACCENT,
        borderWidth=1, borderRadius=4),
}

# ─── TABLE HELPERS ───────────────────────────────────────────────────────────

def header_row_style(col_count):
    return TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BRAND_DARK),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('FONTNAME',   (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE',   (0,0), (-1,-1), 8.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BRAND_LGREY]),
        ('GRID',       (0,0), (-1,-1), 0.4, HexColor('#CBD5E1')),
        ('VALIGN',     (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING',(0,0), (-1,-1), 6),
        ('RIGHTPADDING',(0,0),(-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING',(0,0),(-1,-1), 5),
        ('ROWHEIGHT',  (0,0), (-1,-1), 16),
    ])

def score_table_style():
    return TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BRAND_DARK),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('FONTNAME',   (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE',   (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BRAND_LGREY]),
        ('GRID',       (0,0), (-1,-1), 0.4, HexColor('#CBD5E1')),
        ('VALIGN',     (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING',(0,0), (-1,-1), 8),
        ('RIGHTPADDING',(0,0),(-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING',(0,0),(-1,-1), 6),
        ('FONTNAME',   (0,1), (0,-1), 'Helvetica-Bold'),
    ])

def status_color(val):
    v = str(val).lower()
    if any(x in v for x in ['✅', 'pass', 'good', '✓']): return BRAND_GREEN
    if any(x in v for x in ['❌', 'fail', 'missing', 'critical', '✗']): return BRAND_RED
    if any(x in v for x in ['⚠️', 'warn', 'medium', 'needs']): return BRAND_ORANGE
    return BRAND_DARK

def make_table(headers, rows, col_widths=None, body_align=TA_LEFT):
    avail = PAGE_W - 2 * MARGIN
    if col_widths is None:
        col_widths = [avail / len(headers)] * len(headers)

    hdr = [Paragraph(f'<b>{h}</b>', S('th', fontName='Helvetica-Bold',
           fontSize=8.5, textColor=WHITE)) for h in headers]
    data = [hdr]
    for row in rows:
        r = []
        for cell in row:
            c = str(cell)
            col = status_color(c)
            p = Paragraph(c, S('td', fontName='Helvetica', fontSize=8.5,
                              textColor=col, leading=12))
            r.append(p)
        data.append(r)

    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(header_row_style(len(headers)))
    return t

# ─── PAGE TEMPLATE ───────────────────────────────────────────────────────────

class PageTemplate:
    def __init__(self, doc):
        self.doc = doc
        self._total_pages = '?'

    def onPage(self, c: canvas.Canvas, doc):
        c.saveState()
        # Top accent bar
        c.setFillColor(BRAND_ACCENT)
        c.rect(0, PAGE_H - 6, PAGE_W, 6, fill=1, stroke=0)
        # Footer bar
        c.setFillColor(BRAND_LGREY)
        c.rect(0, 0, PAGE_W, 14 * mm, fill=1, stroke=0)
        # Footer text
        c.setFont('Helvetica', 7.5)
        c.setFillColor(BRAND_GREY)
        c.drawString(MARGIN, 8 * mm, 'HEXA AI Agency — Full SEO Audit Report 2026')
        c.drawRightString(PAGE_W - MARGIN, 8 * mm, f'Page {doc.page}')
        c.setFillColor(HexColor('#CBD5E1'))
        c.line(MARGIN, 14 * mm, PAGE_W - MARGIN, 14 * mm)
        c.restoreState()

    def onFirstPage(self, c: canvas.Canvas, doc):
        pass  # cover page handles its own bg

# ─── COVER PAGE ──────────────────────────────────────────────────────────────

def cover_page(c: canvas.Canvas, doc):
    c.saveState()
    # Full-bleed dark background
    c.setFillColor(BRAND_DARK)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    # Accent strip top
    c.setFillColor(BRAND_ACCENT)
    c.rect(0, PAGE_H - 8, PAGE_W, 8, fill=1, stroke=0)
    # Accent block left
    c.setFillColor(HexColor('#1E293B'))
    c.rect(0, 0, 12, PAGE_H, fill=1, stroke=0)
    # Large score circle
    cx, cy, r = PAGE_W / 2, PAGE_H * 0.52, 52
    c.setFillColor(HexColor('#1E293B'))
    c.circle(cx, cy, r, fill=1, stroke=0)
    c.setFillColor(BRAND_ACCENT)
    c.setLineWidth(3)
    c.circle(cx, cy, r, fill=0, stroke=1)
    c.setFont('Helvetica-Bold', 36)
    c.setFillColor(WHITE)
    c.drawCentredString(cx, cy + 8, '51')
    c.setFont('Helvetica', 10)
    c.setFillColor(HexColor('#94A3B8'))
    c.drawCentredString(cx, cy - 14, '/ 100  SEO HEALTH SCORE')
    # Header text
    c.setFont('Helvetica-Bold', 9)
    c.setFillColor(BRAND_ACCENT)
    c.drawCentredString(PAGE_W / 2, PAGE_H * 0.87, 'FULL SEO AUDIT REPORT')
    c.setFont('Helvetica-Bold', 26)
    c.setFillColor(WHITE)
    c.drawCentredString(PAGE_W / 2, PAGE_H * 0.80, 'hexaaiagency.com')
    c.setFont('Helvetica', 12)
    c.setFillColor(HexColor('#CBD5E1'))
    c.drawCentredString(PAGE_W / 2, PAGE_H * 0.74, 'AI Automation Agency  ·  AI Automation Solutions')
    # Meta pills
    meta = [
        ('Audited', '2026-03-02'),
        ('Pages Crawled', '19'),
        ('Skills Run', '12 / 12'),
    ]
    pill_y = PAGE_H * 0.37
    total_w = sum(55 for _ in meta) + (len(meta) - 1) * 10
    start_x = (PAGE_W - total_w) / 2
    for label, val in meta:
        c.setFillColor(HexColor('#1E293B'))
        c.roundRect(start_x, pill_y, 55, 26, 4, fill=1, stroke=0)
        c.setFont('Helvetica', 7)
        c.setFillColor(BRAND_ACCENT)
        c.drawCentredString(start_x + 27, pill_y + 17, label.upper())
        c.setFont('Helvetica-Bold', 9)
        c.setFillColor(WHITE)
        c.drawCentredString(start_x + 27, pill_y + 6, val)
        start_x += 65
    # Bottom strip
    c.setFillColor(HexColor('#1E293B'))
    c.rect(0, 0, PAGE_W, 22 * mm, fill=1, stroke=0)
    c.setFont('Helvetica', 8)
    c.setFillColor(HexColor('#64748B'))
    c.drawCentredString(PAGE_W / 2, 14 * mm, 'Generated by Claude SEO v1.2.0  ·  All 12 sub-skills executed')
    c.drawCentredString(PAGE_W / 2, 9 * mm, 'hexaaiagency.com  ·  hello@hexaaiagency.com')
    c.restoreState()

# ─── SECTION DIVIDER ─────────────────────────────────────────────────────────

def section_divider(number, title, subtitle=''):
    elems = []
    elems.append(PageBreak())
    return elems

def section_header(number, title, subtitle=''):
    elems = []
    data = [[
        Paragraph(f'<font color="#6366F1"><b>{number}</b></font>', S('sn',
            fontName='Helvetica-Bold', fontSize=22, textColor=BRAND_ACCENT,
            alignment=TA_CENTER)),
        [
            Paragraph(title, styles['h1']),
            Paragraph(subtitle, S('st', fontName='Helvetica', fontSize=10,
                textColor=BRAND_GREY)) if subtitle else Spacer(1,1)
        ]
    ]]
    t = Table(data, colWidths=[22*mm, PAGE_W - 2*MARGIN - 22*mm])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,0), (-1,-1), BRAND_LIGHT),
        ('BOX', (0,0), (-1,-1), 1.5, BRAND_ACCENT),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('ROUNDEDCORNERS', [4,4,4,4]),
    ]))
    elems.append(t)
    elems.append(Spacer(1, 8))
    return elems

def score_badge(label, score, color=BRAND_ACCENT, note=''):
    data = [[
        Paragraph(f'<b>{score}</b>', S('sc', fontName='Helvetica-Bold',
            fontSize=28, textColor=color, alignment=TA_CENTER)),
        [
            Paragraph(f'<b>{label}</b>', S('sl', fontName='Helvetica-Bold',
                fontSize=10, textColor=BRAND_DARK)),
            Paragraph(note, S('sn', fontName='Helvetica', fontSize=8,
                textColor=BRAND_GREY)) if note else Spacer(1,1)
        ]
    ]]
    t = Table(data, colWidths=[28*mm, PAGE_W - 2*MARGIN - 28*mm])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('BOX', (0,0), (-1,-1), 1, color),
        ('BACKGROUND', (0,0), (0,-1), BRAND_LIGHT),
    ]))
    return t

def callout(text, icon='ℹ️', color=BRAND_ACCENT):
    data = [[
        Paragraph(icon, S('ci', fontName='Helvetica', fontSize=14,
            alignment=TA_CENTER)),
        Paragraph(text, S('cb', fontName='Helvetica', fontSize=9,
            textColor=BRAND_DARK, leading=14))
    ]]
    t = Table(data, colWidths=[14*mm, PAGE_W - 2*MARGIN - 14*mm])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,0), (-1,-1), BRAND_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, color),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    return t

def P(text, style='body'):
    return Paragraph(text, styles[style])

def H1(t): return Paragraph(t, styles['h1'])
def H2(t): return Paragraph(t, styles['h2'])
def H3(t): return Paragraph(t, styles['h3'])
def SP(n=6): return Spacer(1, n)
def HR(): return HRFlowable(width='100%', thickness=0.5,
                             color=HexColor('#E2E8F0'), spaceAfter=8)

def bullet_list(items):
    out = []
    for item in items:
        out.append(Paragraph(f'• {item}', styles['bullet']))
    return out

def code_block(text):
    lines = text.strip().split('\n')
    content = '<br/>'.join(l.replace(' ', '&nbsp;').replace('<', '&lt;') for l in lines)
    return Paragraph(content, styles['code'])

# ─── DOCUMENT BUILD ──────────────────────────────────────────────────────────

def build_pdf(output_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN + 10, bottomMargin=18*mm,
        title='HEXA AI Agency — Full SEO Audit Report 2026',
        author='Claude SEO v1.2.0',
        subject='Full SEO Audit — hexaaiagency.com',
    )

    pt = PageTemplate(doc)
    story = []

    # ── COVER ──────────────────────────────────────────────────────────────
    # Cover is drawn entirely by the onFirstPage canvas callback.
    # Just emit a PageBreak so story starts on page 2.
    story.append(PageBreak())

    # ── TABLE OF CONTENTS ──────────────────────────────────────────────────
    story.append(PageBreak())
    story.append(H1('Table of Contents'))
    story.append(HR())
    toc_items = [
        ('1', 'Executive Summary & SEO Health Score'),
        ('2', 'Technical SEO Audit'),
        ('3', 'Content Quality & E-E-A-T'),
        ('4', 'On-Page SEO'),
        ('5', 'Schema / Structured Data'),
        ('6', 'Performance & Core Web Vitals'),
        ('7', 'Image Optimization'),
        ('8', 'Sitemap Analysis'),
        ('9', 'GEO — AI Search Readiness'),
        ('10', 'Hreflang / International SEO'),
        ('11', 'Programmatic SEO Assessment'),
        ('12', 'Strategic SEO Plan & Roadmap'),
        ('13', 'Prioritized Action Plan'),
        ('14', 'Schema Code Library'),
    ]
    toc_data = [[f'{n}.', title, ''] for n, title in toc_items]
    t = Table(toc_data, colWidths=[12*mm, PAGE_W-2*MARGIN-28*mm, 16*mm])
    t.setStyle(TableStyle([
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTNAME', (1,0), (1,-1), 'Helvetica'),
        ('FONTSIZE', (0,0), (-1,-1), 10),
        ('TEXTCOLOR', (0,0), (0,-1), BRAND_ACCENT),
        ('TEXTCOLOR', (1,0), (1,-1), BRAND_DARK),
        ('TEXTCOLOR', (2,0), (2,-1), BRAND_GREY),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LINEBELOW', (0,0), (-1,-2), 0.3, HexColor('#E2E8F0')),
    ]))
    story.append(t)

    # ── SECTION 1: EXECUTIVE SUMMARY ──────────────────────────────────────
    story += section_divider('01', 'Executive Summary')
    story += section_header('01', 'Executive Summary', 'Overall SEO Health Score & Key Findings')

    story.append(SP(6))
    story.append(score_badge('SEO Health Score — hexaaiagency.com', '51 / 100',
        color=BRAND_ORANGE, note='Target: 78/100 within 90 days'))
    story.append(SP(10))

    # Health score breakdown table
    story.append(H2('Score Breakdown by Category'))
    score_rows = [
        ('Technical SEO', '25%', '46/100', '11.5'),
        ('Content Quality', '25%', '62/100', '15.5'),
        ('On-Page SEO', '20%', '55/100', '11.0'),
        ('Schema / Structured Data', '10%', '28/100', '2.8'),
        ('Performance (CWV)', '10%', '70/100', '7.0'),
        ('Images', '5%', '28/100', '1.4'),
        ('AI Search Readiness', '5%', '22/100', '1.1'),
        ('TOTAL', '100%', '—', '50.3 / 100'),
    ]
    t = make_table(['Category', 'Weight', 'Raw Score', 'Weighted'],
                   score_rows,
                   col_widths=[80*mm, 25*mm, 35*mm, 35*mm])
    story.append(t)
    story.append(SP(10))

    # Critical issues
    story.append(H2('🔴 Top 5 Critical Issues'))
    critical = [
        '<b>Homepage missing H1 tag</b> — Hero text is unstyled heading, not a semantic &lt;h1&gt;. Direct ranking signal gap.',
        '<b>Placeholder logo in ALL 14 blog post schemas</b> — <font color="#DC2626"><code>placeholder-logo.png</code></font> in every BlogPosting schema. Blocks Google rich result eligibility sitewide.',
        '<b>Zero author names or bios</b> — Every blog post attributed to "HEXA AI Agency" (Organization). No person-level E-E-A-T signals for an agency selling expertise.',
        '<b>No homepage schema</b> — Organization, WebSite, or Service schema completely absent from the most-visited page.',
        '<b>Copyright reads "© 2025"</b> — It is 2026. Outdated trust signal visible to users and quality raters.',
    ]
    for item in critical:
        story.append(Paragraph(f'• {item}', styles['bullet']))
    story.append(SP(8))

    # Quick wins
    story.append(H2('⚡ Top 5 Quick Wins (< 2 hours each)'))
    wins = [
        'Wrap the homepage hero headline in <b>&lt;h1&gt;</b> — 30-minute fix.',
        'Replace <b>placeholder-logo.png</b> with the real logo URL in schema config — 1 config change, affects all 14 posts.',
        'Add <b>Organization + WebSite schema</b> to homepage &lt;head&gt; — 1 hour.',
        'Create <b>/llms.txt</b> for AI crawler guidance — 30 minutes.',
        'Add <b>width + height + loading="lazy"</b> to all blog post images via next/image migration — 2 hours.',
    ]
    for item in wins:
        story.append(Paragraph(f'• {item}', styles['bullet']))
    story.append(SP(8))

    # Site overview
    story.append(H2('Site Overview'))
    overview_rows = [
        ('URL', 'https://www.hexaaiagency.com'),
        ('Business Type', 'B2B AI Automation Agency'),
        ('Framework', 'Next.js on Vercel (SSR/ISR)'),
        ('Total Pages (Sitemap)', '19'),
        ('Blog Posts', '14'),
        ('Case Studies', '2'),
        ('Pages with Schema', '14/19 (all broken — placeholder logo)'),
        ('HTTPS / HSTS', '✅ Enforced — max-age=63072000 (2 years)'),
        ('Missing Security Headers', '❌ CSP, X-Frame-Options, X-Content-Type-Options'),
        ('Sitemap', '✅ /sitemap.xml — 19 URLs'),
        ('robots.txt', '✅ Valid — allows all crawlers'),
        ('llms.txt', '❌ Missing'),
        ('H1 on Homepage', '❌ Missing'),
        ('Author Attribution', '❌ 0 of 14 blog posts'),
    ]
    t = make_table(['Property', 'Value'], overview_rows, col_widths=[65*mm, PAGE_W-2*MARGIN-65*mm])
    story.append(t)

    # ── SECTION 2: TECHNICAL SEO ───────────────────────────────────────────
    story += section_divider('02', 'Technical SEO')
    story += section_header('02', 'Technical SEO Audit',
        '8 categories: crawlability, indexability, security, URL structure, mobile, CWV, schema, JS rendering')

    story.append(score_badge('Technical SEO Score', '46 / 100', BRAND_ORANGE))
    story.append(SP(8))

    story.append(H2('Category Scores'))
    tech_rows = [
        ('Crawlability', '✅', '75/100'),
        ('Indexability', '⚠️', '55/100'),
        ('Security', '⚠️', '60/100'),
        ('URL Structure', '✅', '85/100'),
        ('Mobile Optimization', '✅', '80/100'),
        ('Core Web Vitals', '⚠️', '65/100'),
        ('JavaScript Rendering', '✅', '90/100'),
        ('IndexNow Protocol', '❌', '0/100'),
    ]
    t = make_table(['Category', 'Status', 'Score'], tech_rows,
                   col_widths=[90*mm, 30*mm, 30*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('1. Crawlability — 75/100'))
    story.append(P('robots.txt is valid and allows all crawlers. Sitemap is correctly referenced. '
        'No critical noindex errors. Next.js SSR ensures content is visible to crawlers without JS execution. '
        'However, <b>no AI crawler rules</b> are defined (GPTBot, ClaudeBot, PerplexityBot are neither '
        'explicitly allowed nor blocked — defaults to allow).'))
    story.append(SP(4))
    story.append(code_block(
        'User-Agent: *\nAllow: /\n\nHost: https://www.hexaaiagency.com\nSitemap: https://www.hexaaiagency.com/sitemap.xml'
    ))
    story.append(P('Note: The <b>Host:</b> directive is Yandex-only and not standard. Not harmful, but unnecessary.'))
    story.append(SP(8))

    story.append(H2('2. Indexability — 55/100'))
    idx_rows = [
        ('Canonical tags', '✅', 'All pages have self-referencing canonicals'),
        ('www enforcement', '✅', 'Canonical forces www version'),
        ('HTTPS enforcement', '✅', 'HTTP/2, Vercel redirects'),
        ('/services page', '❌', 'Returns 404 — only anchor link on homepage'),
        ('/industries page', '❌', 'Returns 404 — only anchor link on homepage'),
        ('/faq page', '❌', 'Returns 404 — only anchor link on homepage'),
        ('Index bloat', '✅', 'Only 19 URLs — no bloat'),
    ]
    t = make_table(['Check', 'Status', 'Notes'], idx_rows,
                   col_widths=[60*mm, 20*mm, PAGE_W-2*MARGIN-80*mm])
    story.append(t)
    story.append(SP(6))
    story.append(callout(
        'Services, Industries, and FAQ are anchor links on the homepage (#services, #industries, #faq). '
        'These sections are not indexable as standalone pages and cannot rank for service-specific queries. '
        'This is the single most important structural gap on the site.',
        '⚠️', BRAND_ORANGE
    ))
    story.append(SP(8))

    story.append(H2('3. Security — 60/100'))
    sec_rows = [
        ('HTTPS', '✅', 'Enforced — HTTP/2'),
        ('HSTS', '✅', 'max-age=63072000 (2 years) — but missing preload & includeSubDomains'),
        ('Content-Security-Policy', '❌', 'Not set'),
        ('X-Frame-Options', '❌', 'Not set'),
        ('X-Content-Type-Options', '❌', 'Not set'),
        ('Referrer-Policy', '❌', 'Not set'),
        ('Access-Control-Allow-Origin', '⚠️', 'Set to * (wildcard) — overly permissive for a marketing site'),
    ]
    t = make_table(['Header', 'Status', 'Notes'], sec_rows,
                   col_widths=[65*mm, 20*mm, PAGE_W-2*MARGIN-85*mm])
    story.append(t)
    story.append(SP(6))
    story.append(P('Add security headers via <code>vercel.json</code>:'))
    story.append(code_block(
        '{\n'
        '  "headers": [{\n'
        '    "source": "/(.*)",\n'
        '    "headers": [\n'
        '      {"key": "X-Content-Type-Options", "value": "nosniff"},\n'
        '      {"key": "X-Frame-Options", "value": "SAMEORIGIN"},\n'
        '      {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}\n'
        '    ]\n'
        '  }]\n'
        '}'
    ))
    story.append(SP(8))

    story.append(H2('4. URL Structure — 85/100'))
    story.append(P('URLs are clean, descriptive, and hyphenated. '
        'Logical hierarchy (<code>/blog/</code>, <code>/case-studies/</code>). '
        'No query parameters in content URLs. Trailing slashes consistent via Vercel normalization.'))
    story.append(P('<b>Minor issue:</b> Some blog URL slugs exceed 80 characters. Example:'))
    story.append(code_block('/blog/why-ai-is-bad-for-business-ethics-the-complete-2026-guide-to-avoiding-costly-disasters'))
    story.append(P('This 91-character URL is within acceptable range but could be trimmed for readability.'))
    story.append(SP(8))

    story.append(H2('5. Mobile Optimization — 80/100'))
    story.append(P('Viewport meta tag is present. Next.js with Vercel delivers mobile-first content. '
        'Google\'s mobile-first indexing is 100% complete as of July 2024 — '
        'the site\'s SSR approach ensures the mobile Googlebot sees full content.'))
    story.append(SP(8))

    story.append(H2('6. Core Web Vitals — 65/100 (estimated)'))
    story.append(callout(
        'Actual CWV data requires PageSpeed Insights. Run: pagespeed.web.dev for real numbers. '
        'Scores below are inferred from technical signals.',
        'ℹ️', BRAND_ACCENT
    ))
    story.append(SP(4))
    cwv_rows = [
        ('LCP (Largest Contentful Paint)', '⚠️ At risk',
         'Cover images from external Supabase CDN. No fetchpriority="high". No explicit dimensions.'),
        ('INP (Interaction to Next Paint)', '✅ Likely good',
         'SSR + minimal client-side interaction for reading content.'),
        ('CLS (Cumulative Layout Shift)', '⚠️ At risk',
         'ALL images missing width/height attributes. Layout shift guaranteed when images load.'),
    ]
    t = make_table(['Metric', 'Status', 'Notes'], cwv_rows,
                   col_widths=[55*mm, 35*mm, PAGE_W-2*MARGIN-90*mm])
    story.append(t)
    story.append(SP(4))
    story.append(P('<b>Positive signals:</b> Vercel edge CDN (x-vercel-cache: HIT), HTTP/2, ISR caching.'))
    story.append(SP(8))

    story.append(H2('7. JavaScript Rendering — 90/100'))
    story.append(P('Next.js with SSR confirmed via <code>x-nextjs-prerender: 1</code> response header. '
        'All JSON-LD structured data and body content is in the initial HTML response. '
        'AI crawlers (which do not execute JavaScript) can see full content. '
        'This is a significant technical advantage.'))
    story.append(SP(8))

    story.append(H2('8. IndexNow Protocol — 0/100'))
    story.append(P('No IndexNow key detected. IndexNow enables instant URL submission to Bing, Yandex, and Naver. '
        'Vercel has a native IndexNow integration. Implementation takes under 1 hour.'))

    # ── SECTION 3: CONTENT QUALITY ────────────────────────────────────────
    story += section_divider('03', 'Content Quality')
    story += section_header('03', 'Content Quality & E-E-A-T',
        'Experience, Expertise, Authoritativeness, Trustworthiness (Sept 2025 QRG)')

    story.append(score_badge('Content Quality Score', '62 / 100', BRAND_YELLOW,
        'Strong depth, critical E-E-A-T gaps'))
    story.append(SP(8))

    story.append(H2('E-E-A-T Breakdown'))
    eeat_rows = [
        ('Experience', '8/25',
         'Case studies with specific ROI. No first-hand author attribution. No original research.'),
        ('Expertise', '18/25',
         'Content is technically accurate and deep. 50+ implementation claims. Strong domain knowledge.'),
        ('Authoritativeness', '12/25',
         'LinkedIn, Instagram, X, Facebook present. No Wikipedia, no Wikidata, no press mentions.'),
        ('Trustworthiness', '16/25',
         'HTTPS ✅, contact email ✅, copyright "© 2025" ❌, placeholder-logo.png in schema ❌.'),
        ('TOTAL', '54/100', ''),
    ]
    t = make_table(['Factor', 'Score', 'Key Signals'], eeat_rows,
                   col_widths=[50*mm, 25*mm, PAGE_W-2*MARGIN-75*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('Content Depth Analysis'))
    content_rows = [
        ('Homepage', '~600 words', '⚠️', 'Service descriptions brief, lacks differentiators'),
        ('Case Studies (index)', '~120 words', '❌', 'Extremely thin — just 2 summaries'),
        ('AI Call Report case study', '~500 words', '⚠️', 'No date, no author, no client name'),
        ('Proposal Automation case study', '~400 words', '⚠️', 'Has metrics but no date/author'),
        ('"How to Implement AI" blog', '~6,800 words', '✅', 'Excellent depth, real case studies with $ figures'),
        ('"AI Invoice Processing" blog', '~4,000 words', '✅', 'Strong depth, balanced recommendations'),
        ('"AI Customer Service Fails"', '~3,000 words', '✅', 'Good analysis'),
        ('"B2B Lead Gen Chatbots"', '~3,700 words', '✅', 'Comprehensive guide'),
        ('"Why AI is bad for ethics"', '~4,200 words', '⚠️', 'Good content but brand-misaligned for an AI agency'),
        ('Property management articles (5)', '~1,800 avg', '⚠️', 'Different vertical — possible niche pivot'),
    ]
    t = make_table(['Page', 'Word Count', 'Quality', 'Notes'], content_rows,
                   col_widths=[60*mm, 28*mm, 22*mm, PAGE_W-2*MARGIN-110*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('Critical Gap: Author Attribution'))
    story.append(callout(
        'Every single blog post is attributed to "HEXA AI Agency" (Organization) with zero individual '
        'author names, photos, bios, or credentials. For an agency selling AI implementation expertise, '
        'the question "Who are the humans behind HEXA?" has no answer visible on the site. '
        'This is the #1 E-E-A-T weakness and the single most impactful fix available.',
        '❌', BRAND_RED
    ))
    story.append(SP(8))

    story.append(H2('Content Strategy Concerns'))
    story.append(P('<b>Brand Alignment Issue:</b> Two articles explicitly frame AI negatively:'))
    story += bullet_list([
        '"Why AI is Bad for Business Ethics: The Complete 2026 Guide to Avoiding Costly Disasters"',
        '"Why AI is Bad for Business Competition: The 2026 Truth About Market Monopolies"',
    ])
    story.append(P('While the content pivots to responsible AI, headlines reading "AI is bad" on an AI agency website '
        'create brand confusion and attract the wrong audience (AI skeptics, not AI buyers). '
        'Consider reframing: "How to Implement AI Ethically" or "Avoiding AI Ethics Pitfalls."'))
    story.append(SP(4))
    story.append(P('<b>Vertical Consistency Issue:</b> The 5 most recent posts (Feb 2026) all cover property management automation. '
        'Older posts cover general AI topics. This signals either a niche pivot or unfocused content strategy. '
        'Google rewards topical authority — commit to one direction.'))
    story.append(SP(8))

    story.append(H2('Missing Content'))
    missing = [
        'No dedicated Services page (only homepage anchors)',
        'No About/Team page — zero human identity visible',
        'No Testimonials or Reviews page',
        'Only 2 case studies (weak social proof for a services agency)',
        'No pricing information or engagement model explanation',
        'No /contact page (only a Calendly link)',
        'Footer copyright says "© 2025 Hexa Agency" (outdated year + inconsistent name)',
    ]
    for item in missing:
        story.append(Paragraph(f'• {item}', styles['bullet']))

    # ── SECTION 4: ON-PAGE SEO ────────────────────────────────────────────
    story += section_divider('04', 'On-Page SEO')
    story += section_header('04', 'On-Page SEO',
        'Title tags, meta descriptions, headings, canonicals, Open Graph')

    story.append(score_badge('On-Page SEO Score', '55 / 100', BRAND_YELLOW))
    story.append(SP(8))

    story.append(H2('Homepage On-Page Audit'))
    homepage_rows = [
        ('Title tag', '⚠️', '"HEXA AI Agency - AI Automation Solutions" — 43 chars (expand to 55–60)'),
        ('Meta description', '⚠️', '115 chars — expand to 150–160 chars'),
        ('H1', '❌', 'MISSING — most critical on-page issue'),
        ('H2', '✅', 'Multiple H2s present'),
        ('Canonical', '✅', 'https://www.hexaaiagency.com — correct'),
        ('Open Graph', '✅', 'og:title, og:description, og:image, og:url, og:type — complete'),
        ('Twitter Card', '✅', 'summary_large_image — complete'),
        ('OG Image', '⚠️', '/proposal-flow.jpg — replace with dedicated brand social image'),
        ('Robots meta', '✅', 'index, follow'),
        ('Viewport', '✅', 'width=device-width, initial-scale=1'),
    ]
    t = make_table(['Element', 'Status', 'Notes'], homepage_rows,
                   col_widths=[50*mm, 20*mm, PAGE_W-2*MARGIN-70*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('Blog Posts On-Page (Sampled)'))
    blog_rows = [
        ('H1 present', '✅', 'All sampled posts have H1'),
        ('H1 matches search intent', '✅', 'Keyword-rich, matches title tag'),
        ('H2–H6 hierarchy', '✅', 'Logical, no skipped levels'),
        ('Meta descriptions', '✅', '130–165 chars, includes primary keywords'),
        ('Keyword in first 100 words', '✅', 'All sampled posts'),
        ('Internal links', '⚠️', 'Cross-links to related articles. Missing links FROM blog TO case studies'),
        ('External citations', '⚠️', 'Statistics cited without source URLs (claims but not linked to research)'),
        ('Author byline', '❌', 'Zero posts have individual author attribution'),
        ('Publication date visible', '✅', 'Dates shown on all posts'),
    ]
    t = make_table(['Element', 'Status', 'Notes'], blog_rows,
                   col_widths=[60*mm, 20*mm, PAGE_W-2*MARGIN-80*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('Case Studies On-Page'))
    cs_rows = [
        ('H1', '✅', 'Present on both case studies'),
        ('Meta description', '⚠️', 'Short but functional'),
        ('Author', '❌', 'No author attribution'),
        ('Date', '❌', 'No publication date on either case study'),
        ('Schema', '❌', 'No structured data of any kind'),
        ('Results/metrics', '⚠️', 'Proposal Automation has metrics. AI Call Report lacks specific numbers.'),
        ('CTA', '⚠️', 'No clear call-to-action to book a consultation'),
        ('Client testimonial', '❌', 'No client quotes on either case study'),
    ]
    t = make_table(['Element', 'Status', 'Notes'], cs_rows,
                   col_widths=[50*mm, 20*mm, PAGE_W-2*MARGIN-70*mm])
    story.append(t)

    # ── SECTION 5: SCHEMA ─────────────────────────────────────────────────
    story += section_divider('05', 'Schema')
    story += section_header('05', 'Schema / Structured Data',
        'Detection, validation, and generation recommendations')

    story.append(score_badge('Schema Score', '28 / 100', BRAND_RED,
        'Critical: placeholder logo blocks all rich results'))
    story.append(SP(8))

    story.append(H2('Schema Coverage'))
    schema_rows = [
        ('Homepage /', 'None', '❌', 'No Organization, WebSite, or Service schema'),
        ('/blog', 'None', '❌', 'Blog index has no schema'),
        ('/case-studies', 'None', '❌', 'Case studies index has no schema'),
        ('/case-studies/ai-call-report', 'None', '❌', 'Should have Article schema'),
        ('/case-studies/proposal-automation', 'None', '❌', 'Should have Article schema'),
        ('All 14 blog posts', 'BlogPosting', '⚠️', 'Present but ALL have critical errors'),
    ]
    t = make_table(['Page', 'Schema Type', 'Status', 'Issues'], schema_rows,
                   col_widths=[55*mm, 32*mm, 18*mm, PAGE_W-2*MARGIN-105*mm])
    story.append(t)
    story.append(SP(8))

    story.append(H2('BlogPosting Validation Issues'))
    issues_rows = [
        ('publisher.logo.url = placeholder-logo.png', '❌ Critical', 'All 14 posts', 'Replace with real logo URL'),
        ('Author @type is Organization, not Person', '⚠️ High', 'All 14 posts', 'Add individual authors'),
        ('No author.sameAs or author.url', '⚠️ Medium', 'All 14 posts', 'Link to team page + LinkedIn'),
        ('No publisher.sameAs links', '⚠️ Medium', 'All 14 posts', 'Add social profile URLs'),
        ('Image is PNG (WebP preferred)', '🟢 Low', 'All 14 posts', 'Use WebP format for schema image'),
    ]
    t = make_table(['Issue', 'Severity', 'Scope', 'Fix'], issues_rows,
                   col_widths=[80*mm, 28*mm, 25*mm, PAGE_W-2*MARGIN-133*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('Missing Schema Opportunities'))
    missing_schema = [
        ('Homepage', 'Organization + WebSite', '❌ Critical'),
        ('Homepage', 'ProfessionalService', '🟠 High'),
        ('Blog posts (all)', 'Fix publisher logo + add Person author', '❌ Critical'),
        ('Case studies', 'Article with datePublished + author', '🟠 High'),
        ('All inner pages', 'BreadcrumbList', '🟡 Medium'),
        ('/faq (to be created)', 'FAQPage', '🟡 Medium'),
        ('Service pages (to be created)', 'Service', '🟠 High'),
        ('Team pages (to be created)', 'Person + ProfilePage', '🟠 High'),
    ]
    t = make_table(['Page', 'Schema Type', 'Priority'], missing_schema,
                   col_widths=[60*mm, 80*mm, 30*mm])
    story.append(t)
    story.append(SP(8))

    story.append(H2('Deprecated Schema Check'))
    story.append(callout(
        '✅ No deprecated schema in use. No HowTo (deprecated Sept 2023), no FAQ on commercial pages '
        '(restricted Aug 2023), no SpecialAnnouncement (deprecated July 2025). Clean.',
        '✅', BRAND_GREEN
    ))

    # ── SECTION 6: PERFORMANCE ───────────────────────────────────────────
    story += section_divider('06', 'Performance')
    story += section_header('06', 'Performance & Core Web Vitals',
        'LCP, INP, CLS — estimated from technical signals (no live CrUX data)')

    story.append(score_badge('Performance Score', '70 / 100', BRAND_YELLOW,
        'Vercel CDN is fast — image attributes are the risk'))
    story.append(SP(8))

    cwv_detail = [
        ('LCP — Largest Contentful Paint', '⚠️ At Risk', '<2.5s (Good)\n2.5–4s (Needs work)\n>4s (Poor)',
         'Blog cover images loaded from external Supabase CDN without preconnect hints. '
         'No fetchpriority="high" on hero/LCP images. No explicit dimensions — browser can\'t reserve space.'),
        ('INP — Interaction to Next Paint', '✅ Likely Good', '<200ms (Good)\n200–500ms (Needs work)\n>500ms (Poor)',
         'SSR + minimal client-side JS interaction for content pages. '
         'Note: INP replaced FID in March 2024 — FID removed from all tools Sept 2024.'),
        ('CLS — Cumulative Layout Shift', '⚠️ At Risk', '<0.1 (Good)\n0.1–0.25 (Needs work)\n>0.25 (Poor)',
         'ALL images missing width/height attributes. Browser cannot reserve layout space, '
         'causing content to shift when images load.'),
    ]
    for metric, status, thresholds, notes in cwv_detail:
        story.append(H3(metric))
        data = [[
            Paragraph(f'<b>Status:</b> {status}', styles['body']),
            Paragraph(f'<b>Thresholds:</b>\n{thresholds}', styles['body']),
        ]]
        t = Table([[Paragraph(notes, styles['body'])]], colWidths=[PAGE_W-2*MARGIN])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), BRAND_LGREY),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ]))
        story.append(t)
        story.append(SP(6))

    story.append(H2('Positive Performance Signals'))
    pos = [
        'Vercel edge CDN — <code>x-vercel-cache: HIT</code> confirms global edge caching',
        'HTTP/2 — multiplexed connections, header compression',
        'Next.js ISR — <code>x-nextjs-stale-time: 300</code> — fast page delivery',
        'SSR — no client-side rendering delay for initial page load',
        '<code>cache-control: public, max-age=0, must-revalidate</code> — CDN cached',
    ]
    story += bullet_list(pos)
    story.append(SP(8))

    story.append(H2('Recommended Action'))
    story.append(P('Use <code>next/image</code> (Next.js Image component) for ALL images. '
        'It automatically handles: WebP conversion, responsive srcset, lazy loading, '
        'explicit dimensions (prevents CLS), and <code>fetchpriority="high"</code> for priority images.'))
    story.append(code_block(
        "import Image from 'next/image'\n\n"
        "// Hero/LCP image (above fold)\n"
        "<Image src={coverUrl} alt='Descriptive alt' width={1200} height={630} priority />\n\n"
        "// Below-fold images\n"
        "<Image src={imageUrl} alt='Descriptive alt' width={800} height={400} loading='lazy' />"
    ))

    # ── SECTION 7: IMAGES ─────────────────────────────────────────────────
    story += section_divider('07', 'Images')
    story += section_header('07', 'Image Optimization',
        'Alt text, file sizes, formats, responsive images, lazy loading, CLS prevention')

    story.append(score_badge('Image Optimization Score', '28 / 100', BRAND_RED,
        'No dimensions, no lazy loading, external CDN, generic alt text'))
    story.append(SP(8))

    story.append(H2('Image Audit Summary'))
    img_rows = [
        ('Images with width/height attributes', '❌', '0 / all images', 'CLS risk on all pages'),
        ('loading="lazy" on below-fold images', '❌', '0 / all images', 'Browser loads all images eagerly'),
        ('fetchpriority="high" on LCP image', '❌', '0 / all pages', 'LCP loading not prioritized'),
        ('Alt text present', '⚠️', 'All present but generic', 'Alt = article title, not image description'),
        ('Image format', '⚠️', 'PNG/JPG', 'No WebP/AVIF — missing 25–35% compression savings'),
        ('Responsive srcset', '❌', '0 / all images', 'Single resolution served to all devices'),
        ('Dimensions (content images)', '❌', '0 found', 'No width/height on any img tag'),
        ('Blog images hosted at', '⚠️', 'External Supabase CDN', 'Loss of brand control, potential breakage'),
    ]
    t = make_table(['Metric', 'Status', 'Count', 'Notes'], img_rows,
                   col_widths=[70*mm, 18*mm, 38*mm, PAGE_W-2*MARGIN-126*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('Alt Text Quality Issue'))
    story.append(P('<b>Current pattern (all blog posts):</b>'))
    story.append(code_block('alt="How to Implement AI for Business: The Complete 2026 Guide"'))
    story.append(P('<b>Problem:</b> Alt text should describe the <i>image content</i>, not repeat the article title. '
        'This provides no value for screen readers or image search indexing.'))
    story.append(P('<b>Improved pattern:</b>'))
    story.append(code_block('alt="Seven-phase AI implementation pyramid showing Data Foundation, Architecture, and User Adoption layers"'))
    story.append(SP(8))

    story.append(H2('External Supabase CDN Risk'))
    story.append(P('Blog cover images are stored at <code>jrtvrkoeavcgjkpzdygp.supabase.co</code>. '
        'This means: images are not under your domain (less brand control), '
        'no automated WebP conversion, and if Supabase storage changes, all blog images break. '
        'Move to Vercel Blob or configure <code>next/image</code> with Supabase as a remote pattern.'))
    story.append(SP(8))

    story.append(H2('Fix: next/image Migration'))
    story.append(code_block(
        '// next.config.js\nmodule.exports = {\n'
        '  images: {\n'
        '    remotePatterns: [{\n'
        '      protocol: "https",\n'
        '      hostname: "jrtvrkoeavcgjkpzdygp.supabase.co",\n'
        '    }],\n'
        '    formats: ["image/avif", "image/webp"],\n'
        '  }\n'
        '}'
    ))

    # ── SECTION 8: SITEMAP ────────────────────────────────────────────────
    story += section_divider('08', 'Sitemap')
    story += section_header('08', 'Sitemap Analysis',
        'Validation, coverage, and quality assessment')

    story.append(score_badge('Sitemap Score', '70 / 100', BRAND_YELLOW))
    story.append(SP(8))

    story.append(H2('Validation Results'))
    sitemap_rows = [
        ('Sitemap exists', '✅', '/sitemap.xml returns 200'),
        ('Referenced in robots.txt', '✅', 'Sitemap: directive present'),
        ('URL count', '✅', '19 URLs (well under 50k limit)'),
        ('Valid XML format', '✅', 'Correctly formed urlset'),
        ('HTTPS URLs only', '✅', 'All www.hexaaiagency.com'),
        ('No noindexed URLs', '✅', 'All pages return 200 and are indexable'),
        ('Lastmod accuracy', '⚠️', '3 pages (/, /blog, /case-studies) have identical timestamps — likely auto-generated'),
        ('Priority/changefreq tags', '✅', 'Not used — correct (ignored by Google)'),
        ('5 recent blog posts missing', '❌', 'Feb 18–27 posts not in sitemap — static sitemap not updated'),
    ]
    t = make_table(['Check', 'Status', 'Notes'], sitemap_rows,
                   col_widths=[70*mm, 20*mm, PAGE_W-2*MARGIN-90*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('All 19 Sitemap URLs'))
    sitemap_urls = [
        ('/', '2026-02-17T10:15:25Z', 'Homepage'),
        ('/blog', '2026-02-17T10:15:25Z', 'Blog index'),
        ('/case-studies', '2026-02-17T10:15:25Z', 'Case studies index'),
        ('/case-studies/ai-call-report', '2026-02-17T10:15:25Z', 'Case study'),
        ('/case-studies/proposal-automation', '2026-02-17T10:15:25Z', 'Case study'),
        ('/blog/ai-invoice-processing-...', '2026-02-16T11:36Z', 'Blog post'),
        ('/blog/best-ai-project-management-tools-...', '2026-01-14T20:20Z', 'Blog post'),
        ('/blog/the-ultimate-guide-to-ai-customer-service-...', '2026-01-08T14:52Z', 'Blog post'),
        ('/blog/best-ai-email-marketing-tools-...', '2026-02-16T11:29Z', 'Blog post'),
        ('/blog/why-most-ai-customer-service-implementations-fail-...', '2026-02-16T11:20Z', 'Blog post'),
        ('/blog/ai-inventory-management-for-retail-...', '2026-02-16T11:27Z', 'Blog post'),
        ('/blog/best-ai-powered-crm-software-...', '2026-02-16T11:28Z', 'Blog post'),
        ('/blog/ai-chatbots-for-b2b-lead-generation-...', '2026-02-16T11:32Z', 'Blog post'),
        ('/blog/why-ai-is-bad-for-business-ethics-...', '2026-02-16T11:21Z', 'Blog post'),
        ('/blog/ai-marketing-analytics-tools-...', '2026-02-16T11:24Z', 'Blog post'),
        ('/blog/why-ai-is-bad-for-business-competition-...', '2026-02-16T11:21Z', 'Blog post'),
        ('/blog/how-to-implement-ai-for-business-...', '2026-02-16T11:19Z', 'Blog post'),
        ('/blog/how-to-automate-tenant-maintenance-requests-...', '2026-02-16T11:17Z', 'Blog post'),
        ('/blog/why-property-managers-spend-40-...', '2026-02-16T11:18Z', 'Blog post'),
    ]
    t = make_table(['URL (truncated)', 'Last Modified', 'Type'], sitemap_urls,
                   col_widths=[110*mm, 42*mm, 30*mm])
    story.append(t)
    story.append(SP(8))

    story.append(H2('Fix: Dynamic Next.js Sitemap'))
    story.append(code_block(
        '// app/sitemap.ts\nimport { MetadataRoute } from "next"\n\n'
        'export default async function sitemap(): Promise<MetadataRoute.Sitemap> {\n'
        '  const posts = await getBlogPosts() // your data source\n'
        '  return [\n'
        '    { url: "https://www.hexaaiagency.com", lastModified: new Date() },\n'
        '    { url: "https://www.hexaaiagency.com/blog", lastModified: new Date() },\n'
        '    ...posts.map(post => ({\n'
        '      url: `https://www.hexaaiagency.com/blog/${post.slug}`,\n'
        '      lastModified: new Date(post.updatedAt),\n'
        '    }))\n'
        '  ]\n'
        '}'
    ))

    # ── SECTION 9: GEO ───────────────────────────────────────────────────
    story += section_divider('09', 'GEO')
    story += section_header('09', 'GEO — AI Search Readiness',
        'Google AI Overviews, ChatGPT, Perplexity, Bing Copilot optimization')

    story.append(score_badge('GEO Readiness Score', '22 / 100', BRAND_RED,
        'No llms.txt, no Wikipedia/Reddit presence, anonymous authorship'))
    story.append(SP(8))

    story.append(H2('Platform Breakdown'))
    geo_rows = [
        ('Google AI Overviews', '35/100', 'No top-10 rankings confirmed, no E-E-A-T Person signals'),
        ('ChatGPT Web Search', '15/100', 'No Wikipedia (47.9% of ChatGPT citations), no Reddit'),
        ('Perplexity', '18/100', 'No Reddit (46.7% of Perplexity citations), no Wikipedia'),
        ('Bing Copilot', '30/100', 'SSR-indexable, no IndexNow, no author entity'),
    ]
    t = make_table(['Platform', 'Score', 'Key Gaps'], geo_rows,
                   col_widths=[55*mm, 25*mm, PAGE_W-2*MARGIN-80*mm])
    story.append(t)
    story.append(SP(8))

    story.append(callout(
        'Key Insight: Brand mentions correlate 3× more strongly with AI visibility than backlinks '
        '(Ahrefs Dec 2025 study of 75,000 brands). YouTube mentions have the strongest correlation (~0.737). '
        'Only 11% of domains are cited by both ChatGPT AND Google for the same query — '
        'platform-specific optimization is essential.',
        'ℹ️', BRAND_ACCENT
    ))
    story.append(SP(8))

    story.append(H2('AI Crawler Access Status'))
    crawler_rows = [
        ('GPTBot', 'OpenAI training', '⚠️ Not specified', 'Defaults to Allow — add explicit rule'),
        ('OAI-SearchBot', 'OpenAI search', '⚠️ Not specified', 'Defaults to Allow'),
        ('ChatGPT-User', 'OpenAI browsing', '⚠️ Not specified', 'Defaults to Allow'),
        ('ClaudeBot', 'Anthropic', '⚠️ Not specified', 'Defaults to Allow'),
        ('PerplexityBot', 'Perplexity AI', '⚠️ Not specified', 'Defaults to Allow'),
        ('CCBot', 'Common Crawl', '⚠️ Not specified', 'Consider blocking (training data)'),
        ('Google-Extended', 'Gemini training', '⚠️ Not specified', 'Consider blocking (does not affect Google Search)'),
    ]
    t = make_table(['Crawler', 'Owner', 'Status', 'Recommendation'], crawler_rows,
                   col_widths=[35*mm, 35*mm, 35*mm, PAGE_W-2*MARGIN-105*mm])
    story.append(t)
    story.append(SP(8))

    story.append(H2('llms.txt — MISSING'))
    story.append(P('No <code>/llms.txt</code> file found (404). This emerging standard (backed by Cloudflare, '
        'Akamai, Reddit, Yahoo, Medium, Dec 2025) provides structured content guidance to AI crawlers. '
        'Implementation takes 30 minutes.'))
    story.append(P('<b>Create <code>public/llms.txt</code>:</b>'))
    story.append(code_block(
        '# HEXA AI Agency\n\n'
        '> AI automation agency specializing in production-grade workflow automation,\n'
        '> AI agents, and CRM integrations for modern businesses.\n\n'
        '## Core Services\n'
        '- [AI Workflow Automation](/services/ai-workflow-automation): End-to-end workflow automation\n'
        '- [AI Agent Development](/services/ai-agent-development): Custom AI agents for sales and ops\n'
        '- [Case Studies](/case-studies): Real implementations with documented ROI\n\n'
        '## Key Resources\n'
        '- [AI Implementation Guide](/blog/how-to-implement-ai-for-business-the-complete-2026-guide)\n\n'
        '## Contact\n'
        '- Email: hello@hexaaiagency.com'
    ))
    story.append(SP(8))

    story.append(H2('Brand Mention Analysis'))
    brand_rows = [
        ('YouTube mentions', '~0.737', '❌ No channel found', 'Highest correlation signal — create YouTube content'),
        ('Reddit mentions', 'High', '❌ No confirmed presence', 'Post in r/automation, r/entrepreneur'),
        ('Wikipedia', 'High', '❌ No entity', 'Create Wikidata entry minimum'),
        ('Wikidata', 'High', '❌ No entity', 'Add entity with sameAs links'),
        ('LinkedIn', 'Moderate', '✅ Present', 'linkedin.com/company/hexa-ai-agency/'),
        ('Instagram', 'Low-mod', '✅ Present', 'instagram.com/hexa_aiagency'),
        ('X / Twitter', 'Low-mod', '✅ Present', 'x.com/hexa_aiagency'),
        ('Facebook', 'Low', '✅ Present', 'facebook.com/share/...'),
    ]
    t = make_table(['Signal', 'AI Citation Correlation', 'HEXA Status', 'Action'],
                   brand_rows,
                   col_widths=[35*mm, 35*mm, 40*mm, PAGE_W-2*MARGIN-110*mm])
    story.append(t)

    # ── SECTION 10: HREFLANG ─────────────────────────────────────────────
    story += section_divider('10', 'Hreflang')
    story += section_header('10', 'Hreflang / International SEO',
        'Multi-language and multi-region targeting assessment')

    story.append(callout(
        '✅ N/A — Single language site. No hreflang implementation detected or required. '
        'hexaaiagency.com targets English-speaking audiences only with no multi-language content. '
        'No hreflang tags needed.',
        '✅', BRAND_GREEN
    ))
    story.append(SP(8))
    story.append(P('<b>If expanding internationally:</b> Use XML sitemap-based hreflang (recommended for Next.js). '
        'For multiple English-speaking markets, implement <code>en-US</code>, <code>en-GB</code>, '
        '<code>en-AU</code> regional targeting with separate pages or subfolders.'))

    # ── SECTION 11: PROGRAMMATIC SEO ─────────────────────────────────────
    story += section_divider('11', 'Programmatic SEO')
    story += section_header('11', 'Programmatic SEO Assessment',
        'Data-driven page generation, thin content risk, quality gates')

    story.append(callout(
        'Assessment: Not currently in use. 19 total URLs, all hand-crafted. '
        'No programmatic SEO risk at this scale.',
        'ℹ️', BRAND_ACCENT
    ))
    story.append(SP(8))

    story.append(H2('Opportunity: Property Management Vertical'))
    story.append(P('The 5 recent property management articles form a natural cluster. A programmatic approach could extend this into location-based pages:'))
    story.append(code_block(
        '/industries/property-management/[city]-ai-automation\n'
        '/industries/property-management/[state]-property-managers\n'
        '# Example: /industries/property-management/new-york-ai-automation'
    ))
    story.append(P('<b>Quality gates apply:</b>'))
    story += bullet_list([
        '⚠️ WARNING at 30+ location pages (enforce 60%+ unique content)',
        '🛑 HARD STOP at 50+ location pages (require justification)',
        'Each page must pass: "Would this page be worth publishing even if no other similar pages existed?"',
        'Minimum 40% unique content per page vs. all other pages in the set',
    ])
    story.append(SP(6))
    story.append(P('<b>Safe programmatic pages for this site:</b>'))
    story += bullet_list([
        'Integration pages (/integrations/[tool] — e.g., GoHighLevel, HubSpot, Fireflies)',
        'Automation templates (/templates/[automation-type])',
        'Glossary pages (/glossary/[ai-term] — 200+ word definitions)',
    ])

    # ── SECTION 12: SEO STRATEGY ─────────────────────────────────────────
    story += section_divider('12', 'Strategy')
    story += section_header('12', 'Strategic SEO Plan',
        '90-day roadmap — Agency template applied')

    story.append(H2('Recommended Site Architecture'))
    story.append(code_block(
        'https://www.hexaaiagency.com/\n'
        '│\n'
        '├── / (Homepage)\n'
        '│\n'
        '├── /services/                               🆕 NEW\n'
        '│   ├── /ai-workflow-automation\n'
        '│   ├── /ai-agent-development\n'
        '│   ├── /crm-ai-integration\n'
        '│   ├── /customer-service-automation\n'
        '│   └── /proposal-automation\n'
        '│\n'
        '├── /industries/                             🆕 NEW\n'
        '│   ├── /property-management    (leverage 5 existing posts)\n'
        '│   ├── /saas\n'
        '│   ├── /retail\n'
        '│   └── /professional-services\n'
        '│\n'
        '├── /case-studies/\n'
        '│   ├── /ai-call-report         ✅ EXISTS (needs schema)\n'
        '│   ├── /proposal-automation    ✅ EXISTS (needs schema)\n'
        '│   └── /[3+ new case studies]  🆕 NEW\n'
        '│\n'
        '├── /about/team/[member-slug]               🆕 NEW\n'
        '├── /blog/                      ✅ EXISTS (14 posts)\n'
        '├── /faq/                                   🆕 NEW\n'
        '└── /contact/                               🆕 NEW'
    ))
    story.append(SP(10))

    story.append(H2('90-Day Implementation Roadmap'))
    roadmap_rows = [
        ('Week 1', 'Critical Fixes',
         'H1 tag, placeholder logo, Organization schema, copyright, llms.txt, meta description'),
        ('Week 2', 'Author + Images',
         'Author bylines on all blog posts, next/image migration, alt text fixes, case study schema'),
        ('Week 3–4', 'Service Pages',
         'Create 5 service pages (800+ words each), update nav from #anchors to /pages'),
        ('Week 5–6', 'Industry Hub',
         'Create /industries/property-management hub, link all 5 PM blog posts'),
        ('Week 6–8', 'Social Proof',
         'Add 3 new case studies with schema, create /about/team page with Person schema'),
        ('Week 8–10', 'Content & FAQ',
         'Create standalone /faq with FAQPage schema, add security headers'),
        ('Week 10–12', 'Technical',
         'Dynamic sitemap, IndexNow, HSTS upgrade, competitor comparison pages'),
    ]
    t = make_table(['Timeline', 'Phase', 'Actions'], roadmap_rows,
                   col_widths=[22*mm, 35*mm, PAGE_W-2*MARGIN-57*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('KPI Targets'))
    kpi_rows = [
        ('SEO Health Score', '51/100', '63/100', '75/100', '82/100'),
        ('Indexed Pages', '~19', '~30', '~50', '~75'),
        ('Blog Posts', '14', '20', '30', '45'),
        ('Case Studies', '2', '3', '5', '8'),
        ('Schema Coverage', '14 (broken)', '20 (fixed)', '35', '60'),
        ('Author Attribution', '0%', '100%', '100%', '100%'),
        ('CWV — CLS', 'Unknown', 'Improved', '<0.1', '<0.1'),
    ]
    t = make_table(['Metric', 'Current', '30 Days', '90 Days', '180 Days'], kpi_rows,
                   col_widths=[55*mm, 28*mm, 28*mm, 28*mm, 28*mm])
    story.append(t)
    story.append(SP(10))

    story.append(H2('Key Strategic Recommendation: Niche vs. Broad'))
    story.append(callout(
        'The property management cluster forming in the blog (5 recent articles) is a strategic signal. '
        'HEXA has two viable paths:\n\n'
        'Option A — Stay General: Cover all industries, build out service pages, compete as "AI automation agency" broadly.\n\n'
        'Option B — Niche Down (Recommended): Fully commit to property management automation as the primary vertical. '
        'Build 15–20 articles, create the industry hub, develop 2–3 PM case studies. '
        'This niche is much easier to own than "general AI agency" and could drive faster qualified leads.',
        '💡', BRAND_ACCENT
    ))

    # ── SECTION 13: ACTION PLAN ───────────────────────────────────────────
    story += section_divider('13', 'Action Plan')
    story += section_header('13', 'Prioritized Action Plan',
        'Organized by priority: Critical → High → Medium → Low')

    story.append(H2('🔴 CRITICAL — Fix This Week'))
    critical_actions = [
        ('C1', 'Add H1 to homepage', '30 min',
         'Wrap hero text in <h1>. Use: "AI Automation Solutions for Modern Businesses" or similar keyword-rich variant.'),
        ('C2', 'Fix placeholder-logo.png in all schema', '1 hour',
         'Replace placeholder-logo.png with real logo URL. One config change affects all 14 blog posts. '
         'Logo must be: real URL, accessible, ≥112×112px, max 600px wide.'),
        ('C3', 'Add Organization + WebSite schema to homepage', '1 hour',
         'Add JSON-LD with Organization (name, url, logo, contactPoint, sameAs) and WebSite types. '
         'See Schema Code Library section for ready-to-use code.'),
        ('C4', 'Update copyright to © 2026', '5 min',
         'Footer reads "© 2025 Hexa Agency". Change to "© 2026 HEXA AI Agency" (also fix name consistency).'),
    ]
    for code, title, effort, desc in critical_actions:
        data = [[
            Paragraph(f'<b>{code}</b>', S('c', fontName='Helvetica-Bold', fontSize=11,
                textColor=WHITE, alignment=TA_CENTER)),
            [
                Paragraph(f'<b>{title}</b> — <font color="#64748B">{effort}</font>',
                    S('t', fontName='Helvetica-Bold', fontSize=10, textColor=BRAND_DARK)),
                Paragraph(desc, S('d', fontName='Helvetica', fontSize=9, textColor=BRAND_DARK, leading=13)),
            ]
        ]]
        t = Table(data, colWidths=[14*mm, PAGE_W-2*MARGIN-14*mm])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,-1), BRAND_RED),
            ('BACKGROUND', (1,0), (1,-1), HexColor('#FFF1F1')),
            ('BOX', (0,0), (-1,-1), 0.5, BRAND_RED),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(t)
        story.append(SP(4))

    story.append(SP(8))
    story.append(H2('🟠 HIGH — Fix Within 2 Weeks'))
    high_actions = [
        ('H1', 'Add author names + bios to all blog posts', '2–4 hr',
         'Create /about/team page. Add individual author bylines. Update BlogPosting schema author from Organization → Person.'),
        ('H2', 'Create dedicated service pages', '3–5 days',
         'Build 5 service pages at /services/[slug]. Each 800+ words. Update navigation from #anchors to real URLs.'),
        ('H3', 'Create /industries/property-management hub', '1–2 days',
         'Build industry hub page (1,000+ words) linking to all 5 property management blog posts.'),
        ('H4', 'Fix image attributes (next/image migration)', '2–4 hr',
         'Use next/image component sitewide. Adds: dimensions, lazy loading, WebP, fetchpriority on hero images.'),
        ('H5', 'Add Article schema to case studies', '30 min',
         'Add datePublished, author, publisher, and about properties. See Schema Code Library.'),
        ('H6', 'Expand homepage meta description', '5 min',
         'From 115 → 155 chars. Current leaves 45 chars of free search snippet space unused.'),
        ('H7', 'Implement dynamic Next.js sitemap', '1–2 hr',
         '5 recent blog posts (Feb 18–27) not in sitemap. Use app/sitemap.ts for auto-generation.'),
        ('H8', 'Create /llms.txt', '30 min',
         'No llms.txt exists. Essential for AI citation visibility. See GEO section for template.'),
    ]
    for code, title, effort, desc in high_actions:
        data = [[
            Paragraph(f'<b>{code}</b>', S('c', fontName='Helvetica-Bold', fontSize=10,
                textColor=WHITE, alignment=TA_CENTER)),
            [
                Paragraph(f'<b>{title}</b> — <font color="#64748B">{effort}</font>',
                    S('t', fontName='Helvetica-Bold', fontSize=9.5, textColor=BRAND_DARK)),
                Paragraph(desc, S('d', fontName='Helvetica', fontSize=8.5, textColor=BRAND_DARK, leading=12)),
            ]
        ]]
        t = Table(data, colWidths=[14*mm, PAGE_W-2*MARGIN-14*mm])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,-1), BRAND_ORANGE),
            ('BACKGROUND', (1,0), (1,-1), HexColor('#FFF7ED')),
            ('BOX', (0,0), (-1,-1), 0.5, BRAND_ORANGE),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ]))
        story.append(t)
        story.append(SP(3))

    story.append(SP(8))
    story.append(H2('🟡 MEDIUM — Fix Within 30 Days'))
    medium_actions = [
        'Add BreadcrumbList schema to blog posts and case studies',
        'Improve blog post alt text (descriptive, not article title)',
        'Add security headers via vercel.json (X-Content-Type-Options, X-Frame-Options, Referrer-Policy)',
        'Upgrade HSTS to include includeSubDomains and preload',
        'Build /about/team page with Person schema for each member',
        'Add 3+ new case studies (with client permission, include testimonial + specific metrics)',
        'Create standalone /faq page (12–15 Q&As + FAQPage schema)',
        'Add CTAs within blog posts linking to relevant service pages',
        'Post on Reddit (r/automation, r/entrepreneur) — first brand signal for AI citation',
        'Reframe or redirect "Why AI is bad" articles (confusing brand positioning)',
    ]
    for item in medium_actions:
        story.append(Paragraph(f'• {item}', styles['bullet']))

    story.append(SP(8))
    story.append(H2('🟢 LOW — Next Quarter'))
    low_actions = [
        'Implement IndexNow protocol for Bing/Yandex faster indexing',
        'Add explicit AI crawler rules to robots.txt',
        'Create competitor comparison pages (/vs/zapier-consulting, /vs/make-agency)',
        'Build YouTube channel with case study walkthroughs (highest AI citation signal)',
        'Create Wikipedia/Wikidata entity for HEXA AI Agency',
        'Create original research report ("State of AI Automation in SMBs 2026")',
        'Add VideoObject schema when YouTube channel launches',
        'Consider moving blog images from Supabase to Vercel Blob storage',
    ]
    for item in low_actions:
        story.append(Paragraph(f'• {item}', styles['bullet']))

    story.append(SP(10))
    story.append(H2('Top 10 Actions by Impact/Effort Matrix'))
    matrix_rows = [
        ('1', 'Fix placeholder logo in schema', '❌ Critical', 'Low (1hr)', 'This week'),
        ('2', 'Add H1 to homepage', '❌ Critical', 'Low (30min)', 'This week'),
        ('3', 'Add author names + bios', '🟠 High', 'Medium (4hr)', 'Week 1–2'),
        ('4', 'Organization + WebSite schema homepage', '❌ Critical', 'Low (1hr)', 'This week'),
        ('5', 'Create service pages', '🟠 High', 'High (3–5 days)', 'Week 2–3'),
        ('6', 'next/image migration (dimensions + lazy)', '🟠 High', 'Medium (2–4hr)', 'Week 2'),
        ('7', 'Create llms.txt', '🟠 High', 'Low (30min)', 'Week 1'),
        ('8', 'Dynamic sitemap (5 posts missing)', '🟠 High', 'Medium (2hr)', 'Week 2'),
        ('9', '/faq standalone page', '🟡 Medium', 'Medium (3hr)', 'Week 4'),
        ('10', '/about/team with Person schema', '🟡 Medium', 'High (1 day)', 'Week 6'),
    ]
    t = make_table(['#', 'Action', 'Priority', 'Effort', 'Target Week'], matrix_rows,
                   col_widths=[10*mm, 85*mm, 30*mm, 28*mm, 28*mm])
    story.append(t)

    # ── SECTION 14: SCHEMA CODE LIBRARY ──────────────────────────────────
    story += section_divider('14', 'Schema Library')
    story += section_header('14', 'Schema Code Library',
        'Ready-to-use JSON-LD for immediate implementation')

    story.append(H2('1. Homepage — Organization + WebSite'))
    story.append(code_block(
        '{\n'
        '  "@context": "https://schema.org",\n'
        '  "@graph": [\n'
        '    {\n'
        '      "@type": "Organization",\n'
        '      "@id": "https://www.hexaaiagency.com/#organization",\n'
        '      "name": "HEXA AI Agency",\n'
        '      "url": "https://www.hexaaiagency.com",\n'
        '      "logo": {\n'
        '        "@type": "ImageObject",\n'
        '        "url": "https://www.hexaaiagency.com/hexa-logo.png",\n'
        '        "width": 600, "height": 60\n'
        '      },\n'
        '      "email": "hello@hexaaiagency.com",\n'
        '      "contactPoint": {\n'
        '        "@type": "ContactPoint",\n'
        '        "email": "hello@hexaaiagency.com",\n'
        '        "contactType": "customer service"\n'
        '      },\n'
        '      "sameAs": [\n'
        '        "https://www.linkedin.com/company/hexa-ai-agency/",\n'
        '        "https://www.instagram.com/hexa_aiagency",\n'
        '        "https://x.com/hexa_aiagency"\n'
        '      ]\n'
        '    },\n'
        '    {\n'
        '      "@type": "WebSite",\n'
        '      "url": "https://www.hexaaiagency.com",\n'
        '      "name": "HEXA AI Agency",\n'
        '      "publisher": {"@id": "https://www.hexaaiagency.com/#organization"}\n'
        '    }\n'
        '  ]\n'
        '}'
    ))
    story.append(SP(8))

    story.append(H2('2. Blog Post — Fixed BlogPosting Schema'))
    story.append(code_block(
        '{\n'
        '  "@context": "https://schema.org",\n'
        '  "@type": "BlogPosting",\n'
        '  "headline": "[Article Title]",\n'
        '  "description": "[Meta Description]",\n'
        '  "datePublished": "[ISO datetime]",\n'
        '  "dateModified": "[ISO datetime]",\n'
        '  "image": {"@type": "ImageObject",\n'
        '    "url": "[Cover Image URL]", "width": 1200, "height": 630},\n'
        '  "url": "https://www.hexaaiagency.com/blog/[slug]",\n'
        '  "author": {\n'
        '    "@type": "Person",\n'
        '    "name": "[Author Name]",\n'
        '    "url": "https://www.hexaaiagency.com/team/[slug]",\n'
        '    "sameAs": "https://www.linkedin.com/in/[linkedin]"\n'
        '  },\n'
        '  "publisher": {\n'
        '    "@type": "Organization",\n'
        '    "name": "HEXA AI Agency",\n'
        '    "@id": "https://www.hexaaiagency.com/#organization",\n'
        '    "logo": {"@type": "ImageObject",\n'
        '      "url": "https://www.hexaaiagency.com/hexa-logo.png",\n'
        '      "width": 600, "height": 60}\n'
        '  }\n'
        '}'
    ))
    story.append(SP(8))

    story.append(H2('3. Case Study — Article Schema'))
    story.append(code_block(
        '{\n'
        '  "@context": "https://schema.org",\n'
        '  "@type": "Article",\n'
        '  "headline": "Case Study: Proposal Automation — 95% Faster Drafting",\n'
        '  "description": "How AI reduced proposal drafting from hours to minutes.",\n'
        '  "datePublished": "2026-01-XX",\n'
        '  "dateModified": "2026-02-17",\n'
        '  "author": {"@id": "https://www.hexaaiagency.com/#organization"},\n'
        '  "publisher": {"@id": "https://www.hexaaiagency.com/#organization"},\n'
        '  "about": {"@type": "Service", "name": "AI Workflow Automation"},\n'
        '  "image": "https://www.hexaaiagency.com/proposal-flow.jpg"\n'
        '}'
    ))
    story.append(SP(8))

    story.append(H2('4. Team Member — Person Schema'))
    story.append(code_block(
        '{\n'
        '  "@context": "https://schema.org",\n'
        '  "@type": "Person",\n'
        '  "name": "[Team Member Name]",\n'
        '  "jobTitle": "[Title, e.g. AI Automation Specialist]",\n'
        '  "worksFor": {"@id": "https://www.hexaaiagency.com/#organization"},\n'
        '  "url": "https://www.hexaaiagency.com/team/[slug]",\n'
        '  "image": "https://www.hexaaiagency.com/team/[photo].webp",\n'
        '  "sameAs": ["https://www.linkedin.com/in/[profile]"],\n'
        '  "description": "[Brief bio, credentials, experience]"\n'
        '}'
    ))
    story.append(SP(8))

    story.append(H2('5. BreadcrumbList (Blog Post)'))
    story.append(code_block(
        '{\n'
        '  "@context": "https://schema.org",\n'
        '  "@type": "BreadcrumbList",\n'
        '  "itemListElement": [\n'
        '    {"@type": "ListItem", "position": 1,\n'
        '     "name": "Home", "item": "https://www.hexaaiagency.com"},\n'
        '    {"@type": "ListItem", "position": 2,\n'
        '     "name": "Blog", "item": "https://www.hexaaiagency.com/blog"},\n'
        '    {"@type": "ListItem", "position": 3,\n'
        '     "name": "[Post Title]",\n'
        '     "item": "https://www.hexaaiagency.com/blog/[slug]"}\n'
        '  ]\n'
        '}'
    ))
    story.append(SP(8))

    story.append(H2('6. FAQPage (for /faq page)'))
    story.append(code_block(
        '{\n'
        '  "@context": "https://schema.org",\n'
        '  "@type": "FAQPage",\n'
        '  "mainEntity": [\n'
        '    {\n'
        '      "@type": "Question",\n'
        '      "name": "How long does an AI automation project take?",\n'
        '      "acceptedAnswer": {\n'
        '        "@type": "Answer",\n'
        '        "text": "Most HEXA AI projects take 4–12 weeks from kickoff..."\n'
        '      }\n'
        '    },\n'
        '    {\n'
        '      "@type": "Question",\n'
        '      "name": "What is the typical ROI on AI automation?",\n'
        '      "acceptedAnswer": {\n'
        '        "@type": "Answer",\n'
        '        "text": "Based on 50+ implementations, typical payback period is 3–8 months..."\n'
        '      }\n'
        '    }\n'
        '  ]\n'
        '}'
    ))

    # ── FINAL SPACER ─────────────────────────────────────────────────────
    story.append(SP(20))
    story.append(HR())
    story.append(Paragraph(
        'Report generated by <b>Claude SEO v1.2.0</b> — Full SEO audit of hexaaiagency.com '
        '— All 12 sub-skills executed — 2026-03-02',
        styles['footer']
    ))

    # ── BUILD ─────────────────────────────────────────────────────────────
    def on_first(c, doc):
        cover_page(c, doc)

    def on_later(c, doc):
        pt.onPage(c, doc)

    doc.build(story,
              onFirstPage=on_first,
              onLaterPages=on_later)
    print(f'PDF saved → {output_path}')


if __name__ == '__main__':
    out = '/Users/godzilla/CLI/ Seo Report/claude-seo/HEXA-AI-SEO-AUDIT-2026.pdf'
    build_pdf(out)
