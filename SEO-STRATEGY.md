# MAG Capital Partners — SEO Strategy & 90-Day Roadmap
**Domain:** magcp.com | **Generated:** 2026-03-02
**Current Score:** 44/100 | **90-Day Target:** 68–72/100

---

## Strategic Overview

MAG Capital Partners presents a rare SEO opportunity: a firm with institutional-grade credentials, an active deal pipeline, and named expert professionals — running a content infrastructure that doesn't surface any of it. The SEO gap is entirely a content and structured-data problem, not a technical redesign problem.

**The strategic thesis:** Build content depth proportional to the firm's actual expertise. 26 credentialed professionals across $2.5B+ in transactions represent an enormous untapped E-E-A-T asset. The strategy is to unlock it.

---

## Phase 1: Technical Hygiene (Week 1–2)
*Eliminate issues that actively suppress rankings*

| Task | Owner | Time | Priority |
|------|-------|------|----------|
| Fix robots.txt (merge duplicate blocks) | Dev | 15 min | Critical |
| Noindex /cart/, /checkout/, /my-account/, /form-confirmation/ | Dev | 30 min | Critical |
| Replace H1 on homepage: "Industrial Real Estate Investment Firm" | Content | 30 min | Critical |
| Replace H1 on /team/: "Our Leadership Team" | Content | 15 min | Critical |
| Fix post-sitemap.xml (investigate empty sitemap) | Dev | 1–4 hr | Critical |
| Add meta description to /giving-back/ | Content | 15 min | High |
| Update all title tags (keyword-first) | Content | 2 hr | High |
| Expand all meta descriptions to 150–160 chars | Content | 3 hr | High |
| Disable wc-cart-fragments on non-shop pages | Dev | 30 min | High |
| Add Adobe Typekit preconnect to `<head>` | Dev | 30 min | High |
| Implement Cloudflare CDN | Dev | 1–2 hr | High |
| Add alt text to all 26 team headshots | Content | 2–3 hr | High |
| Add alt text to property and event photos | Content | 2–3 hr | High |
| Install WP Rocket (page caching) | Dev | 1–2 hr | High |

**Expected score after Phase 1: 53–56/100**

---

## Phase 2: E-E-A-T & Schema (Week 2–4)
*Build the structured data foundation that YMYL financial sites require*

| Task | Owner | Time | Priority |
|------|-------|------|----------|
| Add Person schema for all 26 team members | Dev | 3–4 hr | Critical |
| Add enhanced Organization schema to homepage | Dev | 1 hr | High |
| Add LocalBusiness schema to /connect/ | Dev | 30 min | High |
| Add FinancialService schema to /our-investments/ | Dev | 1 hr | High |
| Add regulatory/compliance footer to investment pages | Legal + Dev | 2 hr | Critical |
| Add "About MAGCP" 138-word fact block to homepage | Content | 30 min | High |
| Create /llms.txt (AI crawler guidance) | Dev | 45 min | High |
| Expand /our-approach/ to 800+ words (investment process rewrite) | Content | 4–6 hr | High |
| Expand /our-investments/ to 800+ words + fund comparison table | Content | 3–4 hr | High |
| Expand /giving-back/ to 400+ words | Content | 2–3 hr | Medium |
| Resolve /contact-us/ vs /connect/ duplication | Dev | 1 hr | Medium |
| Add security headers via Cloudflare or .htaccess | Dev | 1–2 hr | Medium |

**Expected score after Phase 2: 60–64/100**

---

## Phase 3: Content Authority (Week 4–12)
*Build the topical depth that drives rankings and AI citations*

### Content Priorities

**Week 4–6: Core Service Pages**

| Page | Target Keywords | Min Words | E-E-A-T Angle |
|------|----------------|-----------|---------------|
| /investment-strategy/ | industrial real estate investment strategy, net lease private equity | 1,200 | Principal-attributed, specific underwriting criteria |
| /for-investors/ | industrial real estate fund accredited investor, industrial REIT IRA | 1,000 | Fund structure, REIT eligibility, how to invest |
| /for-operators/ | sale-leaseback industrial company, operating company private equity | 1,000 | Seller persona, what makes a good fit |

**Week 6–9: Geographic and Topic Authority**

| Page | Target Keywords | Min Words |
|------|----------------|-----------|
| /markets/dallas-fort-worth/ | industrial real estate Dallas, DFW industrial market | 800 |
| /resources/what-is-a-sale-leaseback/ | what is a sale-leaseback, sale-leaseback transaction | 1,000 |
| /resources/industrial-net-lease-investing/ | industrial net lease investment, net lease industrial fund | 1,000 |
| /portfolio/ or /properties/ | MAG Capital Partners portfolio, industrial properties acquired | 600+ |

**Week 9–12: Thought Leadership + FAQ**

| Page | Target | Min Words |
|------|--------|-----------|
| /faq/ | investor FAQ, common investment questions, structured Q&A | 600 |
| /insights/ (blog hub) | hub page for market commentary | 400 |
| First quarterly commentary post | industrial real estate market Q1 2026 | 700 |
| Individual press announcement pages (each acquisition) | [property] + [market] + acquisition | 400 each |

**Expected score after Phase 3: 68–72/100**

---

## KPI Targets

| Metric | Current | 30 Days | 90 Days | 180 Days |
|--------|---------|---------|---------|---------|
| SEO Health Score | 44/100 | 53/100 | 70/100 | 78/100 |
| Pages indexed | 15 | 15 | 25–30 | 40–50 |
| Organic impressions/mo | Baseline | +20% | +100% | +300% |
| Organic clicks/mo | Baseline | +15% | +80% | +250% |
| Core Web Vitals (LCP) | Poor | Improving | Pass | Stable |
| Keywords ranking top 20 | <5 | +10 | +40 | +80 |
| Backlinks from industry press | Baseline | +3/mo | +5/mo | +8/mo |

---

## Content Cluster Architecture

```
magcp.com/
├── / (Homepage)
│   ├── "About MAGCP" fact block
│   └── Links to: /our-investments/, /team/, /for-investors/
│
├── /investment-strategy/ [NEW — Week 4]
│   ├── Investment thesis
│   ├── Why industrial net lease
│   └── Underwriting approach
│
├── /our-investments/
│   ├── Fund comparison table
│   └── Individual fund pages [NEW — Month 2]
│       ├── /investments/industrial-fund-i/
│       ├── /investments/industrial-fund-ii/
│       └── /investments/industrial-fund-iii/
│
├── /for-investors/ [NEW — Week 5]
│   └── Accredited investor landing page
│
├── /for-operators/ [NEW — Week 6]
│   └── Sale-leaseback seller landing page
│
├── /our-approach/ [EXPAND]
│
├── /team/ [ENHANCE — Person schema]
│   └── /team/[name-slug]/ [NEW — Month 2]
│
├── /markets/ [NEW — Week 7]
│   └── /markets/dallas-fort-worth/
│
├── /resources/ [NEW — Week 8]
│   ├── /resources/what-is-a-sale-leaseback/
│   └── /resources/industrial-net-lease-investing/
│
├── /faq/ [NEW — Week 9]
│
├── /insights/ [NEW — Week 10]
│   └── Quarterly market commentary posts
│
├── /news/ [ENHANCE]
│   └── Individual acquisition announcement posts
│
└── /portfolio/ [NEW — Week 6]
    └── Properties acquired with photos + details
```

---

## GEO / AI Search Strategy

**Priority actions for AI visibility:**

1. **Week 1:** Create /llms.txt (45 min, immediate signal to all AI platforms)
2. **Week 2:** Add 138-word "About MAGCP" structured fact block to homepage
3. **Week 2:** Restructure /our-investments/ as a data table (fund comparison)
4. **Week 3:** Add Person schema (feeds Knowledge Graph + AI entity data)
5. **Month 2:** Create Wikipedia stub (highest-impact ChatGPT signal)
6. **Month 2:** Claim Crunchbase and PitchBook profiles
7. **Month 3:** Launch educational resources (sale-leaseback, net lease) for Perplexity/Google AI citations

**Target: GEO score 41 → 65/100 within 90 days**

---

## Site Architecture Diagram

```
MAGCP.COM
│
├── ACQUISITION (Investor acquisition)
│   ├── /for-investors/
│   ├── /investment-strategy/
│   ├── /our-investments/
│   └── /faq/
│
├── DEAL SOURCING (Operator/seller acquisition)
│   ├── /for-operators/
│   ├── /resources/what-is-a-sale-leaseback/
│   └── /our-approach/
│
├── AUTHORITY (E-E-A-T + Trust)
│   ├── /team/
│   ├── /portfolio/
│   └── /news/
│
├── GEOGRAPHIC
│   └── /markets/dallas-fort-worth/
│
└── THOUGHT LEADERSHIP
    └── /insights/
```

---

## Competitive Positioning

**Target keyword areas for 90-day ranking:**

| Keyword Cluster | Volume Est. | Difficulty | Target Page |
|----------------|-------------|-----------|-------------|
| MAG Capital Partners [brand] | Low | Low | Homepage |
| Industrial real estate fund Dallas | Low | Low | /investment-strategy/ |
| Sale-leaseback industrial property Texas | Low-Med | Low | /for-operators/ |
| Net lease private equity firm | Low | Medium | /investment-strategy/ |
| What is a sale-leaseback | Medium | Medium | /resources/what-is-a-sale-leaseback/ |
| Industrial real estate investment strategy | Low | Medium | /investment-strategy/ |
| Accredited investor industrial REIT | Low | Low | /for-investors/ |
| Private equity industrial real estate Dallas | Low | Low | Homepage |

**Note:** Industrial real estate private equity is a low-volume, extremely high-value query category. A single ranking for "industrial real estate fund Dallas" may reach only 50 searchers/month — but those 50 searchers are institutional LPs and accredited investors with $250K+ minimum check sizes.

---

## Summary

The MAG Capital Partners SEO strategy is not a keyword-chasing exercise — it is an infrastructure build. The firm has the credentials, deal flow, and institutional relationships that would normally take 3–5 years to build. The SEO work is simply making those credentials visible to the search systems (Google, Bing, ChatGPT, Perplexity) that high-net-worth investors and corporate owners use to discover investment partners.

**The 90-day implementation moves the site from invisible to discoverable.**
**The 6–12 month content program moves MAGCP from discoverable to dominant in its niche.**
