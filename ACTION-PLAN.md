# MAG Capital Partners — SEO Action Plan
**Domain:** magcp.com | **Generated:** 2026-03-02
**Current Score:** 44/100 | **90-Day Target:** 68–72/100

---

## 🔴 CRITICAL — Fix Within 48 Hours

### C1 — Noindex WooCommerce Utility Pages
**Category:** Technical | **Effort:** 30 min | **Score Impact:** +3pts

Four non-SEO pages in sitemap waste crawl budget and create thin content signals.

**Fix:** WordPress → edit each page → Yoast SEO Advanced tab → Set to **noindex**:
- /cart/
- /checkout/
- /my-account/
- /form-confirmation/

Yoast auto-removes noindexed pages from sitemap. Also add to robots.txt Disallow.

---

### C2 — Replace Brand Tagline H1 Tags
**Category:** On-Page | **Effort:** 30 min | **Score Impact:** +4pts

"Finding Bold Routes" (homepage) and "Forging the Path" (/team/) are brand taglines — zero keyword signal.

**Fix:**
- Homepage: `<h1>Industrial Real Estate Investment Firm</h1>` (tagline becomes H2)
- /team/: `<h1>Our Leadership Team</h1>`

---

### C3 — Fix Empty Post Sitemap
**Category:** Technical | **Effort:** 1–4 hours | **Score Impact:** +5pts

post-sitemap.xml contains 0 URLs. All press/news content is invisible to Google.

**Diagnosis:**
1. WordPress Admin → Posts → check if any posts are published
2. Yoast → Search Appearance → Content Types → Posts → "Show in search results" = **Yes**
3. If press uses custom post type (e.g., `press_release`): Yoast → Sitemaps → enable that type
4. If no posts exist: create individual WordPress posts for each press mention

---

### C4 — Fix robots.txt (Merge Duplicate Blocks)
**Category:** Technical | **Effort:** 15 min | **Score Impact:** +2pts

Two `User-agent: *` blocks violate RFC 9309. Crawl-delay: 10 is excessive for 15 pages.

**Replacement robots.txt:**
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

---

### C5 — Add Regulatory Disclosures to Investment Pages
**Category:** YMYL Compliance | **Effort:** Legal review + 2 hours | **Score Impact:** +4pts

/our-investments/ describes six fund vehicles with no SEC disclosures or risk caveats. This is a legal AND ranking risk.

**Fix (work with legal counsel):**
- Footer disclaimer on all investment-related pages
- "Past performance is not indicative of future results"
- Accredited investor eligibility statement
- SEC registration status or exemption basis
- Link to privacy policy

---

## 🟠 HIGH PRIORITY — Fix Within 1 Week

### H1 — Update All Title Tags
**Category:** On-Page | **Effort:** 2 hours | **Score Impact:** +3pts

| Page | Recommended Title |
|------|------------------|
| / | Industrial Real Estate Investment Firm \| MAG Capital Partners |
| /team/ | Leadership Team \| MAG Capital Partners Dallas |
| /our-approach/ | Industrial Net Lease Investment Strategy \| MAGCP |
| /our-investments/ | Investment Funds & Real Estate Portfolio \| MAGCP |
| /news/ | Press & News \| MAG Capital Partners |
| /giving-back/ | Community & Giving Back \| MAG Capital Partners |
| /connect/ | Contact MAG Capital Partners \| Dallas Investment Firm |

---

### H2 — Write Meta Description for /giving-back/
**Category:** On-Page | **Effort:** 15 min | **Score Impact:** +1pt

**Recommended (156 chars):**
"MAG Capital Partners is committed to giving back — supporting veterans, community programs, and environmental initiatives through the Wounded Warrior Project, Special Olympics, and more."

---

### H3 — Expand All Meta Descriptions to 150–160 Characters
**Category:** On-Page | **Effort:** 3 hours | **Score Impact:** +2pts

| Page | Recommended Meta Description |
|------|------------------------------|
| / | "MAG Capital Partners is a Dallas-based private investment firm specializing in American industrial net-leased real estate and operating company acquisitions. Three active funds." |
| /our-approach/ | "Discover how MAG Capital Partners delivers stabilized returns through industrial net lease and sale-leaseback strategies built on rigorous underwriting discipline." |
| /team/ | "Meet the 26-person MAG Capital Partners leadership team — professionals in industrial real estate, private equity, capital markets, risk management, and institutional finance." |
| /our-investments/ | "Explore MAG Capital Partners' industrial real estate funds: Industrial Fund I, II, and III — structured as REITs eligible for IRA and retirement account investment." |

---

### H4 — Add Alt Text to All Images
**Category:** Images | **Effort:** 2–4 hours | **Score Impact:** +3pts

**WordPress Admin → Media Library → edit each image → Alt Text field:**

- Team headshots (26): `[Full Name], [Title] at MAG Capital Partners`
  *Example: "Dax T.S. Mitchell, Co-Founder and Principal at MAG Capital Partners"*
- Industrial properties: `Industrial net-leased [facility type] in [City, State] — MAG Capital Partners portfolio`
- Decorative (longhorn, US flag): `alt=""` (explicitly empty string)
- Partner logos: `JP Morgan — institutional lending partner of MAG Capital Partners`

---

### H5 — Disable WooCommerce Cart Fragments on Non-Shop Pages
**Category:** Performance | **Effort:** 30 min | **Score Impact:** +2pts (INP)

```php
// Add to child theme functions.php
add_action('wp_enqueue_scripts', function() {
    if (!is_cart() && !is_checkout() && !is_shop() && !is_product() && !is_product_category()) {
        wp_dequeue_script('wc-cart-fragments');
    }
}, 11);
```

---

### H6 — Add Adobe Typekit Preconnect to `<head>`
**Category:** Performance | **Effort:** 30 min | **Score Impact:** +2pts (LCP)

```html
<link rel="preconnect" href="https://use.typekit.net" crossorigin>
<link rel="preconnect" href="https://p.typekit.net" crossorigin>
```

Add via WordPress functions.php:
```php
add_action('wp_head', function() {
    echo '<link rel="preconnect" href="https://use.typekit.net" crossorigin>';
    echo '<link rel="preconnect" href="https://p.typekit.net" crossorigin>';
}, 1);
```

---

### H7 — Implement CDN (Cloudflare Free Tier)
**Category:** Performance | **Effort:** 1–2 hours | **Score Impact:** +3pts (LCP)

1. Sign up at cloudflare.com
2. Add magcp.com → follow DNS migration wizard
3. Update nameservers at domain registrar
4. Enable Cloudflare caching (Standard mode)
5. Install WP Rocket or W3 Total Cache for WordPress page caching

---

### H8 — Add Person Schema for All 26 Team Members
**Category:** Schema / E-E-A-T | **Effort:** 3–4 hours | **Score Impact:** +4pts

Install **WPCode** plugin (free). Create snippets per team member. Start with 5 principals:

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://magcp.com/team/#dax-mitchell",
  "name": "Dax T.S. Mitchell",
  "jobTitle": "Co-Founder & Principal",
  "worksFor": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  },
  "description": "Co-Founder of MAG Capital Partners with 25 years of commercial real estate experience specializing in industrial acquisitions and sale-leaseback transactions.",
  "sameAs": ["https://www.linkedin.com/in/dax-mitchell"]
}
```

See SCHEMA-REPORT.md for complete JSON-LD for all key principals.

---

## 🟡 MEDIUM PRIORITY — Fix Within 1 Month

### M1 — Create /llms.txt
**Effort:** 45 min | **GEO Impact:** High

Upload to https://magcp.com/llms.txt. See GEO-ANALYSIS.md for complete recommended content including firm facts, citation format, and AI crawler guidance.

### M2 — Add "About MAGCP" 138-Word Fact Block to Homepage
**Effort:** 30 min | **GEO Impact:** High

Add structured fact paragraph below hero section. See GEO-ANALYSIS.md for the exact 138-word passage optimized for AI citation (134–167 word target range).

### M3 — Expand /our-approach/ to 800+ Words
**Effort:** 4–6 hours | **Content Impact:** High

Rewrite with investment process structure (not philosophy):
- What is MAGCP's investment strategy? (150w, answer-first)
- Why industrial net-leased real estate? (150w, market rationale)
- How does MAGCP underwrite acquisitions? (200w, process)
- Who does MAGCP work with? (150w, investor/seller profiles)
- Track record (link to /our-investments/, 150w)

### M4 — Expand /our-investments/ to 800+ Words + Fund Table
**Effort:** 3–4 hours | **Content Impact:** High

Add comparison table above existing content:

| Fund | Launch | Structure | Asset Class | Key Partner |
|------|--------|-----------|-------------|-------------|
| Industrial Fund I | June 2022 | REIT | Industrial net-leased | Related Companies |
| Industrial Fund II | Feb 2023 | REIT | Industrial net-leased | Crystal Asset Management |
| Industrial Fund III | Q1 2025 | REIT | Industrial net-leased | Sword Industrial Partners |

Then expand each fund description to 150+ words each.

### M5 — Add Enhanced Organization Schema to Homepage
**Effort:** 1 hour | **Schema Impact:** Medium

See SCHEMA-REPORT.md for complete JSON-LD with foundingDate, address, email, @id, areaServed.

### M6 — Add LocalBusiness Schema to /connect/
**Effort:** 30 min | **Schema Impact:** Medium

See SCHEMA-REPORT.md for complete JSON-LD including geo coordinates for Dallas office.

### M7 — Install Page Caching
**Effort:** 1–2 hours | **Performance Impact:** High

Install WP Rocket. Configure: page caching, CSS/JS minification, CDN integration (after H7), lazy load management (ensure hero image excluded).

### M8 — Add fetchpriority="high" to Homepage Hero Image
**Effort:** 30 min | **LCP Impact:** Medium

Identify hero image and add:
```html
<img src="hero.webp" fetchpriority="high" loading="eager" width="X" height="Y" alt="Industrial real estate investment — MAG Capital Partners Dallas, TX">
```

### M9 — Resolve /contact-us/ and /connect/ Duplication
**Effort:** 1 hour | **Indexability Impact:** Medium

Audit both pages. If same: 301 redirect /contact-us/ → /connect/. If different purposes: differentiate content and canonicalize.

### M10 — Add Security Headers
**Effort:** 1–2 hours | **Security Impact:** Medium

Via .htaccess or Cloudflare Transform Rules:
```
Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
X-Content-Type-Options: nosniff
X-Frame-Options: SAMEORIGIN
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

---

## 🟢 LOW PRIORITY — Backlog

| # | Action | Category | Effort |
|---|--------|----------|--------|
| L1 | Expand /giving-back/ to 400+ words | Content | 2–3 hours |
| L2 | Create individual fund pages (/investments/industrial-fund-i/ etc.) | Content/IA | 1–2 days |
| L3 | Replace logo_black.png with SVG equivalents | Images | 1 hour |
| L4 | Convert team headshots to AVIF with `<picture>` element | Images | 3–4 hours |
| L5 | Restrict WordPress REST API user enumeration | Security | 1 hour |
| L6 — Load Calendly on user interaction instead of page load | Performance | 30 min |
| L7 | Create Wikipedia stub for MAG Capital Partners | GEO | 3–5 hours |
| L8 | Create /team/ profile pages for 5 principals | Content/IA | 2–3 days |
| L9 | Create /resources/what-is-a-sale-leaseback/ | Content | 1–2 days |
| L10 | Create /markets/dallas-fort-worth/ geographic page | Content | 1 day |
| L11 | Launch quarterly market commentary (blog/insights) | Content | Ongoing |
| L12 | Add FinancialService schema to /our-investments/ | Schema | 1 hour |
| L13 | Submit IndexNow for new/updated content | Technical | 30 min |
| L14 | Add Wikidata entity for MAGCP | GEO | 1 hour |
| L15 | Claim Crunchbase/PitchBook profiles | GEO/Brand | 1 hour |

---

## 90-Day Impact/Effort Matrix

| Action | Impact | Effort | Rank |
|--------|--------|--------|------|
| C2 — Fix H1 tags | Critical | 30 min | #1 |
| C4 — Fix robots.txt | High | 15 min | #2 |
| H2 — Meta desc /giving-back/ | High | 15 min | #3 |
| C1 — Noindex utility pages | High | 30 min | #4 |
| H4 — Alt text on images | High | 2–4 hr | #5 |
| H5 — Disable cart fragments | High | 30 min | #6 |
| H6 — Typekit preconnect | High | 30 min | #7 |
| H1 — Update title tags | High | 2 hr | #8 |
| M1 — /llms.txt | Medium | 45 min | #9 |
| C3 — Fix post sitemap | Critical | 1–4 hr | #10 |
| H7 — CDN (Cloudflare) | High | 1–2 hr | #11 |
| H8 — Person schema | High | 3–4 hr | #12 |
| M7 — Page caching | High | 1–2 hr | #13 |
| M3 — Expand /our-approach/ | High | 4–6 hr | #14 |
| M4 — Expand /our-investments/ | High | 3–4 hr | #15 |
| C5 — Regulatory disclosures | Critical | Legal | #16 |
| L7 — Wikipedia stub | Very High | 3–5 hr | #17 |
