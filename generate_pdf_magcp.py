#!/usr/bin/env python3
"""
Full SEO Audit PDF — MAG Capital Partners (magcp.com)
Professional PDF report using ReportLab.
"""

import os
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
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

# ─── BRAND COLOURS ──────────────────────────────────────────────────────────
BRAND_DARK   = HexColor('#0F172A')
BRAND_ACCENT = HexColor('#1D4ED8')   # Deep professional blue (vs indigo)
BRAND_LIGHT  = HexColor('#EFF6FF')   # Soft blue bg
BRAND_GREEN  = HexColor('#15803D')
BRAND_ORANGE = HexColor('#C2410C')
BRAND_RED    = HexColor('#B91C1C')
BRAND_YELLOW = HexColor('#92400E')
BRAND_GREY   = HexColor('#475569')
BRAND_LGREY  = HexColor('#F1F5F9')
BRAND_BORDER = HexColor('#CBD5E1')
WHITE        = colors.white

PAGE_W, PAGE_H = A4
MARGIN = 20 * mm
CONTENT_W = PAGE_W - 2 * MARGIN

# ─── STYLES ──────────────────────────────────────────────────────────────────

def S(name, **kw):
    return ParagraphStyle(name, **kw)

styles = {
    'cover_label': S('cover_label',
        fontName='Helvetica', fontSize=10, textColor=BRAND_ACCENT,
        spaceAfter=4, alignment=TA_CENTER, letterSpacing=2),
    'cover_title': S('cover_title',
        fontName='Helvetica-Bold', fontSize=30, textColor=WHITE,
        spaceAfter=6, leading=36, alignment=TA_CENTER),
    'cover_sub': S('cover_sub',
        fontName='Helvetica', fontSize=13, textColor=HexColor('#CBD5E1'),
        spaceAfter=4, alignment=TA_CENTER),
    'cover_meta': S('cover_meta',
        fontName='Helvetica', fontSize=10, textColor=HexColor('#94A3B8'),
        alignment=TA_CENTER),
    'toc_h': S('toc_h',
        fontName='Helvetica-Bold', fontSize=14, textColor=BRAND_DARK,
        spaceBefore=16, spaceAfter=8),
    'toc_item': S('toc_item',
        fontName='Helvetica', fontSize=10, textColor=BRAND_DARK,
        leftIndent=8, spaceAfter=5, leading=14),
    'toc_section': S('toc_section',
        fontName='Helvetica-Bold', fontSize=10, textColor=BRAND_ACCENT,
        leftIndent=0, spaceAfter=3),
    'h1': S('h1',
        fontName='Helvetica-Bold', fontSize=18, textColor=BRAND_DARK,
        spaceBefore=16, spaceAfter=6, leading=24),
    'h2': S('h2',
        fontName='Helvetica-Bold', fontSize=13, textColor=BRAND_DARK,
        spaceBefore=12, spaceAfter=4, leading=18),
    'h3': S('h3',
        fontName='Helvetica-Bold', fontSize=10.5, textColor=BRAND_ACCENT,
        spaceBefore=8, spaceAfter=3, leading=15),
    'h4': S('h4',
        fontName='Helvetica-Bold', fontSize=9.5, textColor=BRAND_GREY,
        spaceBefore=6, spaceAfter=2),
    'body': S('body',
        fontName='Helvetica', fontSize=9.5, textColor=BRAND_DARK,
        spaceAfter=5, leading=15),
    'body_j': S('body_j',
        fontName='Helvetica', fontSize=9.5, textColor=BRAND_DARK,
        spaceAfter=5, leading=15, alignment=TA_JUSTIFY),
    'bullet': S('bullet',
        fontName='Helvetica', fontSize=9.5, textColor=BRAND_DARK,
        leftIndent=16, spaceAfter=3, leading=14, bulletIndent=4),
    'bullet_sm': S('bullet_sm',
        fontName='Helvetica', fontSize=9, textColor=BRAND_GREY,
        leftIndent=16, spaceAfter=2, leading=13, bulletIndent=4),
    'code': S('code',
        fontName='Courier', fontSize=7.5, textColor=HexColor('#1E293B'),
        backColor=BRAND_LGREY, leftIndent=10, rightIndent=10,
        spaceBefore=4, spaceAfter=4, leading=12,
        borderPad=5, borderColor=BRAND_BORDER,
        borderWidth=0.5),
    'footer': S('footer',
        fontName='Helvetica', fontSize=7.5, textColor=BRAND_GREY,
        alignment=TA_CENTER),
    'caption': S('caption',
        fontName='Helvetica-Oblique', fontSize=8, textColor=BRAND_GREY,
        alignment=TA_CENTER, spaceAfter=6),
    'label_pill': S('label_pill',
        fontName='Helvetica-Bold', fontSize=8, textColor=WHITE),
    'priority_c': S('priority_c',
        fontName='Helvetica-Bold', fontSize=8.5, textColor=WHITE,
        backColor=BRAND_RED),
    'priority_h': S('priority_h',
        fontName='Helvetica-Bold', fontSize=8.5, textColor=WHITE,
        backColor=BRAND_ORANGE),
}

# ─── HELPERS ─────────────────────────────────────────────────────────────────

def status_color(val):
    v = str(val).lower()
    if any(x in v for x in ['✅', 'pass', 'good', 'yes', 'allowed']): return BRAND_GREEN
    if any(x in v for x in ['❌', 'fail', 'missing', 'critical', 'empty', 'no']): return BRAND_RED
    if any(x in v for x in ['⚠️', 'warn', 'partial', 'verify', 'medium', 'needs', 'at risk']): return BRAND_ORANGE
    return BRAND_DARK

def make_table(headers, rows, col_widths=None, zebra=True):
    if col_widths is None:
        col_widths = [CONTENT_W / len(headers)] * len(headers)
    hdr = [Paragraph(f'<b>{h}</b>', S('th', fontName='Helvetica-Bold',
           fontSize=8.5, textColor=WHITE)) for h in headers]
    data = [hdr]
    for row in rows:
        r = []
        for cell in row:
            c = str(cell)
            col = status_color(c)
            p = Paragraph(c, S('td', fontName='Helvetica', fontSize=8.5,
                              textColor=col, leading=13))
            r.append(p)
        data.append(r)
    bg_rows = [WHITE, BRAND_LGREY] if zebra else [WHITE]
    style = TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BRAND_DARK),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('FONTNAME',   (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE',   (0,0), (-1,-1), 8.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), bg_rows),
        ('GRID', (0,0), (-1,-1), 0.3, BRAND_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 7),
        ('RIGHTPADDING', (0,0), (-1,-1), 7),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(style)
    return t

def score_row_color(score_str):
    try:
        v = int(str(score_str).split('/')[0].strip())
        if v >= 70: return BRAND_GREEN
        if v >= 50: return BRAND_ORANGE
        return BRAND_RED
    except:
        return BRAND_DARK

def P(text, style='body'): return Paragraph(text, styles[style])
def H1(t): return Paragraph(t, styles['h1'])
def H2(t): return Paragraph(t, styles['h2'])
def H3(t): return Paragraph(t, styles['h3'])
def SP(n=6): return Spacer(1, n)
def HR(): return HRFlowable(width='100%', thickness=0.5,
                             color=BRAND_BORDER, spaceAfter=6, spaceBefore=2)
def bullet_list(items, small=False):
    st = 'bullet_sm' if small else 'bullet'
    return [Paragraph(f'• {item}', styles[st]) for item in items]

def code_block(text):
    lines = text.strip().split('\n')
    content = '<br/>'.join(l.replace(' ', '&nbsp;').replace('<', '&lt;').replace('>', '&gt;') for l in lines)
    return Paragraph(content, styles['code'])

def score_badge(label, score_str, color=None, note=''):
    if color is None:
        color = score_row_color(score_str)
    data = [[
        Paragraph(f'<b>{score_str}</b>', S('sc', fontName='Helvetica-Bold',
            fontSize=26, textColor=color, alignment=TA_CENTER)),
        [
            Paragraph(f'<b>{label}</b>', S('sl', fontName='Helvetica-Bold',
                fontSize=10, textColor=BRAND_DARK)),
            Paragraph(note, S('sn', fontName='Helvetica', fontSize=8.5,
                textColor=BRAND_GREY)) if note else Spacer(1, 1)
        ]
    ]]
    t = Table(data, colWidths=[26*mm, CONTENT_W - 26*mm])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('BOX', (0,0), (-1,-1), 1.5, color),
        ('BACKGROUND', (0,0), (0,-1), BRAND_LIGHT),
    ]))
    return t

def callout(text, icon='→', color=BRAND_ACCENT):
    data = [[
        Paragraph(f'<b>{icon}</b>', S('ci', fontName='Helvetica-Bold',
            fontSize=12, textColor=color, alignment=TA_CENTER)),
        Paragraph(text, S('cb', fontName='Helvetica', fontSize=9.5,
            textColor=BRAND_DARK, leading=14))
    ]]
    t = Table(data, colWidths=[12*mm, CONTENT_W - 12*mm])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,0), (-1,-1), BRAND_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, color),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    return t

def action_card(code, title, category, effort, description, color=BRAND_RED):
    data = [[
        [
            Paragraph(f'<b>{code}</b>', S('ac', fontName='Helvetica-Bold',
                fontSize=11, textColor=WHITE, alignment=TA_CENTER)),
            Paragraph(category, S('acat', fontName='Helvetica', fontSize=8,
                textColor=HexColor('#CBD5E1'), alignment=TA_CENTER)),
        ],
        [
            Paragraph(f'<b>{title}</b>', S('at', fontName='Helvetica-Bold',
                fontSize=10, textColor=BRAND_DARK)),
            Paragraph(f'<b>Effort:</b> {effort}', S('ae', fontName='Helvetica',
                fontSize=8.5, textColor=BRAND_GREY)),
            Paragraph(description, S('ad', fontName='Helvetica', fontSize=9,
                textColor=BRAND_DARK, leading=13, spaceAfter=2)),
        ]
    ]]
    t = Table(data, colWidths=[22*mm, CONTENT_W - 22*mm])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BACKGROUND', (0,0), (0,-1), color),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('BOX', (0,0), (-1,-1), 0.5, BRAND_BORDER),
        ('LINEAFTER', (0,0), (0,-1), 1, color),
    ]))
    return t

def section_header(number, title, subtitle=''):
    data = [[
        Paragraph(f'<font color="#FFFFFF"><b>{number}</b></font>',
            S('sn', fontName='Helvetica-Bold', fontSize=20,
              textColor=WHITE, alignment=TA_CENTER)),
        [
            Paragraph(title, styles['h1']),
            Paragraph(subtitle, S('st', fontName='Helvetica', fontSize=10,
                textColor=BRAND_GREY)) if subtitle else Spacer(1, 1)
        ]
    ]]
    t = Table(data, colWidths=[20*mm, CONTENT_W - 20*mm])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,0), (0,-1), BRAND_ACCENT),
        ('BACKGROUND', (1,0), (1,-1), BRAND_LIGHT),
        ('BOX', (0,0), (-1,-1), 1.5, BRAND_ACCENT),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    return [t, Spacer(1, 8)]

# ─── PAGE TEMPLATE ────────────────────────────────────────────────────────────

class PageDraw:
    def __init__(self):
        pass

    def onPage(self, c: canvas.Canvas, doc):
        c.saveState()
        # Top accent bar
        c.setFillColor(BRAND_ACCENT)
        c.rect(0, PAGE_H - 5, PAGE_W, 5, fill=1, stroke=0)
        # Footer bar
        c.setFillColor(BRAND_LGREY)
        c.rect(0, 0, PAGE_W, 13 * mm, fill=1, stroke=0)
        # Footer separator
        c.setStrokeColor(BRAND_BORDER)
        c.setLineWidth(0.5)
        c.line(MARGIN, 13 * mm, PAGE_W - MARGIN, 13 * mm)
        # Footer left
        c.setFont('Helvetica', 7.5)
        c.setFillColor(BRAND_GREY)
        c.drawString(MARGIN, 7.5 * mm, 'MAG Capital Partners  ·  Full SEO Audit Report  ·  March 2026')
        # Footer right - page number
        c.drawRightString(PAGE_W - MARGIN, 7.5 * mm, f'Page {doc.page}')
        c.restoreState()

    def onFirstPage(self, c: canvas.Canvas, doc):
        pass

# ─── COVER PAGE ───────────────────────────────────────────────────────────────

def cover_page(c: canvas.Canvas, doc):
    c.saveState()
    # Full-bleed dark background
    c.setFillColor(BRAND_DARK)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    # Blue accent top
    c.setFillColor(BRAND_ACCENT)
    c.rect(0, PAGE_H - 8, PAGE_W, 8, fill=1, stroke=0)
    # Subtle left bar
    c.setFillColor(HexColor('#1E293B'))
    c.rect(0, 0, 10, PAGE_H, fill=1, stroke=0)
    # Right bar
    c.rect(PAGE_W - 10, 0, 10, PAGE_H, fill=1, stroke=0)

    # Score circle
    cx, cy, r = PAGE_W / 2, PAGE_H * 0.50, 55
    c.setFillColor(HexColor('#1E293B'))
    c.circle(cx, cy, r, fill=1, stroke=0)
    c.setFillColor(BRAND_ACCENT)
    c.setLineWidth(3)
    c.circle(cx, cy, r, fill=0, stroke=1)
    c.setFont('Helvetica-Bold', 38)
    c.setFillColor(WHITE)
    c.drawCentredString(cx, cy + 10, '44')
    c.setFont('Helvetica', 11)
    c.setFillColor(HexColor('#94A3B8'))
    c.drawCentredString(cx, cy - 10, '/ 100')
    c.setFont('Helvetica', 9)
    c.drawCentredString(cx, cy - 22, 'SEO HEALTH SCORE')

    # Header
    c.setFont('Helvetica-Bold', 9)
    c.setFillColor(BRAND_ACCENT)
    c.drawCentredString(PAGE_W / 2, PAGE_H * 0.87, 'FULL SEO AUDIT REPORT  ·  2026')

    c.setFont('Helvetica-Bold', 28)
    c.setFillColor(WHITE)
    c.drawCentredString(PAGE_W / 2, PAGE_H * 0.80, 'magcp.com')

    c.setFont('Helvetica', 13)
    c.setFillColor(HexColor('#CBD5E1'))
    c.drawCentredString(PAGE_W / 2, PAGE_H * 0.74, 'MAG Capital Partners')

    c.setFont('Helvetica', 10)
    c.setFillColor(HexColor('#64748B'))
    c.drawCentredString(PAGE_W / 2, PAGE_H * 0.70, 'Private Investment Firm  ·  Industrial Real Estate  ·  Dallas, TX')

    # Meta pills
    meta = [
        ('Audited', '2026-03-02'),
        ('Pages', '15 Total'),
        ('Skills', '12 / 12'),
    ]
    pill_y = PAGE_H * 0.36
    total_w = sum(60 for _ in meta) + (len(meta) - 1) * 12
    start_x = (PAGE_W - total_w) / 2
    for label, val in meta:
        c.setFillColor(HexColor('#1E293B'))
        c.roundRect(start_x, pill_y, 60, 28, 4, fill=1, stroke=0)
        c.setFont('Helvetica', 7)
        c.setFillColor(BRAND_ACCENT)
        c.drawCentredString(start_x + 30, pill_y + 19, label.upper())
        c.setFont('Helvetica-Bold', 10)
        c.setFillColor(WHITE)
        c.drawCentredString(start_x + 30, pill_y + 7, val)
        start_x += 72

    # Bottom strip
    c.setFillColor(HexColor('#1E293B'))
    c.rect(0, 0, PAGE_W, 20 * mm, fill=1, stroke=0)
    c.setFont('Helvetica', 8)
    c.setFillColor(HexColor('#475569'))
    c.drawCentredString(PAGE_W / 2, 12 * mm, 'Confidential  ·  Prepared for MAG Capital Partners')
    c.drawCentredString(PAGE_W / 2, 7 * mm, 'magcp.com  ·  contact@magcp.com  ·  817-382-7954')
    c.restoreState()

# ─── PDF BUILD ────────────────────────────────────────────────────────────────

def build_pdf(output_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN + 8, bottomMargin=16*mm,
        title='MAG Capital Partners — Full SEO Audit Report 2026',
        author='SEO Audit',
        subject='Full SEO Audit — magcp.com',
    )

    page_tmpl = PageDraw()
    story = []

    # ── COVER ──
    story.append(PageBreak())

    # ── TABLE OF CONTENTS ──
    story.append(PageBreak())
    story.append(SP(8))
    story.append(Paragraph('Table of Contents', styles['toc_h']))
    story.append(HR())
    toc_items = [
        ('Executive Summary', 'SEO Health Score, Critical Issues, Quick Wins'),
        ('Site Overview', 'Pages crawled, technology stack, business profile'),
        ('1 — Technical SEO', 'Crawlability, indexability, security, URL structure, mobile, CWV, schema, JS'),
        ('2 — Content Quality & E-E-A-T', 'E-E-A-T scoring, YMYL compliance, content depth, keyword gaps'),
        ('3 — On-Page SEO', 'Title tags, meta descriptions, H1 tags, per-page scorecard'),
        ('4 — Schema / Structured Data', 'Existing schema audit, missing opportunities'),
        ('5 — Performance / Core Web Vitals', 'LCP, INP, CLS — bottleneck analysis and fixes'),
        ('6 — Image Optimization', 'Alt text, format, lazy loading, CDN'),
        ('7 — Sitemap Analysis', 'URL coverage, WooCommerce contamination, post-sitemap fix'),
        ('8 — GEO — AI Search Readiness', 'Platform breakdown, citability, llms.txt, brand signals'),
        ('9 — Hreflang & International SEO', 'Language and geo signals'),
        ('10 — Programmatic SEO', 'Content opportunities and architecture'),
        ('11 — Strategic SEO Plan', '90-day roadmap, KPI targets, content architecture'),
        ('12 — Critical Action Plan', 'Prioritized Critical → High → Medium → Low'),
        ('13 — Schema Code Library', 'Ready-to-use JSON-LD snippets'),
    ]
    for title, sub in toc_items:
        story.append(Paragraph(f'<b>{title}</b>  <font color="#64748B" size="8">{sub}</font>',
            styles['toc_item']))
    story.append(SP(4))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION: EXECUTIVE SUMMARY
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('', 'Executive Summary', 'Overall performance at a glance')

    story.append(score_badge('SEO Health Score', '44 / 100',
        color=BRAND_RED,
        note='Current state — 90-day target: 68–72/100 with Critical + High fixes implemented'))
    story.append(SP(10))

    story.append(H2('Score Breakdown by Category'))
    score_rows = [
        ('Technical SEO', '25%', '58 / 100', '14.5'),
        ('Content Quality / E-E-A-T', '25%', '41 / 100', '10.3'),
        ('On-Page SEO', '20%', '38 / 100', '7.6'),
        ('Schema / Structured Data', '10%', '30 / 100', '3.0'),
        ('Performance (CWV)', '10%', '52 / 100', '5.2'),
        ('Images', '5%', '32 / 100', '1.6'),
        ('AI Search Readiness (GEO)', '5%', '41 / 100', '2.1'),
        ('TOTAL', '100%', '—', '44.3 / 100'),
    ]
    story.append(make_table(
        ['Category', 'Weight', 'Raw Score', 'Weighted'],
        score_rows,
        col_widths=[90*mm, 20*mm, 40*mm, 35*mm]
    ))
    story.append(SP(12))

    story.append(H2('Top 5 Critical Issues'))
    criticals = [
        'Homepage H1 is a brand tagline ("Finding Bold Routes") — zero keyword signal; /team/ has the same problem ("Forging the Path")',
        'Core business pages severely thin — /our-approach/ (~375 words), /our-investments/ (~375 words), /giving-back/ (~135 words) fail YMYL financial content minimums',
        'Post sitemap completely empty — no press/news posts indexed; zero original authored content on the domain',
        'WooCommerce utility pages indexed — /cart/, /checkout/, /my-account/, /form-confirmation/ waste crawl budget',
        'No Person schema for 26 team members — the firm\'s strongest E-E-A-T asset has zero structured data support',
    ]
    story += bullet_list(criticals)
    story.append(SP(10))

    story.append(H2('Top 5 Quick Wins'))
    wins = [
        'Replace H1 on homepage with "Industrial Real Estate Investment Firm | Dallas, TX" — 30 minutes',
        'Noindex /cart/, /checkout/, /my-account/, /form-confirmation/ via Yoast — 30 minutes',
        'Write meta description for /giving-back/ — 15 minutes',
        'Create /llms.txt with firm facts for AI crawler guidance — 45 minutes',
        'Add descriptive alt text to all 26 team headshots via WordPress media library — 2 hours',
    ]
    story += bullet_list(wins)
    story.append(SP(10))

    story.append(H2('The MAGCP Paradox'))
    story.append(callout(
        '26 credentialed professionals (CCIM, MAI, CPA, CFA, Air Force Academy, UC Berkeley, Texas A&M) '
        'with 50+ years combined experience and $2.5B+ in commercial real estate transactions have produced '
        'approximately 2,200 words of substantive content across six service pages. '
        'The expertise exists in the humans — not in the content.',
        icon='!', color=BRAND_RED
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION: SITE OVERVIEW
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('', 'Site Overview', 'Business profile and technology stack')

    overview_rows = [
        ('Domain', 'magcp.com'),
        ('Company', 'MAG Capital Partners (MAGCP)'),
        ('Headquarters', '4020 Maple Avenue, Suite 525, Dallas, TX 75219'),
        ('Phone', '817-382-7954'),
        ('Email', 'contact@magcp.com'),
        ('Founded', '2015 — Dax T.S. Mitchell & Andrew Gi'),
        ('Team Size', '26 named professionals'),
        ('Business Type', 'Private Investment Firm — Industrial Real Estate + Operating Companies'),
        ('Active Funds', 'Industrial Fund I (June 2022), Fund II (Feb 2023), Fund III (Q1 2025) + REITs'),
        ('JV Partners', 'Related Companies, Crystal Asset Management, Sword Industrial Partners'),
        ('CMS', 'WordPress + Yoast SEO'),
        ('E-Commerce', 'WooCommerce (Haberdashery/merchandise shop)'),
        ('Analytics', 'Google Analytics 4 + Google Site Kit'),
        ('Fonts', 'Adobe Typekit (external CDN)'),
        ('Forms', 'Gravity Forms'),
        ('Total Pages', '15 in page-sitemap + 0 in post-sitemap (empty)'),
        ('Social', 'Twitter, YouTube, LinkedIn, Instagram, Facebook'),
    ]
    story.append(make_table(['Property', 'Value'], overview_rows,
        col_widths=[55*mm, 110*mm]))
    story.append(SP(10))

    story.append(H2('Pages Crawled'))
    pages_rows = [
        ('/', 'Homepage', '~350w', '❌ Thin + keyword-free H1'),
        ('/our-approach/', 'Strategy/About', '~375w', '❌ YMYL minimum failure'),
        ('/team/', 'Team', '~6,750w', '✅ Strong bios, ❌ no Person schema'),
        ('/our-investments/', 'Portfolio', '~375w', '❌ Thin for service page'),
        ('/news/', 'Press Hub', 'N/A', '⚠️ No individual posts indexed'),
        ('/connect/', 'Contact', '~450w', '✅ Adequate'),
        ('/giving-back/', 'CSR', '~135w', '❌ No meta desc, very thin'),
        ('/shop/', 'E-Commerce', '—', '⚠️ Verify if intentional'),
        ('/cart/', 'WooCommerce', '—', '❌ NOINDEX — remove from sitemap'),
        ('/checkout/', 'WooCommerce', '—', '❌ NOINDEX — remove from sitemap'),
        ('/my-account/', 'WooCommerce', '—', '❌ NOINDEX — remove from sitemap'),
        ('/form-confirmation/', 'Utility', '—', '❌ NOINDEX — remove from sitemap'),
        ('/privacy-policy/', 'Legal', '—', '✅ Keep'),
    ]
    story.append(make_table(['URL', 'Type', 'Words', 'Audit Note'], pages_rows,
        col_widths=[42*mm, 28*mm, 18*mm, 77*mm]))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 1: TECHNICAL SEO
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('01', 'Technical SEO', 'Crawlability · Indexability · Security · Performance Infrastructure')

    story.append(score_badge('Technical SEO Score', '58 / 100',
        color=BRAND_ORANGE,
        note='8 categories evaluated — 4 critical fixes identified'))
    story.append(SP(10))

    story.append(H2('1.1 — Crawlability'))
    crawl_rows = [
        ('robots.txt exists', '✅ Pass', '—'),
        ('Sitemap declared in robots.txt', '✅ Pass', 'Sitemap: https://magcp.com/sitemap_index.xml'),
        ('Duplicate User-agent blocks', '❌ Critical', 'Two User-agent: * blocks — RFC 9309 violation'),
        ('Crawl-delay: 10 set', '⚠️ High', 'Excessive for 15-page site; Bingbot honors this'),
        ('post-sitemap.xml empty', '❌ Critical', '0 URLs — press content invisible to Google'),
        ('WooCommerce pages in sitemap', '❌ High', '/cart/, /checkout/, /my-account/ indexed'),
        ('Sitemap index structure', '✅ Pass', '4 sub-sitemaps properly referenced'),
    ]
    story.append(make_table(['Check', 'Status', 'Notes'], crawl_rows,
        col_widths=[55*mm, 35*mm, 75*mm]))
    story.append(SP(6))

    story.append(H3('Fixed robots.txt'))
    story.append(code_block("""User-agent: *
Disallow: /wp-content/uploads/wc-logs/
Disallow: /wp-admin/
Disallow: /?s=
Disallow: /search/
Disallow: /wp-json/
Disallow: /?rest_route=
Disallow: /checkout/
Disallow: /cart/
Disallow: /my-account/
Disallow: /form-confirmation/
Allow: /wp-admin/admin-ajax.php

Sitemap: https://magcp.com/sitemap_index.xml"""))
    story.append(SP(10))

    story.append(H2('1.2 — Indexability'))
    index_rows = [
        ('WooCommerce utility pages indexed', '❌ Critical', 'Fix: Yoast → Advanced → noindex'),
        ('post-sitemap.xml empty', '❌ Critical', 'Investigate Yoast post type settings'),
        ('/giving-back/ missing meta description', '❌ High', 'Google auto-generates poor snippet'),
        ('Thin content on core pages', '⚠️ High', 'YMYL minimum failures on 4 pages'),
        ('/contact-us/ + /connect/ duplication', '⚠️ Medium', 'Audit and 301 redirect or canonicalize'),
        ('Canonical tags', '✅ Pass', 'Yoast auto-generates self-referencing'),
        ('No critical noindex on key pages', '✅ Pass', 'Core pages indexable'),
    ]
    story.append(make_table(['Check', 'Status', 'Notes'], index_rows,
        col_widths=[65*mm, 35*mm, 65*mm]))
    story.append(SP(10))

    story.append(H2('1.3 — Security'))
    sec_rows = [
        ('HTTPS / SSL', '✅ Pass', 'Confirmed active'),
        ('WooCommerce directories blocked', '✅ Pass', '/woocommerce_uploads/ disallowed'),
        ('Content-Security-Policy', '⚠️ Likely absent', 'Standard WordPress — add via plugin or server'),
        ('X-Frame-Options', '⚠️ Likely absent', 'Clickjacking protection missing'),
        ('HSTS header', '⚠️ Likely absent', 'Set at hosting/Cloudflare level'),
        ('REST API user enumeration', '⚠️ Medium', '/wp-json/wp/v2/users exposes usernames'),
        ('Adobe Typekit third-party', '⚠️ Medium', 'Visitor IPs sent to Adobe — GDPR/CCPA note'),
    ]
    story.append(make_table(['Check', 'Status', 'Notes'], sec_rows,
        col_widths=[55*mm, 40*mm, 70*mm]))
    story.append(SP(10))

    story.append(H2('1.4–1.5 — URL Structure & Mobile'))
    urlmob_rows = [
        ('Clean permalink structure', '✅ Pass', 'No ?p=123 patterns'),
        ('Logical page hierarchy', '✅ Pass', 'Root-level appropriate for site size'),
        ('WooCommerce URL bloat', '⚠️ Medium', 'Non-core to investment business'),
        ('Responsive theme', '✅ Pass (assumed)', 'Modern WordPress'),
        ('Lazy loading images', '✅ Pass', 'loading="lazy" confirmed'),
        ('WebP image format', '✅ Pass', 'Confirmed on site'),
        ('sizes=auto attribute', '✅ Pass', 'Chrome 121+ compatible'),
        ('Adobe Typekit mobile risk', '⚠️ Medium', 'External font on slow connections'),
    ]
    story.append(make_table(['Check', 'Status', 'Notes'], urlmob_rows,
        col_widths=[55*mm, 40*mm, 70*mm]))
    story.append(SP(10))

    story.append(H2('1.6 — Core Web Vitals (Inferred from Tech Stack)'))
    cwv_rows = [
        ('LCP — Largest Contentful Paint', 'Good: ≤2.5s', '⚠️ ~2.8–3.8s', 'Adobe Typekit + no CDN + WooCommerce'),
        ('INP — Interaction to Next Paint', 'Good: ≤200ms', '⚠️ ~200–350ms', 'WooCommerce cart fragments + GA4 Site Kit'),
        ('CLS — Cumulative Layout Shift', 'Good: ≤0.1', '⚠️ 0.05–0.18', 'Font FOUT + sizes=auto + image dimensions'),
    ]
    story.append(make_table(
        ['Metric', 'Good Threshold', 'Expected', 'Primary Driver'],
        cwv_rows,
        col_widths=[42*mm, 28*mm, 30*mm, 65*mm]
    ))
    story.append(SP(6))
    story.append(H3('Performance Fix Priority'))
    cwv_fixes = [
        'Implement CDN — Cloudflare free tier (DNS change only, 1–2 hours): LCP ↓ 200–800ms',
        'Preconnect to Adobe Typekit (add 2 link tags to &lt;head&gt;, 30 min): LCP ↓ 200–600ms',
        'Disable wc-cart-fragments on non-shop pages (PHP snippet, 30 min): INP ↓ 50–150ms',
        'Replace Google Site Kit with direct GA4 gtag.js (30 min): INP ↓ 20–60ms',
        'Add explicit width + height attributes to all img tags: CLS ↓ 0.02–0.08',
        'Add fetchpriority="high" to homepage hero image (30 min): LCP ↓ significant',
        'Install WP Rocket page caching (1–2 hours): LCP ↓ overall',
    ]
    story += bullet_list(cwv_fixes, small=True)
    story.append(SP(10))

    story.append(H2('1.7 — Structured Data'))
    schema_rows = [
        ('Organization', 'Sitewide', '⚠️ Partial', 'Missing: foundingDate, @id, PostalAddress, email'),
        ('WebSite', 'Sitewide', '✅ Pass', 'SearchAction present'),
        ('WebPage', 'All pages', '✅ Pass', 'Dates present'),
        ('BreadcrumbList', 'All pages', '✅ Pass', 'Standard'),
        ('Person', '/team/', '❌ MISSING', '26 professionals — highest E-E-A-T gap'),
        ('FinancialService', '/our-investments/', '❌ MISSING', 'Core service type not declared'),
        ('LocalBusiness', '/connect/', '❌ MISSING', 'Dallas office not structured'),
        ('NewsArticle', '/news/', '❌ MISSING', 'Press items have no Article schema'),
    ]
    story.append(make_table(
        ['Schema Type', 'Page', 'Status', 'Issue'],
        schema_rows,
        col_widths=[40*mm, 35*mm, 32*mm, 58*mm]
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 2: CONTENT
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('02', 'Content Quality & E-E-A-T',
        'YMYL Financial Services — Highest standards apply (2026 QRG)')

    story.append(score_badge('Content Quality Score', '41 / 100',
        color=BRAND_RED,
        note='YMYL classification: Financial Services. E-E-A-T: 52/100. Content depth: 28/100.'))
    story.append(SP(10))

    story.append(H2('E-E-A-T Score — 52/100'))
    eeat_rows = [
        ('Experience', '20%', '55/100', '11.0', 'Deal history implied but undocumented'),
        ('Expertise', '25%', '70/100', '17.5', 'Strong credentials — not leveraged in content'),
        ('Authoritativeness', '25%', '40/100', '10.0', 'Press exists; no bylined content'),
        ('Trustworthiness', '30%', '45/100', '13.5', 'Missing regulatory disclosures'),
        ('TOTAL', '100%', '—', '52/100', '—'),
    ]
    story.append(make_table(
        ['Dimension', 'Weight', 'Score', 'Weighted', 'Assessment'],
        eeat_rows,
        col_widths=[38*mm, 18*mm, 22*mm, 22*mm, 65*mm]
    ))
    story.append(SP(10))

    story.append(H2('Content Depth by Page'))
    depth_rows = [
        ('Homepage', '500w min', '~350w', '-150w', '❌ FAIL'),
        ('/our-approach/', '800w (service)', '~375w', '-425w', '❌ FAIL'),
        ('/team/', '600w (about)', '~6,750w', '+6,150w', '✅ PASS'),
        ('/our-investments/', '800w (service)', '~375w', '-425w', '❌ FAIL'),
        ('/connect/', '300w (contact)', '~450w', '+150w', '✅ PASS'),
        ('/giving-back/', '300w', '~135w', '-165w', '❌ FAIL'),
    ]
    story.append(make_table(
        ['Page', 'Min Required', 'Estimated', 'Gap', 'Pass?'],
        depth_rows,
        col_widths=[42*mm, 32*mm, 26*mm, 20*mm, 45*mm]
    ))
    story.append(SP(6))
    story.append(callout(
        'Pages passing word count minimums: 2 of 6 (33%). '
        'For a YMYL financial services firm, this is a critical ranking risk under 2026 QRG.',
        icon='!', color=BRAND_RED
    ))
    story.append(SP(10))

    story.append(H2('Keyword Coverage — 8/100'))
    kw_rows = [
        ('Private equity real estate Dallas', 'No', 'Critical'),
        ('Industrial real estate fund', 'Marginal — H2 only', 'Critical'),
        ('Sale-leaseback investment', 'No', 'Critical'),
        ('Net lease investment', 'No', 'Critical'),
        ('Dallas commercial real estate investment', 'No', 'Critical'),
        ('Industrial REIT', 'Marginal — fund names only', 'High'),
        ('Commercial real estate fund manager', 'No', 'High'),
    ]
    story.append(make_table(
        ['Target Keyword', 'Present?', 'Gap Level'],
        kw_rows,
        col_widths=[75*mm, 52*mm, 38*mm]
    ))
    story.append(SP(10))

    story.append(H2('AI Citation Readiness — 22/100'))
    story.append(P('<b>What is citable today:</b> Founded 2015, Dallas TX, six fund vehicles, JV partners (Related Companies, Crystal Asset Management, Sword Industrial Partners), $2.5B+ transaction volume (from team bios), Feb 2026 acquisition.'))
    story.append(P('<b>What is NOT citable (but should be):</b> AUM total, property count, IRR ranges, investment thesis in documented form, geographic acquisition criteria, minimum investment size, hold period.'))
    story.append(SP(6))
    story.append(callout(
        'When an investor asks an AI system "Tell me about MAG Capital Partners," the AI can only cite: '
        'founded 2015, Dallas, private equity + industrial real estate, 26-person team. It cannot synthesize an '
        'investment thesis because none is written. It cannot cite performance because none is disclosed.',
        icon='→', color=BRAND_ACCENT
    ))
    story.append(SP(10))

    story.append(H2('YMYL Compliance — 35/100'))
    ymyl_rows = [
        ('Investment risk disclosures', 'MISSING', 'Critical'),
        ('SEC/Regulatory registration disclosure', 'MISSING', 'Critical'),
        ('Named, credentialed content authors', 'MISSING', 'High'),
        ('Privacy policy', 'Present', 'Pass'),
        ('Physical address + contact info', 'Present', 'Pass'),
        ('Named leadership with credentials', 'Present (/team/)', 'Pass'),
        ('Accredited investor eligibility', 'MISSING', 'High'),
        ('Conflict of interest disclosures', 'MISSING', 'High'),
    ]
    story.append(make_table(
        ['Requirement', 'Status', 'Severity'],
        ymyl_rows,
        col_widths=[80*mm, 55*mm, 30*mm]
    ))
    story.append(SP(10))

    story.append(H2('Missing Content Pages'))
    missing_rows = [
        ('/investment-strategy/', 'Investment thesis in full', 'Critical'),
        ('/portfolio/', 'Deal track record + E-E-A-T', 'Critical'),
        ('/for-investors/', 'LP conversion landing page', 'Critical'),
        ('/for-operators/', 'Operating company seller persona', 'High'),
        ('/industrial-real-estate-insights/', 'Thought leadership + backlinks', 'High'),
        ('/dallas-industrial-market/', 'Geographic authority page', 'High'),
        ('/faq/', 'Featured snippets + AI citations', 'Medium'),
        ('/investments/industrial-fund-i/', 'Fund-specific queries', 'Medium'),
        ('/sale-leaseback-explained/', 'High-intent educational content', 'Medium'),
        ('/regulatory/', 'YMYL trust signal', 'Medium'),
    ]
    story.append(make_table(
        ['Missing Page', 'Purpose', 'Priority'],
        missing_rows,
        col_widths=[55*mm, 85*mm, 25*mm]
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 3: ON-PAGE SEO
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('03', 'On-Page SEO',
        'Title tags · Meta descriptions · H1–H3 structure · Internal linking')

    story.append(score_badge('On-Page SEO Score', '38 / 100',
        color=BRAND_RED,
        note='Primary failure: brand taglines as H1 on highest-traffic pages; keyword-free title tags'))
    story.append(SP(10))

    story.append(H2('Per-Page Scorecard'))
    onpage_rows = [
        ('Homepage', '4/10', '5/10', '1/10', '4/10', '5/10', '29/60', '48%'),
        ('/our-approach/', '3/10', '4/10', '3/10', '4/10', '4/10', '27/60', '45%'),
        ('/team/', '2/10', '4/10', '1/10', '5/10', '4/10', '26/60', '43%'),
        ('/our-investments/', '5/10', '6/10', '5/10', '6/10', '5/10', '36/60', '60%'),
        ('/news/', '5/10', '—', '5/10', '5/10', '5/10', '27/50', '54%'),
        ('/giving-back/', '5/10', '0/10 ❌', '5/10', '4/10', '3/10', '26/60', '43%'),
        ('/connect/', '4/10', '—', '4/10', '5/10', '5/10', '26/50', '52%'),
    ]
    story.append(make_table(
        ['Page', 'Title', 'Meta', 'H1', 'H2-H3', 'Links', 'Total', '%'],
        onpage_rows,
        col_widths=[37*mm, 17*mm, 17*mm, 14*mm, 18*mm, 17*mm, 20*mm, 15*mm]
    ))
    story.append(SP(10))

    story.append(H2('Recommended Title Tags'))
    title_rows = [
        ('/', 'MAG Capital Partners | Dallas, TX', 'Industrial Real Estate Investment Firm | MAG Capital Partners'),
        ('/team/', 'Forging the Path | MAG Capital Partners...', 'Leadership Team | MAG Capital Partners Dallas'),
        ('/our-approach/', 'Our Approach | MAG Capital Partners...', 'Industrial Net Lease Investment Strategy | MAGCP'),
        ('/our-investments/', 'Our Investments | MAG Capital Partners...', 'Investment Funds & Real Estate Portfolio | MAGCP'),
        ('/news/', 'Press | MAG Capital Partners | Dallas, TX', 'Press & News | MAG Capital Partners'),
        ('/giving-back/', 'Giving Back | MAG Capital Partners...', 'Community & Giving Back | MAG Capital Partners'),
        ('/connect/', 'Connect With Us | MAG Capital Partners...', 'Contact MAG Capital Partners | Dallas Investment Firm'),
    ]
    story.append(make_table(
        ['Page', 'Current Title', 'Recommended Title'],
        title_rows,
        col_widths=[25*mm, 65*mm, 75*mm]
    ))
    story.append(SP(10))

    story.append(H2('H1 Tag Fixes — Highest Impact Changes'))
    h1_rows = [
        ('Homepage', '"Finding Bold Routes"', 'Industrial Real Estate Investment Firm'),
        ('/team/', '"Forging the Path"', 'Our Leadership Team'),
        ('/our-approach/', '"Our Approach"', 'Our Investment Strategy'),
    ]
    story.append(make_table(
        ['Page', 'Current H1 (❌)', 'Recommended H1 (✅)'],
        h1_rows,
        col_widths=[30*mm, 65*mm, 70*mm]
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 4: SCHEMA
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('04', 'Schema / Structured Data',
        'Existing schema audit · Missing opportunities · Implementation priority')

    story.append(score_badge('Schema Score', '30 / 100',
        color=BRAND_RED,
        note='Yoast baseline present. Person schema for 26 team members is the largest single E-E-A-T gap.'))
    story.append(SP(10))

    story.append(H2('Existing Schema Audit'))
    schema_audit = [
        ('Organization', 'Sitewide', '⚠️ Partial', 'Missing: foundingDate, @id, structured address, email'),
        ('WebSite', 'Sitewide', '✅ Pass', 'SearchAction present'),
        ('WebPage', 'All pages', '✅ Pass', 'Dates present'),
        ('BreadcrumbList', 'All pages', '✅ Pass', 'Standard Yoast output'),
        ('Person', '/team/ (26 members)', '❌ MISSING', 'Highest E-E-A-T gap on site'),
        ('FinancialService', '/our-investments/', '❌ MISSING', 'Core service type not declared'),
        ('LocalBusiness', '/connect/', '❌ MISSING', 'Dallas office not structured'),
        ('NewsArticle', '/news/', '❌ MISSING', 'Press items have no article schema'),
        ('FAQPage', 'None', '❌ MISSING', 'High-value for /faq/ when created'),
    ]
    story.append(make_table(
        ['Type', 'Page', 'Status', 'Issues'],
        schema_audit,
        col_widths=[38*mm, 35*mm, 30*mm, 62*mm]
    ))
    story.append(SP(10))

    story.append(H2('Implementation Priority'))
    impl_rows = [
        ('Person schema (26 members)', '/team/', 'Critical', '3–4 hours', 'Highest E-E-A-T signal for YMYL financial firm'),
        ('Enhanced Organization', 'Homepage', 'High', '1 hour', 'Adds foundingDate, address @id, email'),
        ('LocalBusiness', '/connect/', 'High', '30 min', 'Dallas map pack + local search signals'),
        ('FinancialService', '/our-investments/', 'High', '1 hour', 'Entity recognition for investment queries'),
        ('FAQPage', 'New /faq/', 'Medium', '2 hours', 'AI Overview + featured snippet capture'),
        ('NewsArticle', '/news/ posts', 'Medium', '1 hour', 'Article freshness and indexing signals'),
    ]
    story.append(make_table(
        ['Schema Type', 'Page', 'Priority', 'Effort', 'Rationale'],
        impl_rows,
        col_widths=[38*mm, 30*mm, 22*mm, 20*mm, 55*mm]
    ))
    story.append(SP(6))
    story.append(callout(
        'Implementation: Install WPCode plugin (free) → Code Snippets → Add New → HTML/JavaScript → '
        'paste JSON-LD → target specific page URLs via Smart Conditional Logic. '
        'Full JSON-LD snippets are in the Schema Code Library (Section 13).',
        icon='→', color=BRAND_ACCENT
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 5: PERFORMANCE
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('05', 'Performance / Core Web Vitals',
        'Inferred from tech stack — verify with PageSpeed Insights or CrUX')

    story.append(score_badge('Performance Score', '52 / 100',
        color=BRAND_ORANGE,
        note='LCP and INP at risk due to Adobe Typekit + WooCommerce + no CDN'))
    story.append(SP(10))

    story.append(H2('Core Web Vitals Status'))
    cwv_detail = [
        ('LCP', '≤2.5s', '⚠️ ~2.8–3.8s est.', 'Medium', 'Adobe Typekit external font load; no CDN; WooCommerce'),
        ('INP', '≤200ms', '⚠️ ~200–350ms est.', 'Medium', 'wc-cart-fragments.js on all pages; GA4 Site Kit overhead'),
        ('CLS', '≤0.1', '⚠️ 0.05–0.18 est.', 'Medium', 'Font FOUT; sizes=auto without explicit dimensions'),
    ]
    story.append(make_table(
        ['Metric', 'Good', 'Expected', 'Confidence', 'Primary Driver'],
        cwv_detail,
        col_widths=[18*mm, 22*mm, 30*mm, 20*mm, 75*mm]
    ))
    story.append(SP(10))

    story.append(H2('Top Bottlenecks'))
    bottlenecks = [
        '<b>Adobe Typekit (external CSS/font):</b> Adds 400–1,200ms to LCP if not preconnected. '
        'Fix: add &lt;link rel="preconnect" href="https://use.typekit.net" crossorigin&gt; to &lt;head&gt;.',
        '<b>WooCommerce wc-cart-fragments.js:</b> Makes an AJAX call on every page load — even non-shop pages. '
        'Adds 50–150ms INP overhead. Fix: dequeue script on non-WooCommerce pages via functions.php.',
        '<b>Google Site Kit wrapper:</b> Adds JS overhead vs direct GA4 implementation. '
        'Replace with direct gtag.js for 20–60ms INP improvement.',
        '<b>No CDN identified:</b> All assets served from origin server. '
        'Cloudflare free tier eliminates this — DNS change only, 1–2 hours.',
        '<b>No page caching:</b> WordPress without caching produces 800ms–2s TTFB. '
        'WP Rocket or W3 Total Cache provides immediate improvement.',
    ]
    story += bullet_list(bottlenecks)
    story.append(SP(10))

    story.append(H2('Performance Fix Matrix'))
    perf_fixes = [
        ('Implement CDN (Cloudflare free)', 'Low', '✅ High -200–800ms', '—', '—'),
        ('Preconnect to Adobe Typekit', 'Low', '✅ High -200–600ms', '—', '⚠️ Medium'),
        ('Disable wc-cart-fragments non-shop', 'Low', '—', '✅ High -50–150ms', '—'),
        ('Replace Site Kit with direct GA4', 'Low', '—', '✅ Medium -20–60ms', '—'),
        ('Add explicit img width + height', 'Medium', '—', '—', '✅ High -0.02–0.08'),
        ('Preload LCP hero image', 'Low', '✅ High', '—', '—'),
        ('WP Rocket page caching', 'Medium', '✅ High', '✅ Medium', '—'),
    ]
    story.append(make_table(
        ['Fix', 'Effort', 'LCP', 'INP', 'CLS'],
        perf_fixes,
        col_widths=[62*mm, 18*mm, 35*mm, 30*mm, 20*mm]
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 6: IMAGES
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('06', 'Image Optimization',
        'Alt text · Format · Lazy loading · LCP hero · CDN delivery')

    story.append(score_badge('Image Score', '32 / 100',
        color=BRAND_RED,
        note='Critical: 26 team headshots have missing/minimal alt text — significant E-E-A-T loss'))
    story.append(SP(10))

    story.append(H2('Image Audit Summary'))
    img_rows = [
        ('Alt text — team headshots (26)', '❌ Critical', '2/20', 'Minimal/missing — add via media library'),
        ('Alt text — property photos', '❌ Critical', '0/10', 'No geographic or asset-class keywords'),
        ('Alt text — partner logos', '⚠️ High', '—', 'Inconsistent — legitimacy signal'),
        ('Alt text — decorative images', '⚠️ Medium', '—', 'Longhorn/flag should be alt=""'),
        ('WebP format', '✅ Pass', '12/20', 'Confirmed on site'),
        ('AVIF format', '❌ Missing', '0/10', '20–50% size savings available over WebP'),
        ('SVG for logos', '⚠️ Medium', '—', 'SVG exists but PNG in active use'),
        ('LCP hero: loading="eager"', '⚠️ Unknown', '—', 'Likely lazy-loaded globally — fix needed'),
        ('fetchpriority="high" on LCP', '❌ Missing', '3/10', 'WordPress does not add this automatically'),
        ('Width + height attributes', '⚠️ Partial', '5/10', 'WordPress 5.5+ adds via media library'),
        ('CDN delivery', '⚠️ Unknown', '5/10', 'Not confirmed — implement Cloudflare'),
    ]
    story.append(make_table(
        ['Check', 'Status', 'Score', 'Action'],
        img_rows,
        col_widths=[55*mm, 30*mm, 18*mm, 62*mm]
    ))
    story.append(SP(10))

    story.append(H2('Alt Text Standards'))
    alt_examples = [
        ('Team headshots (26)', '[Full Name], [Title] at MAG Capital Partners'),
        ('Industrial properties', 'Industrial net-leased [facility type] in [City, State] — MAG Capital Partners portfolio'),
        ('Decorative (longhorn, flag)', 'alt="" (explicitly empty string — correct)'),
        ('Partner logos', 'JP Morgan — institutional lending partner of MAG Capital Partners'),
        ('Group/team photos', 'MAG Capital Partners team at [event/location]'),
    ]
    story.append(make_table(
        ['Image Type', 'Recommended Alt Text Pattern'],
        alt_examples,
        col_widths=[45*mm, 120*mm]
    ))
    story.append(SP(10))

    story.append(H2('LCP Hero Image Fix'))
    story.append(code_block("""<!-- Hero image — DO NOT lazy-load the LCP element -->
<img src="hero.avif"
     alt="Industrial real estate investment — MAG Capital Partners Dallas, TX"
     width="1920" height="1080"
     loading="eager"
     fetchpriority="high"
     decoding="async">

<!-- All below-fold images — lazy load is correct -->
<img src="team-headshot.avif"
     alt="Dax T.S. Mitchell, Co-Founder at MAG Capital Partners"
     width="400" height="400"
     loading="lazy"
     sizes="(max-width: 768px) 100vw, 400px">"""))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 7: SITEMAP
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('07', 'Sitemap Analysis',
        'URL coverage · WooCommerce contamination · Post-sitemap fix')

    story.append(score_badge('Sitemap Score', '41 / 100',
        color=BRAND_RED,
        note='Post-sitemap empty + 4 utility pages indexed = critical crawlability failures'))
    story.append(SP(10))

    story.append(H2('URL Validation Table'))
    sitemap_rows = [
        ('/', 'YES — Keep', 'Homepage — critical'),
        ('/our-approach/', 'YES — Keep', 'Core business page'),
        ('/team/', 'YES — Keep', 'Core business page'),
        ('/our-investments/', 'YES — Keep', 'Core business page'),
        ('/news/', 'YES — Keep', 'Hub page — fix post-sitemap'),
        ('/connect/', 'YES — Keep', 'Contact page'),
        ('/giving-back/', 'YES — Keep', 'Fix meta description first'),
        ('/shop/', 'VERIFY', 'Keep if merchandise shop is intentional'),
        ('/haberdashery-shop/', 'VERIFY', 'Audit content depth'),
        ('/contact-us/', 'AUDIT', 'Check for /connect/ duplication'),
        ('/privacy-policy/', 'YES — Keep', 'Low crawl priority acceptable'),
        ('/checkout/', 'NO — Noindex + Remove', 'WooCommerce transactional'),
        ('/cart/', 'NO — Noindex + Remove', 'WooCommerce transactional'),
        ('/my-account/', 'NO — Noindex + Remove', 'WooCommerce user portal'),
        ('/form-confirmation/', 'NO — Noindex + Remove', 'Utility page — zero SEO value'),
    ]
    story.append(make_table(
        ['URL', 'Should Index?', 'Reason'],
        sitemap_rows,
        col_widths=[40*mm, 45*mm, 80*mm]
    ))
    story.append(SP(10))

    story.append(H2('Post-Sitemap Fix — Critical'))
    story.append(callout(
        'post-sitemap.xml is EMPTY. The /news/ page aggregates external press links but has no individual '
        'WordPress post pages. Fix path: (1) WordPress Admin → Posts → verify published status. '
        '(2) Yoast → Search Appearance → Content Types → Posts → Show in search results = Yes. '
        '(3) If using custom post type (e.g., press_release): enable in Yoast sitemap settings. '
        '(4) Recommended: create individual WordPress posts for each press mention as owned content.',
        icon='!', color=BRAND_RED
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 8: GEO
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('08', 'GEO — AI Search Readiness',
        'Google AI Overviews · ChatGPT · Perplexity · Bing Copilot')

    story.append(score_badge('GEO Readiness Score', '41 / 100',
        color=BRAND_RED,
        note='Weak band (30–49). Realistic ceiling: 72–78/100 with 8–12 weeks of focused work.'))
    story.append(SP(10))

    story.append(H2('GEO Score Breakdown'))
    geo_rows = [
        ('Citability', '25%', '52/100', '13.0', 'Facts buried in prose; no structured citation blocks'),
        ('Structural Readability', '20%', '38/100', '7.6', 'Principle-based headings obscure content from AI parsers'),
        ('Multi-Modal Content', '15%', '25/100', '3.8', 'Text-heavy; no videos, infographics, or visual data'),
        ('Authority & Brand Signals', '20%', '58/100', '11.6', 'Press coverage present; no Wikipedia, no Reddit'),
        ('Technical Accessibility', '20%', '27/100', '5.4', 'No llms.txt; SSR is a positive but insufficient alone'),
        ('TOTAL', '100%', '—', '41.4/100', '—'),
    ]
    story.append(make_table(
        ['Factor', 'Weight', 'Score', 'Weighted', 'Key Issue'],
        geo_rows,
        col_widths=[40*mm, 18*mm, 22*mm, 22*mm, 63*mm]
    ))
    story.append(SP(10))

    story.append(H2('Platform Breakdown'))
    platform_rows = [
        ('Google AI Overviews', '44/100', 'No answer-first passages; no confirmed top-10 rankings'),
        ('ChatGPT', '28/100', 'No Wikipedia entity — blocked from category-level citation'),
        ('Perplexity', '35/100', 'No Reddit presence; relies on press article indexing'),
        ('Bing Copilot', '46/100', 'Best near-term platform; WordPress SSR is a strong foundation'),
    ]
    story.append(make_table(
        ['Platform', 'Score', 'Key Gap'],
        platform_rows,
        col_widths=[42*mm, 22*mm, 101*mm]
    ))
    story.append(SP(10))

    story.append(H2('AI Crawler Access Status'))
    crawler_rows = [
        ('GPTBot (OpenAI)', '✅ Allowed', 'Not blocked in robots.txt'),
        ('OAI-SearchBot', '✅ Allowed', 'Not blocked'),
        ('ClaudeBot (Anthropic)', '✅ Allowed', 'Not blocked'),
        ('PerplexityBot', '✅ Allowed', 'Not blocked'),
        ('Google-Extended', '✅ Allowed', 'Not blocked'),
        ('CCBot (Common Crawl)', '✅ Allowed', 'Training crawler — optionally blockable'),
    ]
    story.append(make_table(
        ['Crawler', 'Status', 'Note'],
        crawler_rows,
        col_widths=[45*mm, 35*mm, 85*mm]
    ))
    story.append(SP(10))

    story.append(H2('Top 5 Highest-Impact GEO Changes'))
    geo_top5 = [
        '<b>#1 — Create /llms.txt (45 min, immediate):</b> Upload plain text file to site root with firm facts, preferred citation format, and AI crawler guidance. Immediately readable by all AI platforms. See full template in GEO-ANALYSIS.md.',
        '<b>#2 — Add 138-Word "About MAGCP" Fact Block to Homepage (30 min):</b> A self-contained 134–167 word passage with founding year, location, fund timeline, REIT eligibility, JV partners, and transaction volume. First AI-citable passage on the domain.',
        '<b>#3 — Restructure /our-investments/ as Fund Comparison Table (30 min):</b> Fund I/II/III dates + structure + JV partners are the most unique, citable facts on the domain. A table makes them AI-extractable in seconds vs. dense prose.',
        '<b>#4 — Wikipedia Stub for MAG Capital Partners (3–5 hr):</b> MAGCP meets notability standards ($2.5B+ transactions, Related Companies JV, 6+ press articles). A cited stub immediately elevates ChatGPT entity confidence (47.9% of ChatGPT citations reference Wikipedia-linked entities).',
        '<b>#5 — Person Schema for Key Principals (3–4 hr):</b> The /team/ page is already 7/10 citable. Adding Person JSON-LD for key principals converts bio prose into machine-readable entity data feeding directly into AI knowledge graphs.',
    ]
    story += bullet_list(geo_top5)
    story.append(SP(10))

    story.append(H2('Recommended Homepage Fact Block (138 words — AI Citation Ready)'))
    story.append(callout(
        'MAG Capital Partners (MAGCP) is a Dallas, Texas–based private equity firm founded in 2015. '
        'The firm specializes in acquiring and managing American industrial net-leased real estate — '
        'warehouses, distribution centers, and manufacturing facilities leased to single tenants under '
        'long-term net lease agreements. MAGCP also invests in operating companies alongside its real estate portfolio. '
        'The firm manages three institutional funds: Industrial Fund I (June 2022), Industrial Fund II '
        '(February 2023), and Industrial Fund III (Q1 2025). All funds are structured as REITs, making them '
        'eligible for investment through self-directed IRAs and retirement accounts. MAGCP\'s principals have '
        'collectively completed more than $2.5 billion in commercial real estate transactions across 50+ years '
        'of combined experience. Joint venture partners include Related Companies, Crystal Asset Management, '
        'and Sword Industrial Partners.',
        icon='→', color=BRAND_ACCENT
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 9: HREFLANG
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('09', 'Hreflang & International SEO',
        'Language signals · Geographic targeting · International expansion')

    story.append(score_badge('Hreflang Status', 'N/A', color=BRAND_GREEN,
        note='US-only, English-only site. No hreflang needed. No action required.'))
    story.append(SP(10))

    story.append(H2('Current Status'))
    story.append(P('MAG Capital Partners operates exclusively in the United States and serves an English-speaking audience. Hreflang tags are not needed and should NOT be added — incorrect implementation would create Google Search Console warnings.'))
    story.append(SP(6))

    story.append(H2('Correct US Geo Signals'))
    geo_sig_rows = [
        ('lang="en" on HTML element', '✅ Present', 'WordPress default — verify'),
        ('.com TLD', '✅ Correct', 'Appropriate for US-primary business'),
        ('US mailing address', '✅ Present', 'Dallas TX address on contact pages'),
        ('Phone number with area code', '✅ Present', '817-382-7954'),
        ('Schema LocalBusiness with US address', '❌ Missing', 'Add via SCHEMA-REPORT.md snippet'),
        ('Google Business Profile', '⚠️ Unknown', 'Claim and optimize for Dallas, TX office'),
        ('NAP consistency', '⚠️ Verify', 'Name/Address/Phone must match sitewide'),
    ]
    story.append(make_table(
        ['Signal', 'Status', 'Note'],
        geo_sig_rows,
        col_widths=[60*mm, 35*mm, 70*mm]
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 10: PROGRAMMATIC SEO
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('10', 'Programmatic SEO Assessment',
        'Content opportunities · Architecture · Quality gates')

    story.append(score_badge('Programmatic SEO Score', '22 / 100',
        color=BRAND_RED,
        note='Near-zero content infrastructure. High upside from 6 identified opportunity categories.'))
    story.append(SP(10))

    story.append(callout(
        'Important: Programmatic SEO for a private equity firm requires high-signal, low-volume pages. '
        'Bulk AI-generated content for YMYL/financial content creates compliance exposure and violates Google\'s '
        'helpful content standards. Every page must be individually substantive and legally reviewed.',
        icon='!', color=BRAND_ORANGE
    ))
    story.append(SP(8))

    story.append(H2('Validated Opportunities'))
    prog_rows = [
        ('Individual fund pages', '4–8', 'Low', 'High', 'Immediate'),
        ('Market/metro pages (Dallas, TX, Sun Belt)', '5–15', 'Medium', 'High', 'Month 1–2'),
        ('Educational resources (sale-leaseback, net lease)', '5–10', 'Low', 'Very High', 'Month 1–3'),
        ('Team profile pages (partners)', '5–8', 'Low', 'Medium-High', 'Month 2'),
        ('Press/acquisition announcement pages', '5–20/year', 'Low', 'Medium', 'Ongoing'),
        ('Industry vertical pages (operating companies)', '3–8', 'Low', 'Medium', 'Month 3'),
    ]
    story.append(make_table(
        ['Opportunity', 'Pages', 'Risk', 'SEO Upside', 'Priority'],
        prog_rows,
        col_widths=[65*mm, 20*mm, 20*mm, 25*mm, 35*mm]
    ))
    story.append(SP(10))

    story.append(H2('What NOT to Do'))
    dont_list = [
        'City-level location pages without actual portfolio presence in that market',
        'Auto-generated fund comparison pages vs competitors (legal + reputational risk)',
        'AI-generated bulk content for investment descriptions — YMYL requires expert human review',
        'Doorway pages that exist only to funnel traffic to contact form without providing value',
    ]
    story += bullet_list(dont_list)

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 11: STRATEGY
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('11', 'Strategic SEO Plan — 90 Days',
        'Phase-by-phase roadmap · KPI targets · Content architecture')

    story.append(H2('Phase 1 — Technical Hygiene (Week 1–2)'))
    story.append(P('<i>Eliminate issues that actively suppress rankings</i>'))
    phase1 = [
        ('Fix robots.txt', 'Dev', '15 min', 'Critical'),
        ('Noindex WooCommerce utility pages', 'Dev', '30 min', 'Critical'),
        ('Replace H1 on homepage + /team/', 'Content', '30 min', 'Critical'),
        ('Investigate + fix post-sitemap.xml', 'Dev', '1–4 hr', 'Critical'),
        ('Update all title tags', 'Content', '2 hr', 'High'),
        ('Add meta description to /giving-back/', 'Content', '15 min', 'High'),
        ('Expand all meta descriptions', 'Content', '3 hr', 'High'),
        ('Add alt text to all images', 'Content', '3–5 hr', 'High'),
        ('Disable wc-cart-fragments', 'Dev', '30 min', 'High'),
        ('Adobe Typekit preconnect', 'Dev', '30 min', 'High'),
        ('Implement Cloudflare CDN', 'Dev', '1–2 hr', 'High'),
        ('Install WP Rocket caching', 'Dev', '1–2 hr', 'High'),
    ]
    story.append(make_table(
        ['Task', 'Owner', 'Est. Time', 'Priority'],
        phase1,
        col_widths=[80*mm, 20*mm, 22*mm, 25*mm]
    ))
    story.append(SP(6))
    story.append(P('<b>Expected score after Phase 1: 53–56/100</b>'))
    story.append(SP(10))

    story.append(H2('Phase 2 — E-E-A-T & Schema (Week 2–4)'))
    story.append(P('<i>Build the structured data foundation YMYL financial sites require</i>'))
    phase2 = [
        ('Person schema for all 26 team members', 'Dev', '3–4 hr', 'Critical'),
        ('Enhanced Organization schema', 'Dev', '1 hr', 'High'),
        ('LocalBusiness schema on /connect/', 'Dev', '30 min', 'High'),
        ('FinancialService schema on /our-investments/', 'Dev', '1 hr', 'High'),
        ('Add regulatory disclaimers (with legal review)', 'Legal+Dev', '2+ hr', 'Critical'),
        ('Add 138-word "About MAGCP" fact block to homepage', 'Content', '30 min', 'High'),
        ('Create /llms.txt', 'Dev', '45 min', 'High'),
        ('Expand /our-approach/ to 800+ words', 'Content', '4–6 hr', 'High'),
        ('Expand /our-investments/ to 800+ words + fund table', 'Content', '3–4 hr', 'High'),
        ('Expand /giving-back/ to 400+ words', 'Content', '2–3 hr', 'Medium'),
        ('Resolve /contact-us/ vs /connect/ duplication', 'Dev', '1 hr', 'Medium'),
        ('Add security headers', 'Dev', '1–2 hr', 'Medium'),
    ]
    story.append(make_table(
        ['Task', 'Owner', 'Est. Time', 'Priority'],
        phase2,
        col_widths=[80*mm, 20*mm, 22*mm, 25*mm]
    ))
    story.append(SP(6))
    story.append(P('<b>Expected score after Phase 2: 60–64/100</b>'))
    story.append(SP(10))

    story.append(H2('Phase 3 — Content Authority (Week 4–12)'))
    story.append(P('<i>Build the topical depth that drives rankings and AI citations</i>'))
    phase3 = [
        ('/investment-strategy/ (1,200+ words)', 'Content', 'Week 4–5', 'Critical'),
        ('/for-investors/ (1,000+ words)', 'Content', 'Week 5', 'Critical'),
        ('/for-operators/ — sale-leaseback seller page (1,000+ words)', 'Content', 'Week 6', 'High'),
        ('/portfolio/ or /properties/ — deal track record', 'Content', 'Week 6', 'Critical'),
        ('/markets/dallas-fort-worth/ (800+ words)', 'Content', 'Week 7', 'High'),
        ('/resources/what-is-a-sale-leaseback/ (1,000+ words)', 'Content', 'Week 8', 'High'),
        ('/faq/ with FAQPage schema (600+ words)', 'Content+Dev', 'Week 9', 'Medium'),
        ('/insights/ hub + first quarterly commentary (700+ words)', 'Content', 'Week 10', 'Medium'),
        ('Wikipedia stub for MAG Capital Partners', 'Content', 'Month 2', 'High'),
        ('Individual press announcement pages', 'Content', 'Ongoing', 'Medium'),
    ]
    story.append(make_table(
        ['Task', 'Owner', 'Target', 'Priority'],
        phase3,
        col_widths=[80*mm, 20*mm, 25*mm, 22*mm]
    ))
    story.append(SP(6))
    story.append(P('<b>Expected score after Phase 3: 68–72/100</b>'))
    story.append(SP(10))

    story.append(H2('KPI Targets'))
    kpi_rows = [
        ('SEO Health Score', '44/100', '53/100', '70/100', '78/100'),
        ('Pages indexed', '15', '15', '25–30', '40–50'),
        ('Organic impressions/mo', 'Baseline', '+20%', '+100%', '+300%'),
        ('Organic clicks/mo', 'Baseline', '+15%', '+80%', '+250%'),
        ('Core Web Vitals LCP', 'Poor', 'Improving', '✅ Pass', 'Stable'),
        ('Keywords ranking top 20', '<5', '+10', '+40', '+80'),
        ('Backlinks from industry press', 'Baseline', '+3/mo', '+5/mo', '+8/mo'),
    ]
    story.append(make_table(
        ['Metric', 'Current', '30 Days', '90 Days', '180 Days'],
        kpi_rows,
        col_widths=[55*mm, 25*mm, 25*mm, 25*mm, 35*mm]
    ))

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 12: ACTION PLAN
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('12', 'Prioritized Action Plan',
        'Critical → High → Medium → Low')

    story.append(H2('Critical Actions — Fix Within 48 Hours'))
    story.append(SP(4))

    critical_actions = [
        ('C1', 'Noindex WooCommerce Utility Pages', 'Technical', '30 min',
         'Yoast → Advanced → noindex on /cart/, /checkout/, /my-account/, /form-confirmation/'),
        ('C2', 'Replace Brand Tagline H1 Tags', 'On-Page', '30 min',
         'Homepage → "Industrial Real Estate Investment Firm" | /team/ → "Our Leadership Team"'),
        ('C3', 'Fix Empty Post Sitemap', 'Technical', '1–4 hr',
         'Yoast → Search Appearance → Content Types → Posts = Yes. Investigate custom post type.'),
        ('C4', 'Fix robots.txt — Merge Duplicate Blocks', 'Technical', '15 min',
         'Merge two User-agent:* blocks into one. Remove Crawl-delay: 10.'),
        ('C5', 'Add Regulatory Disclosures to Investment Pages', 'YMYL', 'Legal + 2 hr',
         'Add SEC disclosure, risk caveat, and accredited investor language to all investment pages.'),
    ]
    for code, title, cat, effort, desc in critical_actions:
        story.append(action_card(code, title, cat, effort, desc, color=BRAND_RED))
        story.append(SP(4))

    story.append(SP(10))
    story.append(H2('High Priority Actions — Fix Within 1 Week'))
    story.append(SP(4))

    high_actions = [
        ('H1', 'Update All Title Tags with Primary Keywords', 'On-Page', '2 hr',
         'Front-load keywords in every title tag. See table in Section 03 for all recommended titles.'),
        ('H2', 'Write Meta Description for /giving-back/', 'On-Page', '15 min',
         '"MAG Capital Partners is committed to giving back — supporting veterans, community programs, and environmental initiatives."'),
        ('H3', 'Expand All Meta Descriptions to 150–160 Characters', 'On-Page', '3 hr',
         'All current meta descriptions are 30–40 chars too short. See Section 03 for all recommendations.'),
        ('H4', 'Add Alt Text to All Images', 'Images', '2–4 hr',
         'Team headshots: "[Full Name], [Title] at MAG Capital Partners". Properties: "[type] in [City, State] — MAGCP portfolio".'),
        ('H5', 'Disable WooCommerce Cart Fragments on Non-Shop Pages', 'Performance', '30 min',
         'Add PHP snippet to functions.php: wp_dequeue_script(wc-cart-fragments) on non-WooCommerce pages.'),
        ('H6', 'Add Adobe Typekit Preconnect Headers', 'Performance', '30 min',
         'Add &lt;link rel="preconnect" href="https://use.typekit.net" crossorigin&gt; to &lt;head&gt;.'),
        ('H7', 'Implement Cloudflare CDN (Free Tier)', 'Performance', '1–2 hr',
         'DNS change only. Enable caching rules. Expected LCP improvement: 200–800ms.'),
        ('H8', 'Add Person Schema for All 26 Team Members', 'Schema/E-E-A-T', '3–4 hr',
         'Install WPCode plugin. Add Person JSON-LD for each team member. See Schema Code Library (Section 13).'),
    ]
    for code, title, cat, effort, desc in high_actions:
        story.append(action_card(code, title, cat, effort, desc, color=BRAND_ORANGE))
        story.append(SP(4))

    story.append(PageBreak())
    story.append(H2('Medium Priority — Fix Within 1 Month'))
    story.append(SP(4))
    medium_actions = [
        'M1 — Create /llms.txt (45 min): AI crawler guidance file. See GEO-ANALYSIS.md for complete content.',
        'M2 — Add 138-word "About MAGCP" fact block to homepage (30 min): AI citation anchor.',
        'M3 — Expand /our-approach/ to 800+ words (4–6 hr): Investment process rewrite.',
        'M4 — Expand /our-investments/ to 800+ words + fund comparison table (3–4 hr).',
        'M5 — Add enhanced Organization schema to homepage (1 hr): See Section 13.',
        'M6 — Add LocalBusiness schema to /connect/ (30 min): Dallas geo signals.',
        'M7 — Install page caching plugin (WP Rocket, 1–2 hr): TTFB improvement.',
        'M8 — Add fetchpriority="high" to homepage hero image (30 min): LCP improvement.',
        'M9 — Resolve /contact-us/ vs /connect/ duplication (1 hr): 301 redirect or canonicalize.',
        'M10 — Add security headers via Cloudflare or .htaccess (1–2 hr).',
    ]
    story += bullet_list(medium_actions)
    story.append(SP(10))

    story.append(H2('Low Priority — Backlog'))
    low_actions = [
        'L1 — Expand /giving-back/ to 400+ words with impact stories',
        'L2 — Create individual fund pages (/investments/industrial-fund-i/ etc.)',
        'L3 — Replace logo PNG files with SVG equivalents',
        'L4 — Convert team headshots and property photos to AVIF format',
        'L5 — Restrict WordPress REST API user enumeration',
        'L6 — Load Calendly widget on user interaction (not page load)',
        'L7 — Create Wikipedia stub for MAG Capital Partners',
        'L8 — Create /team/[name]/ profile pages for 5 principals',
        'L9 — Create /resources/what-is-a-sale-leaseback/ (1,000+ words)',
        'L10 — Create /markets/dallas-fort-worth/ geographic authority page',
        'L11 — Launch quarterly market commentary (blog/insights section)',
        'L12 — Add FinancialService schema to /our-investments/',
        'L13 — Claim and optimize Crunchbase + PitchBook profiles',
        'L14 — Create Wikidata entity for MAGCP',
    ]
    story += bullet_list(low_actions, small=True)

    # ═══════════════════════════════════════════════════════════════════════════
    # SECTION 13: SCHEMA CODE LIBRARY
    # ═══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += section_header('13', 'Schema Code Library',
        'Ready-to-use JSON-LD — paste into WPCode plugin or Yoast custom schema')

    story.append(H2('3a — Organization Schema (Homepage)'))
    story.append(code_block("""{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://magcp.com/#organization",
  "name": "MAG Capital Partners",
  "alternateName": "MAGCP",
  "url": "https://magcp.com",
  "foundingDate": "2015",
  "description": "Dallas-based private investment firm specializing in industrial net-leased real estate acquisitions and operating company investments.",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "4020 Maple Avenue, Suite 525",
    "addressLocality": "Dallas",
    "addressRegion": "TX",
    "postalCode": "75219",
    "addressCountry": "US"
  },
  "telephone": "+1-817-382-7954",
  "email": "contact@magcp.com",
  "sameAs": [
    "https://www.linkedin.com/company/mag-capital-partners",
    "https://twitter.com/magcapitalpartners",
    "https://www.youtube.com/@magcapitalpartners",
    "https://www.instagram.com/magcapitalpartners",
    "https://www.facebook.com/magcapitalpartners"
  ]
}"""))
    story.append(SP(8))

    story.append(H2('3b — Person Schema (Dax T.S. Mitchell)'))
    story.append(code_block("""{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://magcp.com/team/#dax-mitchell",
  "name": "Dax T.S. Mitchell",
  "jobTitle": "Co-Founder & Principal",
  "description": "Co-Founder of MAG Capital Partners with 25 years of commercial real estate experience.",
  "worksFor": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  },
  "sameAs": ["https://www.linkedin.com/in/dax-mitchell"]
}"""))
    story.append(SP(8))

    story.append(H2('3c — FinancialService Schema (/our-investments/)'))
    story.append(code_block("""{
  "@context": "https://schema.org",
  "@type": "FinancialService",
  "name": "MAG Capital Partners — Industrial Real Estate Investment Services",
  "url": "https://magcp.com/our-investments/",
  "description": "Private investment services: industrial real estate acquisitions, sale-leaseback transactions, and alternative investment fund management for accredited investors.",
  "provider": {"@type": "Organization", "@id": "https://magcp.com/#organization"},
  "areaServed": {"@type": "Country", "name": "United States"},
  "serviceType": ["Industrial Real Estate Acquisitions", "Sale-Leaseback", "REIT Fund Management"]
}"""))
    story.append(SP(8))

    story.append(H2('3d — LocalBusiness Schema (/connect/)'))
    story.append(code_block("""{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "MAG Capital Partners",
  "url": "https://magcp.com/connect/",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "4020 Maple Avenue, Suite 525",
    "addressLocality": "Dallas",
    "addressRegion": "TX",
    "postalCode": "75219",
    "addressCountry": "US"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 32.8237,
    "longitude": -96.8177
  },
  "telephone": "+1-817-382-7954",
  "email": "contact@magcp.com"
}"""))
    story.append(SP(8))

    story.append(H2('3e — FAQPage Schema (for new /faq/ page)'))
    story.append(code_block("""{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What does MAG Capital Partners invest in?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "MAG Capital Partners invests in American industrial net-leased real estate — warehouses, distribution centers, and manufacturing facilities — leased under long-term net lease agreements. The firm also invests in operating companies."
      }
    },
    {
      "@type": "Question",
      "name": "Can I invest through a self-directed IRA?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. MAG Capital Partners structures its funds as REITs, making them eligible for investment through self-directed IRAs, solo 401(k)s, and other retirement accounts. Consult a financial advisor for eligibility."
      }
    }
  ]
}"""))

    # ─── FINAL PAGE ───────────────────────────────────────────────────────────
    story.append(PageBreak())
    story += section_header('', 'Report Complete', 'MAG Capital Partners — Full SEO Audit 2026')
    story.append(SP(12))

    final_data = [
        ['Overall SEO Score', '44 / 100'],
        ['90-Day Target', '68–72 / 100'],
        ['Critical Actions', '5 items'],
        ['High Priority Actions', '8 items'],
        ['Medium Priority Actions', '10 items'],
        ['Missing Content Pages', '10+ pages identified'],
        ['Audit Date', '2026-03-02'],
        ['Domain Audited', 'magcp.com'],
    ]
    t = Table(final_data, colWidths=[60*mm, CONTENT_W - 60*mm])
    t.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 10),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [WHITE, BRAND_LGREY]),
        ('GRID', (0,0), (-1,-1), 0.3, BRAND_BORDER),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TEXTCOLOR', (1,0), (1,0), BRAND_RED),
        ('TEXTCOLOR', (1,1), (1,1), BRAND_GREEN),
        ('FONTNAME', (1,0), (1,0), 'Helvetica-Bold'),
        ('FONTNAME', (1,1), (1,1), 'Helvetica-Bold'),
    ]))
    story.append(t)

    # ─── BUILD ────────────────────────────────────────────────────────────────
    page_tmpl = PageDraw()
    doc.build(story, onFirstPage=cover_page, onLaterPages=page_tmpl.onPage)
    print(f'\n✓ PDF generated: {output_path}')
    print(f'  Site: magcp.com — MAG Capital Partners')
    print(f'  Score: 44/100 — 90-day target: 68–72/100')

if __name__ == '__main__':
    out = 'magcp-seo-audit-2026.pdf'
    build_pdf(out)
