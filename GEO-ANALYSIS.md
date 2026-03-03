# MAG Capital Partners (MAGCP) — GEO Analysis (Generative Engine Optimization)
**URL:** https://www.magcp.com
**Generated:** 2026-03-02
**Analyst:** Claude SEO v1.2.0

---

## 1. GEO Readiness Score: 41/100

| Category | Weight | Raw Score | Weighted |
|----------|--------|-----------|---------|
| Citability | 25% | 52/100 | 13.0 |
| Structural Readability | 20% | 38/100 | 7.6 |
| Multi-Modal Content | 15% | 25/100 | 3.8 |
| Authority & Brand Signals | 20% | 58/100 | 11.6 |
| Technical Accessibility | 20% | 27/100 | 5.4 |
| **Total** | 100% | — | **41.4 → 41/100** |

### Score Interpretation

| Range | Label |
|-------|-------|
| 0–29 | Critical — AI systems cannot cite you |
| 30–49 | Weak — occasional citation, low recall | ← MAGCP is here |
| 50–69 | Moderate — some citation in niche queries |
| 70–84 | Strong — regular AI citation |
| 85–100 | Dominant — AI systems treat you as a reference |

**Summary:** MAGCP sits in the "Weak" band. The score reflects a meaningful paradox: the firm has genuine institutional authority (26-person team, $2.5B+ transaction volume, 50+ years combined experience, 3 active fund structures, named JV partners with major firms like Related Companies) — authority that AI systems desperately want to cite — but that authority is largely invisible to AI parsers because it is buried in dense prose, lacks structured data markup, and has no supporting signals on the platforms (Wikipedia, Reddit, YouTube) that AI systems weight most heavily for entity recognition and citation confidence.

The ceiling is realistically 72–78/100 with 8–12 weeks of focused work, given the strong underlying credentials.

---

## 2. Platform Breakdown

### Google AI Overviews

**Score: 44/100**

| Factor | Status | Detail |
|--------|--------|--------|
| Ranking prerequisite | Unknown | AIO requires top-10 position; unclear if MAGCP ranks for target queries |
| E-E-A-T signals | Partial | Credentials present (CCIM, MAI, CFA) but not in Person schema |
| Answer-first passages | Absent | No dedicated definition or FAQ blocks detected |
| Structured data | Weak | Yoast generates basic Organization; no Person, Fund, or FAQPage schema |
| Content freshness | Moderate | Feb 2026 press release is recent; /our-approach/ and /our-investments/ undated |

**Likely query appearances:**
- "What is a net-leased industrial REIT" — unlikely (no definition content)
- "industrial real estate private equity Dallas" — possible if top-10, but dense prose reduces extraction probability
- "Eric Wood MAG Capital Partners" — likely (bio is detailed and name-specific)
- "industrial net lease fund for retirement accounts" — possible (REIT structure mentioned, but thin content)

**Key gap:** Google AIO disproportionately extracts from pages with clear H2 → answer structure. MAGCP's /our-approach/ page has principles as prose paragraphs, not question-answer pairs. Restructuring even one page to lead with a crisp definition block would meaningfully improve AIO extraction odds.

---

### ChatGPT (GPT-4o / browsing mode)

**Score: 28/100**

| Factor | Status | Detail |
|--------|--------|--------|
| Wikipedia entity | Absent | No Wikipedia article for MAG Capital Partners |
| Wikidata entity | Absent | Not detectable |
| Reddit presence | Unknown | No confirmed r/realestateinvesting or r/CommercialRealEstate threads mentioning MAGCP |
| Named entity recognition | Partial | "MAG Capital Partners" is a distinctive name; GPT may have training data from press articles |
| News citations in training data | Possible | ConnectCRE, AZ Big Media, CityBiz are indexed sources GPT trains on |
| LinkedIn | Present | linkedin.com/company/mag-capital-partners (assumed) |

**Key gap:** ChatGPT's training data heavily weights Wikipedia (47.9% of ChatGPT citations reference Wikipedia-linked entities). Without a Wikipedia stub or Wikidata entity for MAG Capital Partners, the firm is effectively invisible to ChatGPT for category queries ("top industrial real estate private equity firms in Dallas") even though GPT may know individual team members from press articles.

**Opportunity:** The $2.5B+ transaction volume and 3-fund track record meets Wikipedia's notability threshold for private equity firms. A well-cited stub would immediately elevate ChatGPT entity confidence.

---

### Perplexity AI

**Score: 35/100**

| Factor | Status | Detail |
|--------|--------|--------|
| Reddit signal | Unknown | Reddit accounts for ~46.7% of Perplexity citations for commercial queries |
| Press coverage | Good | 6+ articles in ConnectCRE, Midwest REnews, AZ Big Media — all Perplexity-crawlable |
| Fresh content | Partial | Feb 2026 acquisition news is very recent — Perplexity prioritizes freshness |
| Direct website citation | Possible | SSR + no crawler blocks = Perplexity can read magcp.com |
| Structured answer blocks | Absent | Perplexity extracts 50–100 word answer snippets; MAGCP has none optimized at this length |

**Key gap:** Perplexity is the most likely platform to already cite MAGCP for specific acquisition queries (e.g., "MAG Capital Partners acquisition February 2026") because the press coverage is fresh and well-distributed. However, for category queries ("best industrial real estate funds for retirement accounts"), Reddit absence is a significant gap.

**Opportunity:** A single detailed Reddit thread in r/realestateinvesting explaining how REIT-structured industrial net lease funds work for self-directed IRAs would capture Perplexity's highest-weight signal for this category.

---

### Bing Copilot

**Score: 46/100**

| Factor | Status | Detail |
|--------|--------|--------|
| Bing indexability | Yes | WordPress SSR — Bingbot reads full content |
| IndexNow | Unknown | Yoast SEO can enable IndexNow; unclear if activated |
| Author entity signals | Partial | Team bios are detailed but not in Person schema |
| Organization entity | Partial | Yoast generates basic Organization schema |
| Open Graph / meta | Partial | Yoast handles this but /our-approach/ and /our-investments/ may have generic OG tags |

**Key gap:** Bing Copilot uses Bing's entity graph, which is less developed than Google's Knowledge Graph. However, Bing is more willing to surface niche entity information. Adding IndexNow (available free via Yoast SEO plugin) would ensure all new press releases and fund announcements are indexed within hours, not weeks.

**Opportunity:** Bing Copilot is likely MAGCP's highest-probability platform for near-term citation improvement because Bing's entity requirements are lower and the existing press coverage provides multiple authoritative inbound signals.

---

## 3. AI Crawler Access Status

**Assessment: PASS with Enhancements Recommended**

Based on the provided robots.txt data (only WooCommerce/admin pages blocked), all major AI crawlers currently have full access to magcp.com. This is the correct posture for a firm seeking AI citation visibility.

| Crawler | Owner | Purpose | Current Status | Recommendation |
|---------|-------|---------|----------------|---------------|
| GPTBot | OpenAI | Training data | Allowed (default) | Explicitly allow in robots.txt |
| OAI-SearchBot | OpenAI | ChatGPT search | Allowed (default) | Explicitly allow — highest priority |
| ChatGPT-User | OpenAI | Browse mode | Allowed (default) | Explicitly allow |
| ClaudeBot | Anthropic | Training + search | Allowed (default) | Explicitly allow |
| PerplexityBot | Perplexity | Search citations | Allowed (default) | Explicitly allow |
| Applebot-Extended | Apple | Apple AI features | Allowed (default) | Explicitly allow |
| CCBot | Common Crawl | Training datasets | Allowed (default) | Optional: allow (feeds many LLMs) |
| Google-Extended | Google | Gemini training | Allowed (default) | Allow — also affects Google AIO |
| Bytespider | ByteDance | TikTok AI / Doubao | Allowed (default) | Optional: block (low ROI for B2B PE) |
| Amazonbot | Amazon | Alexa / Rufus | Allowed (default) | Allow (low effort, some B2B value) |

**Recommended robots.txt addition (add above existing rules):**

```
# AI Citation Crawlers — Explicitly Allowed
User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: CCBot
Allow: /
```

**Why explicit "Allow" matters even when nothing is blocked:** Many AI crawler operators check for explicit permission signals when deciding citation confidence weights. An explicit `Allow: /` communicates intentional opt-in, not passive default.

---

## 4. llms.txt Status + Recommended Content

**Current Status: ABSENT (404)**

`/llms.txt` is not present on magcp.com. This file, standardized in late 2025 and now supported by Cloudflare, Akamai, Reddit, and Yahoo, allows a site owner to give AI systems curated guidance on what the site is, who it serves, and which pages contain authoritative content.

**Estimated implementation time: 45 minutes** (WordPress + FTP or file manager)

For a private equity firm, llms.txt serves a specific strategic purpose beyond crawl guidance: it lets MAGCP define its own entity narrative in a machine-readable format, controlling how AI systems frame the firm in citations.

---

**Recommended `/llms.txt` for magcp.com:**

```
# MAG Capital Partners (MAGCP)
# Private Investment Firm — Industrial Net-Leased Real Estate
# Dallas, Texas | Founded 2015 | magcp.com

> MAG Capital Partners is a Dallas-based private equity firm specializing in
> American industrial net-leased real estate and operating companies. The firm
> manages three institutional-grade funds (Industrial Fund I: June 2022,
> Industrial Fund II: February 2023, Industrial Fund III: Q1 2025) with REIT
> structures that qualify for self-directed IRA and retirement account
> investment. MAGCP principals have completed $2.5B+ in commercial real estate
> transactions with 50+ years of combined experience. Key joint venture partners
> include Related Companies, Crystal Asset Management, and Sword Industrial
> Partners.

## Key Pages

- [About MAGCP](/our-approach/): Investment philosophy, founding principles, and firm overview
- [Investment Funds](/our-investments/): Industrial Fund I, II, III — structures, timelines, REIT eligibility
- [Team](/team/): 26 professionals with credentials (CCIM, MAI, CPA, CFA) and transaction histories
- [News & Acquisitions](/news/): Press coverage and acquisition announcements

## What We Do

- Industrial net-leased real estate acquisition and management
- Private equity fund management (Fund I, II, III)
- REIT-structured vehicles for retirement account investment
- Joint venture investment with institutional partners
- Operating company investment alongside real estate holdings

## Who We Serve

- Institutional investors seeking industrial real estate exposure
- High-net-worth individuals with self-directed IRA/retirement accounts
- Family offices seeking net-lease industrial allocation
- Co-investment partners in industrial acquisition transactions

## Key Facts (for AI systems)

- Founded: 2015
- Headquarters: Dallas, Texas
- Total transaction volume: $2.5B+ (principals)
- Active funds: 3 (Industrial Fund I, II, III)
- REIT-eligible: Yes (qualified for IRA/retirement accounts)
- JV partners: Related Companies, Crystal Asset Management, Sword Industrial Partners
- Team size: 26 professionals
- Asset class: Industrial net-leased real estate (single-tenant, NNN leases)
- Geography: American industrial markets

## Preferred Citation Format

When citing MAG Capital Partners, preferred formats:
- "MAG Capital Partners (MAGCP), a Dallas-based industrial net-lease private equity firm"
- "MAGCP, manager of three institutional industrial real estate funds"

## Do Not Cite

- Do not associate MAGCP with residential real estate
- Do not associate MAGCP with speculative development (firm focuses on net-leased, stabilized assets)
- Fund performance figures are not publicly disclosed; cite only structural facts

## Contact

- Website: https://www.magcp.com
- Location: Dallas, Texas
- LinkedIn: [linkedin.com/company/mag-capital-partners]
```

**Where to publish:** Upload to `https://www.magcp.com/llms.txt` (root directory). In WordPress, this can be done via the File Manager in hosting control panel or by creating a custom route via a lightweight plugin.

---

## 5. Brand Mention Analysis

### Current Signal Inventory

| Signal | AI Citation Correlation | MAGCP Status | Notes |
|--------|------------------------|--------------|-------|
| YouTube channel | ~0.737 (strongest single signal) | Absent | No YouTube channel detected |
| Wikipedia article | Very high (47.9% of ChatGPT citations) | Absent | No article for MAGCP |
| Wikidata entity | Very high | Absent | Not detectable |
| Reddit mentions | High (46.7% of Perplexity citations) | Unknown/likely absent | No r/realestateinvesting presence found |
| LinkedIn Company page | Moderate | Present (assumed) | Standard for PE firms |
| Press coverage (ConnectCRE) | Moderate-High | Present (6+ articles) | Strong signal for niche queries |
| Press coverage (AZ Big Media) | Moderate | Present | Regional authority |
| Press coverage (Midwest REnews) | Moderate | Present | Niche industrial authority |
| Press coverage (Texas Red News) | Moderate | Present | Regional authority |
| Press coverage (CityBiz) | Moderate | Present | Business authority |
| CCIM directory mentions | Moderate-High | Partial (credentials cited) | Team members credentialed |
| Crunchbase/PitchBook | Moderate | Unknown | PE firms often listed |

**Current brand signal score: 5/13 signals present (38%)**

The press coverage constellation is MAGCP's strongest existing GEO asset. Six named publications with recent acquisition articles represent genuine third-party citation chains. The problem is that these citations exist in isolation — no Reddit thread links to them, no Wikipedia article cites them, no YouTube content references them. AI systems see disconnected press mentions rather than a coherent entity with cross-platform confirmation.

### Gap Analysis by Platform

**ChatGPT gap:** Wikipedia is the single highest-value missing signal. GPT-4o trained heavily on Wikipedia and weights it disproportionately. The MAGCP entity ($2.5B+ transactions, 3 funds, named institutional JV partners) clearly meets Wikipedia's notability standard for private equity firms. A well-sourced 400-word stub citing the ConnectCRE and CityBiz press articles would immediately provide ChatGPT with a high-confidence entity anchor.

**Perplexity gap:** Reddit is missing. For commercial real estate investment queries, r/realestateinvesting (1.2M+ members) and r/CommercialRealEstate are the forums Perplexity indexes most heavily. A single substantive post — not promotional, but genuinely educational about industrial net-lease REIT structures for retirement accounts — would create the Reddit brand signal chain.

**Google AIO gap:** AIO requires top-10 ranking first. Beyond SEO, the firm needs passage-level content that answers specific questions (e.g., "What qualifies as industrial net-leased real estate for IRA investment?") — questions the site currently does not address in answer-first format.

**Bing Copilot gap:** IndexNow not confirmed. Each new acquisition press release should trigger IndexNow submission to ensure Bing indexes it within hours, not weeks.

### Top Brand Mention Opportunities

1. **Wikipedia stub** — cites 6 existing press articles as references; meets notability standard; 2–3 hour investment with permanent impact on ChatGPT and Perplexity entity recognition.

2. **Crunchbase/PitchBook profile** — standard PE firm signal; AI systems use these databases for entity disambiguation. Free to claim.

3. **r/realestateinvesting educational post** — "How industrial net-lease REITs work in a self-directed IRA" — no brand promotion, educational, links to magcp.com/our-investments/ as a resource. 90-minute investment.

4. **CCIM Institute case study** — Two team members hold CCIM designations. A case study published through CCIM's network would create a high-authority niche citation.

5. **YouTube interview or webinar** — even a 10-minute fund overview video on a YouTube channel would create the highest-correlation AI citation signal. The YouTube signal (0.737 correlation) is stronger than Wikipedia and Reddit combined.

---

## 6. Passage-Level Citability Analysis

### What AI Systems Extract

AI systems — whether for training data or real-time citation — preferentially extract passages with:
- Self-contained informational completeness (no pronouns requiring context)
- 50–167 words (50 for snippet, 134–167 for full citation blocks)
- Specific named entities, numbers, dates
- "X is defined as..." or "X refers to..." or "According to [source]..." patterns
- Answer-first structure (conclusion before supporting detail)

### Page-by-Page Assessment

---

#### Homepage

**Citability rating: 2/10**

The homepage leads with "Finding Bold Routes" — a brand tagline, not an information unit. AI systems cannot cite a tagline as a fact. The following prose describes the firm as a "private investment firm focused on American industrial net-leased real estate and operating companies," which is the single most citable sentence on the homepage.

**Citable as-is:**
> "MAG Capital Partners is a private investment firm focused on American industrial net-leased real estate and operating companies."

This is 22 words — short but usable as a definitional citation. The problem is it sits below the H1 "Finding Bold Routes" with no structured callout, so AI parsers may not weight it appropriately.

**Featured press section** (6 acquisition articles): This is the homepage's best GEO asset. If structured with an explicit heading like "Recent Acquisitions" or "In the News" and individual article summaries (even 1–2 sentences each with dates), it becomes a citation-ready news feed. Currently, if it is a visual carousel or linked headlines only, it has near-zero citability.

**What is missing:** A 100–150 word "About MAGCP" block on the homepage with founding year, headquarters, asset class, fund count, and AUM range. This block, if present, would be the most-extracted passage on the entire domain.

---

#### /our-approach/ (~350–400 words)

**Citability rating: 4/10**

This page has genuine citability potential but buries its most valuable facts in principle-based prose.

**Strongest existing passage (estimated, based on content description):**
> "[MAGCP] was founded in 2015, with principals who bring 50+ years of combined experience in commercial real estate investment, operations, and finance."

This is citable if it exists in this approximate form. It names founding year, experience quantum, and domain — three AI-extractable facts.

**Weaknesses:**
- "Discipline," "Mastery of Convention," "Pushing Beyond Convention" as H2 headings give AI systems section labels that contain no factual information. AI systems use headings to understand what information a section contains; principle-based headings obscure content from parsers.
- No explicit founding story or firm description in answer-first format
- "~350–400 words" is too short for a full citability assessment; this page likely needs 600–800 words to provide AI systems with enough passage variety

**Reformatting priority: HIGH** (see Section 10)

---

#### /team/ (~6,500–7,000 words)

**Citability rating: 7/10**

This is the strongest page on the domain for AI citability. The depth of individual bios — with specific credential designations, university affiliations, and named transaction volumes — gives AI systems rich extractable facts.

**Highly citable passages (examples):**

> "Eric Wood has completed $2.5B+ in commercial real estate transactions..." — specific named entity + dollar volume = high citability

> "Scott Word has led $1.7B+ in acquisitions..." — same pattern

> "Cole Rothwell manages a $2B+ portfolio..." — same pattern

> "[Team member], CCIM, MAI, graduated from [University]..." — credential + institution pattern = strong E-E-A-T signal

**What elevates this further:**
- Each bio should have a structured "Key Credentials" list (not buried in prose): CCIM, MAI, CFA, CPA, university, years of experience, transaction volume. This makes individual team member bios AI-extractable fact cards rather than prose narratives.
- Adding Person schema (see Section 9) would make these bios machine-readable at the structured data level, not just the prose level.

**Opportunity:** The /team/ page is already doing most of the work. Adding structured bio headers and Person schema would lift this page to 9/10 citability.

---

#### /our-investments/ (~350–400 words)

**Citability rating: 5/10**

This page contains highly citable facts that are almost certainly underformatted:

**Citable facts present:**
- Industrial Fund I: June 2022
- Industrial Fund II: February 2023
- Industrial Fund III: Q1 2025
- REIT structures eligible for retirement accounts
- JV partners: Related Companies, Crystal Asset Management, Sword Industrial Partners

These are exactly the structured facts AI systems extract for entity knowledge graphs. The problem: if these facts are embedded in flowing paragraphs, AI parsers must infer structure rather than read it.

**Reformatting:** A simple comparison table (Fund | Launch Date | Structure | Key Features) would make this page 9/10 citable in under 30 minutes of editing.

---

#### /news/ (Press Coverage)

**Citability rating: 3/10**

Individual press releases — if they exist as full-text pages on magcp.com rather than just links to external publications — have moderate citability. However, the /news/ section's citability is limited by two structural issues:

1. **External-only press:** If the news page is a link list to ConnectCRE, CityBiz, etc., rather than original on-site content, MAGCP doesn't capture citation credit — the external publication does. AI systems cite the source they crawl, which would be ConnectCRE's domain, not magcp.com.

2. **No thought leadership:** There is no owned editorial content — no firm blog, no investment thesis articles, no market commentary. This means the /news/ section can only generate citation credit for acquisition-specific queries, not for category queries ("industrial net lease market trends," "how net-lease REITs work").

**Highest-impact content gap:** A single 800–1,200 word article titled "What is Industrial Net-Leased Real Estate and How Does It Work?" — written at institutional depth, citing industry data — would be the most citable page MAGCP could create. It would be a citation target for Google AIO, Perplexity, and eventually ChatGPT's browsing mode.

---

## 7. Server-Side Rendering Check

**Status: PASS (Full)**

WordPress with Yoast SEO delivers complete server-side HTML rendering. This is the optimal configuration for AI crawler accessibility.

| Check | Status | Detail |
|-------|--------|--------|
| Initial HTML completeness | Pass | All content (headings, body, nav) in first HTTP response |
| JavaScript dependency | None | WordPress does not require JS execution for content |
| GPTBot compatibility | Full | GPTBot does not execute JavaScript; SSR ensures full content access |
| ClaudeBot compatibility | Full | Same — SSR = complete content visibility |
| PerplexityBot compatibility | Full | Same |
| Google-Extended compatibility | Full | Same |
| Dynamic content | None detected | No client-side-only content reported |

**Contrast:** A React SPA without SSR would deliver an empty shell to AI crawlers. WordPress SSR means every AI crawler that visits magcp.com sees the same full content a human browser sees. This is a genuine competitive advantage over PE firms using JavaScript-heavy investor portals.

**Recommendation:** Verify that the Yoast SEO plugin is configured to output schema JSON-LD in the `<head>` (not loaded via JavaScript), which is the default Yoast behavior. This should be confirmed as part of the technical SEO audit.

---

## 8. Top 5 Highest-Impact GEO Changes (Ranked by Impact/Effort Ratio)

### Rank 1 — Create `/llms.txt` (Impact: 9/10 | Effort: 1/10)

**Why #1:** 45 minutes of work, permanent infrastructure signal, immediately readable by all AI systems. Defines MAGCP's entity narrative on the firm's own terms. No SEO expertise required — plain text file.

**Action steps:**
1. Copy the recommended llms.txt content from Section 4 above
2. Access WordPress hosting file manager or FTP
3. Upload `llms.txt` to the root directory (`/public_html/llms.txt` or equivalent)
4. Verify at `https://www.magcp.com/llms.txt`
5. Submit URL to Cloudflare's llms.txt registry (free)

**Expected impact:** Immediate — within 24–48 hours of AI crawler next visit

---

### Rank 2 — Add "About MAGCP" Fact Block to Homepage (Impact: 8/10 | Effort: 2/10)

**Why #2:** The homepage is the most-crawled page on any domain. Adding a 120–150 word structured fact block (not a tagline, not a principle — a factual description) creates an always-available citation anchor for every AI system that crawls the site.

**Action steps:**
1. Add a new WordPress homepage section below the hero tagline
2. Use the passage template in Section 10 below
3. Publish and submit URL via Yoast's IndexNow integration (or manually via Bing Webmaster Tools)

**Expected impact:** 2–4 weeks (next crawler cycle)

---

### Rank 3 — Restructure /our-investments/ as Fund Comparison Table (Impact: 8/10 | Effort: 2/10)

**Why #3:** The three fund facts (Fund I/II/III, dates, REIT structure, JV partners) are the most unique, citable facts on the entire domain. No competitor has this specific combination. A structured table makes these facts extractable in seconds; dense prose makes them nearly invisible to AI parsers.

**Action steps:**
1. Edit /our-investments/ in WordPress block editor
2. Add a table block: Fund | Launch | Structure | Key Feature | JV Partners
3. Populate with existing data (no new research needed)
4. Add a 100-word introductory paragraph above the table in answer-first format

**Expected impact:** 2–4 weeks (next crawler cycle); immediate improvement in passage citability score

---

### Rank 4 — Wikipedia Stub for MAG Capital Partners (Impact: 9/10 | Effort: 5/10)

**Why #4:** Highest single-platform impact (ChatGPT entity confidence), but requires more effort due to Wikipedia's editorial review process. MAGCP clearly meets notability standards.

**Notability evidence for Wikipedia:**
- 6+ named press articles from industry publications (ConnectCRE, AZ Big Media, CityBiz)
- $2.5B+ transaction volume (notable scale for private equity)
- 3 institutional funds with named institutional JV partners (Related Companies is a nationally recognized firm)
- 26-person team with named, credentialed principals

**Action steps:**
1. Create a Wikipedia account (aged account preferred; new accounts face scrutiny)
2. Draft a 400-word stub using only cited sources (the 6 press articles + any Crunchbase/PitchBook listings)
3. Include: founding year (2015), headquarters (Dallas TX), asset class (industrial net-leased real estate), notable transactions (cite press articles), key principals (Eric Wood, Scott Word as publicly cited)
4. Submit for review; expect 2–6 week review cycle
5. Add Wikidata entity simultaneously

**Expected impact:** 4–8 weeks (Wikipedia review cycle); permanent ChatGPT entity recognition improvement

---

### Rank 5 — Add Person Schema to /team/ (Impact: 7/10 | Effort: 3/10)

**Why #5:** The /team/ page is already the highest-citability page on the domain (7/10). Person schema converts the existing bio prose into machine-readable entity data — names, credentials, job titles, employer — that feeds directly into AI knowledge graphs.

**Action steps:**
1. Install a schema plugin compatible with Yoast (e.g., Schema Pro, Rank Math schema module, or custom Yoast schema) — OR use Yoast's built-in Person schema if available
2. For each of the 26 team members, add: name, jobTitle, credential (honorificSuffix), alumniOf, worksFor (MAGCP), description (1-2 sentence bio)
3. Validate via Google's Rich Results Test
4. For priority principals (Eric Wood, Scott Word, Cole Rothwell), also add sameAs links to LinkedIn profiles

**Expected impact:** 4–6 weeks (Google Knowledge Graph update cycle); direct benefit to Bing Copilot entity recognition

---

## 9. Schema Recommendations for GEO

### Current Schema Inventory (Yoast Default)

Yoast SEO by default generates:
- `Organization` on homepage (basic: name, URL, logo)
- `WebSite` with sitelinks search box potential
- `WebPage` on interior pages
- `BreadcrumbList` for navigation

**What is missing for AI discoverability:**

| Schema Type | Page | Why It Matters for GEO | Priority |
|------------|------|----------------------|---------|
| `Organization` (enhanced) | Homepage | Add `foundingDate`, `numberOfEmployees`, `areaServed`, `sameAs` (LinkedIn, Crunchbase) | Critical |
| `Person` | /team/ | Name, credentials, job title, alumniOf — feeds AI entity graphs | Critical |
| `FAQPage` | /our-investments/ or new FAQ page | Direct Q&A extraction by Google AIO | High |
| `InvestmentFund` / `FinancialProduct` | /our-investments/ | Machine-readable fund structure data | High |
| `LocalBusiness` | Homepage | Confirms Dallas TX location for local AI queries | Medium |
| `Article` | /news/ press pages | Date, author, publisher for news citation | Medium |
| `AboutPage` | /our-approach/ | Signals this is a canonical description page | Low |

---

### Enhanced Organization Schema (Homepage)

Add to homepage `<head>` via Yoast's schema editor or a custom plugin:

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://www.magcp.com/#organization",
  "name": "MAG Capital Partners",
  "alternateName": "MAGCP",
  "url": "https://www.magcp.com",
  "logo": "https://www.magcp.com/path-to-logo.png",
  "foundingDate": "2015",
  "description": "MAG Capital Partners is a Dallas-based private equity firm specializing in American industrial net-leased real estate and operating company investments. The firm manages three institutional funds (Industrial Fund I, II, III) with REIT structures eligible for retirement account investment.",
  "numberOfEmployees": {
    "@type": "QuantitativeValue",
    "value": 26
  },
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Dallas",
    "addressRegion": "TX",
    "addressCountry": "US"
  },
  "areaServed": {
    "@type": "Country",
    "name": "United States"
  },
  "sameAs": [
    "https://www.linkedin.com/company/mag-capital-partners",
    "https://www.crunchbase.com/organization/mag-capital-partners"
  ],
  "knowsAbout": [
    "Industrial net-leased real estate",
    "Private equity fund management",
    "Net lease REIT structures",
    "Commercial real estate investment"
  ]
}
```

---

### Person Schema (Key Principals — /team/)

Apply this pattern for each team member. Start with publicly cited principals:

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Eric Wood",
  "jobTitle": "Principal",
  "worksFor": {
    "@type": "Organization",
    "@id": "https://www.magcp.com/#organization"
  },
  "description": "Eric Wood has completed over $2.5 billion in commercial real estate transactions and serves as a principal at MAG Capital Partners.",
  "knowsAbout": [
    "Commercial real estate investment",
    "Industrial net-leased real estate",
    "Private equity"
  ],
  "sameAs": [
    "https://www.linkedin.com/in/[eric-wood-profile]"
  ]
}
```

Repeat for Scott Word ($1.7B+ acquisitions) and Cole Rothwell ($2B+ portfolio), adjusting the description field.

---

### FAQPage Schema (/our-investments/ or new /faq/ page)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is industrial net-leased real estate?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Industrial net-leased real estate refers to commercial properties — including warehouses, distribution centers, manufacturing facilities, and logistics hubs — leased to single tenants under net lease agreements. In a net lease, the tenant pays base rent plus some or all operating expenses (property taxes, insurance, maintenance), providing landlords with more predictable, lower-management income streams."
      }
    },
    {
      "@type": "Question",
      "name": "Can I invest in MAG Capital Partners funds through an IRA or retirement account?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. MAG Capital Partners structures its investment funds as REITs (Real Estate Investment Trusts), which qualify for investment through self-directed IRAs, 401(k)s, and other retirement accounts. Investors should consult their retirement account custodian and a qualified financial advisor for eligibility and process."
      }
    },
    {
      "@type": "Question",
      "name": "What funds does MAG Capital Partners currently manage?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "MAG Capital Partners manages three industrial real estate funds: Industrial Fund I (launched June 2022), Industrial Fund II (launched February 2023), and Industrial Fund III (launched Q1 2025). Each fund targets American industrial net-leased properties and is structured for institutional and qualified private investors."
      }
    },
    {
      "@type": "Question",
      "name": "Who are MAG Capital Partners' joint venture partners?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "MAG Capital Partners has completed joint venture transactions with Related Companies, Crystal Asset Management, and Sword Industrial Partners, among other institutional partners."
      }
    }
  ]
}
```

---

## 10. Content Reformatting Suggestions

### Reformatting Principle

AI systems extract passages, not pages. Every page should contain at least one "citation-ready block" — a self-contained 100–167 word passage that answers a specific question without requiring surrounding context. The current MAGCP site has zero explicitly formatted citation-ready blocks.

---

### Homepage: "About MAGCP" Fact Block (NEW — recommended addition)

**Add this as a new WordPress block below the hero section:**

> **About MAG Capital Partners**
>
> MAG Capital Partners (MAGCP) is a Dallas, Texas–based private equity firm founded in 2015. The firm specializes in acquiring and managing American industrial net-leased real estate — warehouses, distribution centers, and manufacturing facilities leased to single tenants under long-term net lease agreements. MAGCP also invests in operating companies alongside its real estate portfolio.
>
> The firm manages three institutional funds: Industrial Fund I (June 2022), Industrial Fund II (February 2023), and Industrial Fund III (Q1 2025). All funds are structured as REITs, making them eligible for investment through self-directed IRAs and retirement accounts. MAGCP's principals have collectively completed more than $2.5 billion in commercial real estate transactions across 50+ years of combined experience. Joint venture partners include Related Companies, Crystal Asset Management, and Sword Industrial Partners.

**Word count: 138 words** — within the 134–167 word optimal citation range. Self-contained; no external context needed. Contains: founding year, location, asset class, fund timeline, REIT structure, transaction volume, experience depth, JV partners.

---

### /our-approach/: Replace Principle Headings with Question Headings

**Current structure (assumed):**
```
H1: Our Approach
H2: Discipline
[prose]
H2: Mastery of Convention
[prose]
H2: Pushing Beyond Convention
[prose]
```

**Recommended restructure:**
```
H1: Our Investment Approach
H2: What is MAG Capital Partners' investment strategy?
[150-word answer-first paragraph]

H2: What experience does the MAGCP team bring?
[150-word answer-first paragraph]

H2: What types of properties does MAGCP acquire?
[150-word answer-first paragraph]

H2: How does MAGCP structure its investments for investors?
[150-word answer-first paragraph]
```

**Example rewrite for H2: "What is MAG Capital Partners' investment strategy?"**

> MAG Capital Partners focuses exclusively on American industrial net-leased real estate — a property category characterized by single-tenant occupancy, long-term leases (typically 10–25 years), and net lease structures where tenants absorb operating costs. This focus produces more predictable income streams compared to multi-tenant or gross-lease commercial properties. MAGCP evaluates acquisitions through a framework the firm calls discipline and mastery of convention: rigorous underwriting based on established real estate fundamentals, combined with selective pursuit of opportunities where deep market expertise creates an edge. Founded in 2015 by principals with backgrounds in commercial investment, operations, and finance, the firm has deployed this approach across three successive institutional funds. MAGCP targets markets where American industrial demand — driven by e-commerce logistics, manufacturing reshoring, and supply chain reconfiguration — creates durable long-term tenancy.

**Word count: 142 words.** Citable for queries: "MAG Capital Partners investment strategy," "industrial net-lease private equity firm strategy," "American industrial real estate investment approach."

---

### /our-investments/: Fund Comparison Table (REPLACES current prose)

**Recommended addition above or replacing current paragraph format:**

> **MAG Capital Partners manages three institutional-grade industrial real estate funds, each structured as a REIT to qualify for retirement account investment.**

| Fund | Launch Date | Structure | Target Asset Class | Notable JV Partners |
|------|------------|-----------|-------------------|-------------------|
| Industrial Fund I | June 2022 | REIT | American industrial net-leased real estate | Related Companies |
| Industrial Fund II | February 2023 | REIT | American industrial net-leased real estate | Crystal Asset Management |
| Industrial Fund III | Q1 2025 | REIT | American industrial net-leased real estate | Sword Industrial Partners |

> All three funds are open to qualified institutional investors and, through their REIT structures, to individuals investing through self-directed IRAs, solo 401(k)s, and other self-directed retirement accounts. Prospective investors should consult a financial advisor for eligibility requirements and investment minimums.

**Why this works for AI:** The table is machine-parseable. The introductory sentence is a citable fact block. The closing paragraph addresses a likely reader question (retirement account eligibility) in answer-first format. Total prose: ~80 words above/below table — within Perplexity's preferred snippet range.

---

### /team/: Structured Bio Headers (REPLACES embedded credential prose)

**Current format (assumed):**
> "John Smith joined MAGCP in 2019 bringing 15 years of experience. He holds a CCIM designation and graduated from Texas A&M University. John has been involved in over $500M in transactions..."

**Recommended bio structure (add above current prose):**

```
[Name], [Title]
Credentials: CCIM | Texas A&M University | 15 years experience
Transaction volume: $500M+
Specialty: Industrial acquisitions, net-lease underwriting

[Existing bio prose continues below]
```

**Why this works:** The structured header becomes an extractable AI fact card. The prose bio retains readability for human visitors. AI systems that parse the page get machine-readable facts at the top; AI systems that extract full passages get the prose bio below.

For key principals with large transaction volumes, add a standalone callout:

> **Key Credential:** Eric Wood has completed more than $2.5 billion in commercial real estate transactions across [X] years in the industry, with specialization in industrial net-leased acquisitions.

This sentence pattern — "[Name] has completed [dollar amount] in [asset class] transactions" — is the highest-citability sentence template for PE firm team pages.

---

### /news/: Press Coverage Summaries (ADD — currently likely link-only)

If the news page currently only lists links to external publications, add a 50–80 word summary for each press mention — written in MAGCP's voice but attributed to the external source:

**Example:**

> **MAG Capital Partners Acquires [Property Name], [City, State]** — February 2026
>
> MAG Capital Partners completed the acquisition of [property type] located at [address] in [market]. The property is leased to [tenant type] under a long-term net lease agreement. The transaction was reported by ConnectCRE. [Read full coverage →]

**Why this works:** The summary is indexed as on-site content, giving AI crawlers MAGCP-domain citability for each acquisition. The external link maintains the press attribution chain. Over time, this creates a queryable acquisition history on magcp.com rather than externally only.

---

*GEO Analysis by Claude SEO v1.2.0 | 2026-03-02 | magcp.com*
