# MAG Capital Partners — Full SEO Audit Report
**URL:** https://www.magcp.com
**Audited:** 2026-03-02
**Business Type:** Private Investment Firm — Industrial Real Estate & Operating Companies (B2B)
**Framework:** WordPress + Yoast SEO + WooCommerce
**Location:** Dallas, Texas

---

## Executive Summary

### SEO Health Score: 44/100 ⚠️

| Category | Weight | Raw Score | Weighted |
|----------|--------|-----------|---------|
| Technical SEO | 25% | 58/100 | 14.5 |
| Content Quality | 25% | 41/100 | 10.3 |
| On-Page SEO | 20% | 38/100 | 7.6 |
| Schema / Structured Data | 10% | 30/100 | 3.0 |
| Performance (CWV) | 10% | 52/100 | 5.2 |
| Images | 5% | 32/100 | 1.6 |
| AI Search Readiness (GEO) | 5% | 41/100 | 2.1 |
| **TOTAL** | **100%** | — | **44.3/100** |

### Top 5 Critical Issues
1. **Homepage H1 is a brand tagline, not a keyword** — "Finding Bold Routes" has zero search intent; /team/ uses "Forging the Path" — same pattern
2. **Core business pages severely thin** — /our-approach/ (~375 words), /our-investments/ (~375 words), /giving-back/ (~135 words) fail YMYL financial content minimums
3. **Post sitemap completely empty** — no press/news posts indexed; no original authored content exists on the domain
4. **WooCommerce utility pages indexed** — /cart/, /checkout/, /my-account/, /form-confirmation/ waste crawl budget and dilute topical signals
5. **No Person schema for 26 team members** — the firm's strongest E-E-A-T asset has zero structured data support

### Top 5 Quick Wins
1. Replace H1 on homepage: "Industrial Real Estate Investment Firm | Dallas, TX" (30 min)
2. Noindex /cart/, /checkout/, /my-account/, /form-confirmation/ via Yoast (30 min)
3. Add meta description to /giving-back/ (15 min)
4. Create /llms.txt with firm facts for AI crawler guidance (45 min)
5. Add descriptive alt text to all 26 team headshots via WordPress media library (2 hr)

---

## Site Overview

| Property | Value |
|----------|-------|
| Domain | magcp.com |
| Company | MAG Capital Partners (MAGCP) |
| Headquarters | 4020 Maple Avenue, Suite 525, Dallas, TX 75219 |
| Phone | 817-382-7954 |
| Email | contact@magcp.com |
| Founded | 2015 |
| Co-Founders | Dax T.S. Mitchell & Andrew Gi |
| Team Size | 26 named professionals |
| CMS | WordPress + Yoast SEO |
| E-Commerce | WooCommerce (Haberdashery/merchandise shop) |
| Analytics | Google Analytics 4 + Google Site Kit |
| Fonts | Adobe Typekit |
| Forms | Gravity Forms |
| Total Pages Indexed | 15 (page-sitemap) + 0 (post-sitemap — empty) |
| Social | Twitter, YouTube, LinkedIn, Instagram, Facebook |
| Business Focus | Industrial net-leased real estate + operating company acquisitions |
| Active Funds | Industrial Fund I (June 2022), Fund II (Feb 2023), Fund III (Q1 2025) + REIT structures |
| JV Partners | Related Companies, Crystal Asset Management, Sword Industrial Partners |

---

## Pages Crawled

| URL | Status | Type | Word Count | Audit Note |
|-----|--------|------|-----------|------------|
| / | 200 | Homepage | ~350w | Critical — thin, keyword-free H1 |
| /our-approach/ | 200 | Strategy/About | ~375w | Critical — below YMYL minimum |
| /team/ | 200 | Team | ~6,750w | Strong — 26 bios, but no Person schema |
| /our-investments/ | 200 | Portfolio | ~375w | Critical — thin for service page |
| /news/ | 200 | Press Hub | N/A | No individual post pages indexed |
| /connect/ | 200 | Contact | ~450w | Adequate — check vs /contact-us/ |
| /giving-back/ | 200 | CSR | ~135w | Critical — no meta desc, thin |
| /shop/ | 200 | E-Commerce | — | Keep if intentional |
| /haberdashery-shop/ | 200 | E-Commerce | — | Verify necessity on this domain |
| /contact-us/ | 200 | Contact (duplicate?) | — | Audit vs /connect/ |
| /cart/ | 200 | WooCommerce | — | NOINDEX — remove from sitemap |
| /checkout/ | 200 | WooCommerce | — | NOINDEX — remove from sitemap |
| /my-account/ | 200 | WooCommerce | — | NOINDEX — remove from sitemap |
| /form-confirmation/ | 200 | Utility | — | NOINDEX — remove from sitemap |
| /privacy-policy/ | 200 | Legal | — | Keep |

**Post-sitemap:** EMPTY — press articles at /news/ aggregate external links only; no individual post URLs indexed.

---

## 1. Technical SEO — 58/100

### 1.1 Crawlability — 58/100

| Check | Status | Notes |
|-------|--------|-------|
| robots.txt exists | ✅ | Present |
| Sitemap declared in robots.txt | ✅ | `Sitemap: https://magcp.com/sitemap_index.xml` |
| Duplicate User-agent blocks | ❌ | Two `User-agent: *` blocks (manual + Yoast) — RFC 9309 violation |
| Crawl-delay: 10 | ⚠️ | Excessive for 15-page site; Bingbot honors this |
| Post-sitemap.xml | ❌ | EMPTY — 0 URLs |
| WooCommerce pages in sitemap | ⚠️ | /cart/, /checkout/, /my-account/ should not be indexed |
| Sitemap index structure | ✅ | 4 sub-sitemaps properly referenced |

**Fix — robots.txt replacement:**
```
User-agent: *
Disallow: /wp-content/uploads/wc-logs/
Disallow: /wp-content/uploads/woocommerce_transient_files/
Disallow: /wp-content/uploads/woocommerce_uploads/
Disallow: /wp-admin/
Disallow: /?s=
Disallow: /page/*/?s=
Disallow: /search/
Disallow: /wp-json/
Disallow: /?rest_route=
Disallow: /checkout/
Disallow: /cart/
Disallow: /my-account/
Disallow: /form-confirmation/
Allow: /wp-admin/admin-ajax.php

Sitemap: https://magcp.com/sitemap_index.xml
```

### 1.2 Indexability — 52/100

| Check | Status | Notes |
|-------|--------|-------|
| WooCommerce utility pages indexed | ❌ | /cart/, /checkout/, /my-account/, /form-confirmation/ |
| Post-sitemap empty | ❌ | News content not individually indexable |
| /giving-back/ missing meta description | ❌ | Auto-generated snippet from thin content |
| Thin content on core pages | ⚠️ | YMYL threshold failures |
| /contact-us/ + /connect/ duplication | ⚠️ | Two contact pages — possible duplicate content |
| Canonical tags | ✅ | Yoast auto-handles |
| No critical noindex on important pages | ✅ | Core pages indexable |

**Fix:** Yoast per-page → Advanced → noindex for /cart/, /checkout/, /my-account/, /form-confirmation/

### 1.3 Security — 70/100

| Check | Status | Notes |
|-------|--------|-------|
| HTTPS | ✅ | SSL active |
| HTTP→HTTPS redirects | ✅ (assumed) | Standard setup |
| WooCommerce directories blocked | ✅ | /woocommerce_uploads/ disallowed |
| Content-Security-Policy | ⚠️ | Likely absent on standard WordPress |
| X-Frame-Options | ⚠️ | Likely absent |
| X-Content-Type-Options | ⚠️ | May be absent |
| HSTS | ⚠️ | May be absent |
| REST API user enumeration | ⚠️ | /wp-json/wp/v2/users exposes usernames |
| Adobe Typekit third-party data | ⚠️ | Visitor IPs sent to Adobe — GDPR/CCPA risk |

### 1.4 URL Structure — 72/100

| Check | Status | Notes |
|-------|--------|-------|
| Clean permalinks | ✅ | No ?p=123 patterns |
| Logical hierarchy | ✅ | Root-level appropriate for small site |
| WooCommerce URL bloat | ⚠️ | Non-core to investment business |
| No parameter pollution | ✅ | Yoast handling canonicalization |

### 1.5 Mobile — 78/100

| Check | Status | Notes |
|-------|--------|-------|
| Responsive theme | ✅ (assumed) | Modern WordPress |
| Lazy loading | ✅ | `loading="lazy"` confirmed |
| WebP format | ✅ | Confirmed |
| `sizes=auto` | ✅ | Chrome 121+ compatible |
| Adobe Typekit on mobile | ⚠️ | External font = render-blocking risk on slow connections |
| `font-display: swap` | ⚠️ | Unknown — if absent, invisible text on load |

### 1.6 Core Web Vitals — 48/100

| Metric | Good Threshold | Expected Status | Confidence | Primary Driver |
|--------|---------------|-----------------|------------|---------------|
| LCP | ≤2.5s | ⚠️ Needs Improvement (~2.8–3.8s) | Medium | Adobe Typekit + no CDN + WooCommerce JS |
| INP | ≤200ms | ⚠️ Needs Improvement (~200–350ms) | Medium | WooCommerce cart fragments + GA4 Site Kit |
| CLS | ≤0.1 | ⚠️ At Risk (0.05–0.18) | Medium | Font FOUT + sizes=auto gaps + img dimensions |

**Top fixes (by impact/effort):**

| Fix | LCP | INP | CLS | Effort |
|-----|-----|-----|-----|--------|
| Implement Cloudflare CDN (free) | ✅ High | — | — | Low |
| Preconnect to Adobe Typekit | ✅ High | — | ✅ Medium | Low |
| Disable wc-cart-fragments on non-shop pages | — | ✅ High | — | Low |
| Replace Site Kit with direct GA4 | — | ✅ Medium | — | Low |
| Add explicit width/height to all images | — | — | ✅ High | Medium |
| Preload LCP hero image | ✅ High | — | — | Low |
| Install page caching (WP Rocket) | ✅ High | ✅ Medium | — | Medium |

### 1.7 Structured Data — 63/100

| Type | Pages | Status | Action |
|------|-------|--------|--------|
| Organization | Sitewide | ⚠️ Partial | Add foundingDate, email, @id anchor, structured address |
| WebSite | Sitewide | ✅ Pass | Verify SearchAction URL pattern |
| WebPage | All | ✅ Pass | — |
| BreadcrumbList | All | ✅ Pass | — |
| Person | /team/ | ❌ Missing | All 26 team members — highest priority |
| FinancialService | /our-investments/ | ❌ Missing | Describe fund services |
| LocalBusiness | /connect/ | ❌ Missing | Dallas office address + geo coordinates |
| NewsArticle | /news/ | ❌ Missing | Add to individual press items |

### 1.8 JavaScript — 65/100

| Check | Status | Notes |
|-------|--------|-------|
| Server-side rendering | ✅ | WordPress SSR — all content in initial HTML |
| wc-cart-fragments global load | ❌ | AJAX on every page — fix with PHP snippet |
| Adobe Typekit JS loader | ⚠️ | Potential render-blocking |
| Gravity Forms | ✅ | Lazy init confirmed |
| GA4 via Site Kit | ⚠️ | Extra overhead vs direct gtag.js |
| Calendly embed on /connect/ | ⚠️ | Third-party JS/iframe — load on interaction |
| SPA/CSR detected | ✅ | None — WordPress traditional rendering |

---

## 2. Content Quality & E-E-A-T — 41/100

**YMYL Classification:** Financial Services — Highest standards apply.

### 2.1 E-E-A-T Score — 52/100

| Dimension | Weight | Score | Weighted | Assessment |
|-----------|--------|-------|----------|------------|
| Experience | 20% | 55/100 | 11.0 | Deal history implied but undocumented |
| Expertise | 25% | 70/100 | 17.5 | Strong team credentials — not leveraged in content |
| Authoritativeness | 25% | 40/100 | 10.0 | Press coverage exists; no bylined content or earned citations |
| Trustworthiness | 30% | 45/100 | 13.5 | Missing regulatory disclosures; no meta desc on /giving-back/ |
| **Total** | 100% | — | **52/100** | |

### 2.2 Content Depth — 28/100

| Page | Standard | Estimated | Gap | Pass? |
|------|---------|-----------|-----|-------|
| Homepage | 500w | ~350w | -150w | ❌ FAIL |
| /our-approach/ | 800w (service) | ~375w | -425w | ❌ FAIL |
| /team/ | 600w (about) | ~6,750w | +6,150w | ✅ PASS |
| /our-investments/ | 800w (service) | ~375w | -425w | ❌ FAIL |
| /connect/ | 300w | ~450w | — | ✅ PASS |
| /giving-back/ | 300w | ~135w | -165w | ❌ FAIL |

**Pages passing: 2 of 6 (33%)**

**The MAGCP Paradox:** 26 credentialed professionals (CCIM, MAI, CPA, CFA) with 50+ years combined experience have produced approximately 2,200 words of substantive content across six service pages. The expertise exists in the humans — not in the content.

### 2.3 Keyword Coverage — 8/100

| Target Keyword | Present? | Gap Level |
|----------------|----------|-----------|
| Private equity real estate Dallas | No | Critical |
| Industrial real estate fund | Marginal | Critical |
| Sale-leaseback investment | No | Critical |
| Net lease investment | No | Critical |
| Dallas commercial real estate investment | No | Critical |
| Industrial REIT | Marginal | High |
| Commercial real estate fund manager | No | High |

### 2.4 AI Citation Readiness — 22/100

**Citable today:** Founded 2015, Dallas TX, six fund vehicles, JV partners (Related Companies, Crystal Asset Management, Sword Industrial Partners), $2.5B+ transaction volume (from team bios), Feb 2026 acquisition (press).

**Not citable (should be):** AUM, property count, IRR ranges, investment thesis in documented form, geographic acquisition criteria, minimum investment size.

### 2.5 YMYL Compliance — 35/100

| Requirement | Status | Severity |
|-------------|--------|----------|
| Investment risk disclosures | MISSING | Critical |
| Regulatory registration disclosure | MISSING | Critical |
| Named, credentialed content authors | MISSING | High |
| Privacy policy | Present | Pass |
| Physical address + contact | Present | Pass |
| Named leadership with credentials | Present (/team/) | Pass |
| Accredited investor eligibility | MISSING | High |
| Conflict of interest disclosures | MISSING | High |

### 2.6 Missing Content Pages

| Missing Page | Business Purpose | SEO Purpose | Priority |
|-------------|-----------------|-------------|----------|
| /investment-strategy/ | Investment thesis in full | Primary keyword page | Critical |
| /portfolio/ | Deal track record | E-E-A-T + credibility | Critical |
| /for-investors/ | LP conversion | Accredited investor queries | Critical |
| /for-operators/ | Operating company sellers | Separate buyer persona | High |
| /industrial-real-estate-insights/ | Thought leadership | Topical authority + backlinks | High |
| /dallas-industrial-market/ | Geographic authority | Local + national search | High |
| /faq/ | Investor Q&A | Featured snippets + AI citations | Medium |
| /investments/industrial-fund-i/ | Fund-specific info | Fund-specific queries | Medium |
| /sale-leaseback-explained/ | Seller education | High-intent educational queries | Medium |
| /regulatory/ | Compliance transparency | YMYL trust signal | Medium |

---

## 3. On-Page SEO — 38/100

### 3.1 Per-Page Scorecard

| Page | Title | Meta | H1 | H2-H3 | Links | URL | Total | % |
|------|-------|------|----|-------|-------|-----|-------|---|
| Homepage | 4/10 | 5/10 | 1/10 | 4/10 | 5/10 | 10/10 | 29/60 | 48% |
| /our-approach/ | 3/10 | 4/10 | 3/10 | 4/10 | 4/10 | 9/10 | 27/60 | 45% |
| /team/ | 2/10 | 4/10 | 1/10 | 5/10 | 4/10 | 10/10 | 26/60 | 43% |
| /our-investments/ | 5/10 | 6/10 | 5/10 | 6/10 | 5/10 | 9/10 | 36/60 | 60% |
| /news/ | 5/10 | —/10 | 5/10 | 5/10 | 5/10 | 7/10 | 27/50 | 54% |
| /giving-back/ | 5/10 | 0/10 | 5/10 | 4/10 | 3/10 | 9/10 | 26/60 | 43% |
| /connect/ | 4/10 | —/10 | 4/10 | 5/10 | 5/10 | 8/10 | 26/50 | 52% |

### 3.2 Title Tag Recommendations

| Page | Current | Recommended (≤65 chars) |
|------|---------|------------------------|
| / | MAG Capital Partners \| Dallas, TX | Industrial Real Estate Investment Firm \| MAG Capital Partners |
| /team/ | Forging the Path \| MAG Capital Partners \| Dallas, TX | Leadership Team \| MAG Capital Partners Dallas |
| /our-approach/ | Our Approach \| MAG Capital Partners \| Dallas, TX | Industrial Net Lease Investment Strategy \| MAGCP |
| /our-investments/ | Our Investments \| MAG Capital Partners \| Dallas, TX | Investment Funds & Real Estate Portfolio \| MAGCP |
| /news/ | Press \| MAG Capital Partners \| Dallas, TX | Press & News \| MAG Capital Partners |
| /giving-back/ | Giving Back \| MAG Capital Partners \| Dallas, TX | Community & Giving Back \| MAG Capital Partners |
| /connect/ | Connect With Us \| MAG Capital Partners \| Dallas, TX | Contact MAG Capital Partners \| Dallas Investment Firm |

### 3.3 H1 Tag Fixes (Highest Impact Single Changes)

| Page | Current H1 | Recommended H1 |
|------|-----------|----------------|
| Homepage | "Finding Bold Routes" | "Industrial Real Estate Investment Firm" |
| /team/ | "Forging the Path" | "Our Leadership Team" |
| /our-approach/ | "Our Approach" | "Our Investment Strategy" |

---

## 4. Schema / Structured Data — 30/100

### 4.1 Existing Schema Audit

| Type | Page | Status | Issues |
|------|------|--------|--------|
| Organization | Sitewide | ⚠️ Partial | Missing: foundingDate, @id, structured PostalAddress, email |
| WebSite | Sitewide | ✅ Pass | SearchAction present |
| WebPage | All | ✅ Pass | Dates present |
| BreadcrumbList | All | ✅ Pass | Standard |
| Person | /team/ | ❌ MISSING | 26 team members — zero Person schema |
| FinancialService | /our-investments/ | ❌ MISSING | Core service not declared |
| LocalBusiness | /connect/ | ❌ MISSING | Dallas office not structured |
| NewsArticle | /news/ | ❌ MISSING | Press items need article schema |

### 4.2 Implementation Priority

1. Person schema for all 26 team members (highest E-E-A-T impact)
2. Enhanced Organization schema with @id, foundingDate, address
3. LocalBusiness on /connect/ (local search signals)
4. FinancialService on /our-investments/ (entity recognition)
5. NewsArticle on individual press posts (if created)

**See SCHEMA-REPORT.md for all ready-to-use JSON-LD snippets.**

---

## 5. Performance / Core Web Vitals — 52/100

*(Inferred from tech stack — verify with PageSpeed Insights or CrUX)*

| Metric | Threshold | Expected | Driver |
|--------|-----------|---------|--------|
| LCP | ≤2.5s | ⚠️ ~2.8–3.8s | Adobe Typekit + no CDN + WooCommerce |
| INP | ≤200ms | ⚠️ ~200–350ms | WooCommerce cart fragments + GA4 |
| CLS | ≤0.1 | ⚠️ 0.05–0.18 | Font swap + missing image dimensions |

See ACTION-PLAN.md for all performance fixes.

---

## 6. Image Optimization — 32/100

| Check | Status | Notes |
|-------|--------|-------|
| Alt text — team headshots (26) | ❌ | Minimal/missing — critical E-E-A-T gap |
| Alt text — property photos | ❌ | No geographic/asset keywords |
| Alt text — partner logos | ⚠️ | Inconsistent |
| Alt text — decorative images | ⚠️ | Should be `alt=""` |
| WebP format | ✅ | Confirmed |
| AVIF format | ❌ | Not deployed — 20-50% size savings available |
| SVG logos | ⚠️ | SVG exists but PNG in active use |
| LCP hero: loading="eager" | ⚠️ | Unknown — likely lazy-loaded globally |
| fetchpriority="high" | ❌ | Likely missing |
| Explicit width/height attributes | ⚠️ | WordPress 5.5+ adds via media library |
| CDN delivery | ⚠️ | Not confirmed |

---

## 7. Sitemap Analysis — 41/100

| URL | Index? | Action |
|-----|--------|--------|
| / | ✅ YES | Keep |
| /our-approach/ | ✅ YES | Keep |
| /team/ | ✅ YES | Keep |
| /our-investments/ | ✅ YES | Keep |
| /news/ | ✅ YES | Keep |
| /connect/ | ✅ YES | Keep |
| /giving-back/ | ✅ YES | Keep + fix meta desc |
| /shop/ | VERIFY | Keep if intentional |
| /haberdashery-shop/ | VERIFY | Audit content depth |
| /privacy-policy/ | ✅ KEEP | Low priority |
| /contact-us/ | ⚠️ AUDIT | Check for /connect/ duplication |
| /checkout/ | ❌ NO | Noindex + remove from sitemap |
| /cart/ | ❌ NO | Noindex + remove from sitemap |
| /my-account/ | ❌ NO | Noindex + remove from sitemap |
| /form-confirmation/ | ❌ NO | Noindex + remove from sitemap |

**Post-sitemap.xml is empty.** Fix path:
1. WordPress Admin → Posts → verify published status
2. Yoast → Search Appearance → Content Types → Posts → Show in search results: Yes
3. If using custom post type for press: enable in Yoast sitemap settings

---

## 8. GEO — AI Search Readiness — 41/100

| Factor | Score | Weight | Weighted |
|--------|-------|--------|---------|
| Citability | 52/100 | 25% | 13.0 |
| Structural Readability | 38/100 | 20% | 7.6 |
| Multi-Modal Content | 25/100 | 15% | 3.8 |
| Authority & Brand Signals | 58/100 | 20% | 11.6 |
| Technical Accessibility | 27/100 | 20% | 5.4 |
| **Total** | | 100% | **41.4/100** |

| Platform | Score | Key Gap |
|----------|-------|---------|
| Google AI Overviews | 44/100 | No answer-first passages; no confirmed top-10 rankings |
| ChatGPT | 28/100 | No Wikipedia entity — blocked from category citations |
| Perplexity | 35/100 | No Reddit presence; relies on press article indexing |
| Bing Copilot | 46/100 | Best near-term; WordPress SSR is a strong foundation |

**AI Crawler Status:** All major AI crawlers allowed (GPTBot, ClaudeBot, PerplexityBot, Google-Extended).

**llms.txt:** NOT DEPLOYED — high priority 45-minute fix.

**See GEO-ANALYSIS.md for complete 10-section GEO report with passage rewrites, llms.txt template, Wikipedia strategy, and platform-specific optimizations.**

---

## Summary Score Table

| Category | Score | Grade |
|----------|-------|-------|
| Technical SEO | 58/100 | D+ |
| Content Quality / E-E-A-T | 41/100 | F |
| On-Page SEO | 38/100 | F |
| Schema / Structured Data | 30/100 | F |
| Performance (CWV) | 52/100 | D+ |
| Images | 32/100 | F |
| AI Search / GEO | 41/100 | F |
| **Overall SEO Health Score** | **44/100** | **F** |

**Realistic 90-Day Target: 68–72/100**

The gap between MAGCP's actual firm credentials (26-person expert team, $2.5B+ transactions, institutional JV partners, 3 active funds) and their current organic search visibility is one of the largest seen for a firm of this profile. The good news: virtually every issue is fixable with content production, basic technical hygiene, and structured data implementation — no redesign required.
