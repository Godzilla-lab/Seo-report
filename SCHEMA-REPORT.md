# MAG Capital Partners — Schema Markup Report
**URL:** https://www.magcp.com
**Generated:** 2026-03-02

---

## 1. Existing Schema Audit

| Type | Page(s) | Status | Issues |
|------|---------|--------|--------|
| Organization | Sitewide (Yoast) | ⚠️ Partial | Missing: foundingDate, email, @id anchor, structured PostalAddress |
| WebSite | Sitewide | ✅ Pass | SearchAction present |
| WebPage | All pages | ✅ Pass | datePublished + dateModified present |
| BreadcrumbList | All pages | ✅ Pass | Standard |
| Person | /team/ | ❌ MISSING | 26 team members — zero Person schema |
| FinancialService | /our-investments/ | ❌ MISSING | Core service type not declared |
| LocalBusiness | /connect/ | ❌ MISSING | Dallas office not structured |
| NewsArticle | /news/ | ❌ MISSING | Press items have no Article schema |

**Schema Quality Rating:**
- Coverage: 4 of ~9 applicable types = **Low**
- E-E-A-T Contribution: Zero Person schema for 26 professionals = **Critical Gap**
- Entity Graph Coherence: No @id cross-referencing = **Absent**
- AI Search Readiness: FinancialService + Person missing = **Not implemented**

---

## 2. Missing Schema Opportunities

| Type | Page | Priority | Impact |
|------|------|----------|--------|
| Person (26 members) | /team/ | **Critical** | Direct E-E-A-T signal — private equity credibility |
| FinancialService | /our-investments/ | High | Entity recognition for investment queries |
| LocalBusiness | /connect/ | High | Dallas map pack signals |
| Organization (enhanced) | Homepage | High | Fixes the E-E-A-T foundation |
| NewsArticle | /news/ (each item) | Medium | Article freshness + indexing signals |
| FAQPage | /faq/ (new page) | Medium | AI Overview / featured snippet capture |
| AboutPage | /our-approach/ | Low | Semantic page-type signal |

---

## 3. Ready-to-Use JSON-LD Snippets

### Implementation: Install WPCode plugin (free) → Code Snippets → Add New → HTML/JavaScript

---

### 3a. Organization (Enhanced — Homepage)

Replace or supplement Yoast's Organization output. Target: homepage `<head>`.

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://magcp.com/#organization",
  "name": "MAG Capital Partners",
  "alternateName": "MAGCP",
  "url": "https://magcp.com",
  "logo": {
    "@type": "ImageObject",
    "url": "https://magcp.com/wp-content/uploads/2024/12/logo_black.png",
    "width": 320,
    "height": 80
  },
  "description": "MAG Capital Partners is a Dallas-based private investment firm specializing in industrial net-leased real estate acquisitions, sale-leaseback transactions, and alternative investment fund management across the United States.",
  "foundingDate": "2015",
  "numberOfEmployees": {
    "@type": "QuantitativeValue",
    "value": 26
  },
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
  "areaServed": {
    "@type": "Country",
    "name": "United States"
  },
  "contactPoint": {
    "@type": "ContactPoint",
    "telephone": "+1-817-382-7954",
    "email": "contact@magcp.com",
    "contactType": "investor relations",
    "areaServed": "US",
    "availableLanguage": "English"
  },
  "sameAs": [
    "https://www.linkedin.com/company/mag-capital-partners",
    "https://twitter.com/magcapitalpartners",
    "https://www.youtube.com/@magcapitalpartners",
    "https://www.instagram.com/magcapitalpartners",
    "https://www.facebook.com/magcapitalpartners"
  ],
  "knowsAbout": [
    "Industrial net-leased real estate",
    "Sale-leaseback transactions",
    "Private equity fund management",
    "Commercial real estate investment",
    "Net lease REIT structures"
  ]
}
</script>
```

**Note:** Verify and update: logo URL, social profile URLs (exact handles), numberOfEmployees (26 named + any unlisted staff).

---

### 3b. Person Schema — Co-Founders & Key Principals

Add to /team/ page via WPCode (target: /team/ URL slug).

#### Dax T.S. Mitchell — Co-Founder & Principal

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://magcp.com/team/#dax-mitchell",
  "name": "Dax T.S. Mitchell",
  "url": "https://magcp.com/team/",
  "jobTitle": "Co-Founder & Principal",
  "description": "Co-Founder and Principal of MAG Capital Partners with 25 years of commercial real estate experience. Holds an active California Broker's License and serves on the board of the Bradley Nowell Family Foundation.",
  "worksFor": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  },
  "knowsAbout": [
    "Commercial Real Estate",
    "Industrial Real Estate",
    "Sale-Leaseback Transactions",
    "Private Equity",
    "Asset Management"
  ],
  "sameAs": ["https://www.linkedin.com/in/dax-mitchell"]
}
</script>
```

---

#### Andrew Gi — Co-Founder & Principal

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://magcp.com/team/#andrew-gi",
  "name": "Andrew Gi",
  "url": "https://magcp.com/team/",
  "jobTitle": "Co-Founder & Principal",
  "description": "Co-Founder of MAG Capital Partners. Holds CCIM and MAI designations. Architecture degree from UC Berkeley. Former MAI Appraiser specializing in complex commercial real estate valuations.",
  "hasCredential": [
    {
      "@type": "EducationalOccupationalCredential",
      "credentialCategory": "Professional Designation",
      "name": "CCIM"
    },
    {
      "@type": "EducationalOccupationalCredential",
      "credentialCategory": "Professional Designation",
      "name": "MAI"
    }
  ],
  "alumniOf": {
    "@type": "CollegeOrUniversity",
    "name": "University of California, Berkeley"
  },
  "worksFor": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  },
  "knowsAbout": [
    "Commercial Real Estate Valuation",
    "Industrial Real Estate",
    "Private Equity",
    "Sale-Leaseback Transactions"
  ],
  "sameAs": ["https://www.linkedin.com/in/andrew-gi"]
}
</script>
```

---

#### Neil Wahlgren — Partner, MAGCP Fund Management

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://magcp.com/team/#neil-wahlgren",
  "name": "Neil Wahlgren",
  "url": "https://magcp.com/team/",
  "jobTitle": "Partner, MAGCP Fund Management, LP",
  "description": "Partner at MAG Capital Partners overseeing fund management with 20+ years in operations and capital markets. Graduate of the United States Air Force Academy with 2,500 flight hours. MBA from Texas A&M University.",
  "alumniOf": [
    {
      "@type": "CollegeOrUniversity",
      "name": "United States Air Force Academy"
    },
    {
      "@type": "CollegeOrUniversity",
      "name": "Texas A&M University"
    }
  ],
  "worksFor": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  },
  "knowsAbout": [
    "Fund Management",
    "Capital Markets",
    "Private Equity",
    "Industrial Real Estate"
  ],
  "sameAs": ["https://www.linkedin.com/in/neil-wahlgren"]
}
</script>
```

---

#### Eric Wood — Senior Vice President, Acquisitions

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://magcp.com/team/#eric-wood",
  "name": "Eric Wood",
  "url": "https://magcp.com/team/",
  "jobTitle": "Senior Vice President, Acquisitions",
  "description": "SVP Acquisitions at MAG Capital Partners with $2.5B+ in commercial real estate transaction volume. Previously at STORE Capital (~$15B AUM). University of Washington graduate.",
  "worksFor": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  },
  "alumniOf": {
    "@type": "CollegeOrUniversity",
    "name": "University of Washington"
  },
  "knowsAbout": [
    "Commercial Real Estate Acquisitions",
    "Industrial Real Estate",
    "Net Lease Properties",
    "Transaction Management"
  ],
  "sameAs": ["https://www.linkedin.com/in/eric-wood-cre"]
}
</script>
```

---

#### Scott Word — Partner, Sword Industrial Partners

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://magcp.com/team/#scott-word",
  "name": "Scott Word",
  "url": "https://magcp.com/team/",
  "jobTitle": "Partner, Sword Industrial Partners",
  "description": "Partner at MAG Capital Partners and co-founder of Sword Industrial Partners (2024). Has led $1.7B+ in industrial and office acquisitions. Acquired approximately $325M in MTLI assets over 3.5 years.",
  "worksFor": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  },
  "knowsAbout": [
    "Industrial Real Estate",
    "Commercial Property Acquisitions",
    "Asset Management",
    "Real Estate Investment"
  ],
  "sameAs": ["https://www.linkedin.com/in/scott-word"]
}
</script>
```

**Note:** Repeat this Person schema pattern for all 26 team members. Required minimum fields: name, jobTitle, worksFor (@id reference to Organization), url. Add sameAs LinkedIn for each.

---

### 3c. FinancialService — /our-investments/

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FinancialService",
  "@id": "https://magcp.com/our-investments/#financialservice",
  "name": "MAG Capital Partners — Industrial Real Estate Investment Services",
  "url": "https://magcp.com/our-investments/",
  "description": "MAG Capital Partners provides private investment services focused on industrial real estate acquisitions, sale-leaseback transactions, and alternative investment fund management for accredited investors across the United States.",
  "provider": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  },
  "areaServed": {
    "@type": "Country",
    "name": "United States"
  },
  "serviceType": [
    "Industrial Real Estate Acquisitions",
    "Sale-Leaseback Transactions",
    "Private Equity Fund Management",
    "Asset Management",
    "Alternative Investments",
    "Industrial REIT Management"
  ],
  "audience": {
    "@type": "Audience",
    "audienceType": "Accredited Investors"
  }
}
</script>
```

---

### 3d. LocalBusiness — /connect/

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://magcp.com/connect/#localbusiness",
  "name": "MAG Capital Partners",
  "url": "https://magcp.com/connect/",
  "description": "MAG Capital Partners Dallas headquarters — private investment firm specializing in industrial real estate and alternative investments.",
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
  "email": "contact@magcp.com",
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
      "opens": "09:00",
      "closes": "17:00"
    }
  ],
  "parentOrganization": {
    "@type": "Organization",
    "@id": "https://magcp.com/#organization",
    "name": "MAG Capital Partners"
  }
}
</script>
```

**Note:** Verify geo coordinates exactly match 4020 Maple Ave Suite 525, Dallas TX 75219 using Google Maps before deploying.

---

### 3e. FAQPage — New /faq/ Page (Recommended)

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is MAG Capital Partners?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "MAG Capital Partners (MAGCP) is a Dallas, Texas-based private investment firm founded in 2015. The firm specializes in acquiring and managing American industrial net-leased real estate — warehouses, distribution centers, and manufacturing facilities — and investing in operating companies. MAGCP manages three institutional funds structured as REITs, making them eligible for self-directed IRA and retirement account investment."
      }
    },
    {
      "@type": "Question",
      "name": "What is industrial net-leased real estate?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Industrial net-leased real estate refers to commercial properties — including warehouses, distribution centers, and manufacturing facilities — leased to single tenants under net lease agreements. In a net lease, the tenant pays base rent plus some or all operating expenses (property taxes, insurance, maintenance), providing landlords with predictable, lower-management income streams."
      }
    },
    {
      "@type": "Question",
      "name": "Can I invest in MAG Capital Partners funds through an IRA?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. MAG Capital Partners structures its investment funds as REITs (Real Estate Investment Trusts), which qualify for investment through self-directed IRAs, solo 401(k)s, and other retirement accounts. Prospective investors should consult their retirement account custodian and a qualified financial advisor for eligibility requirements."
      }
    },
    {
      "@type": "Question",
      "name": "What funds does MAG Capital Partners currently manage?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "MAG Capital Partners manages three industrial real estate funds: Industrial Fund I (launched June 2022), Industrial Fund II (launched February 2023), and Industrial Fund III (launched Q1 2025). Each fund targets American industrial net-leased properties and is structured for qualified institutional and private investors."
      }
    },
    {
      "@type": "Question",
      "name": "Who are MAG Capital Partners' investment partners?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "MAG Capital Partners has completed joint venture transactions with Related Companies, Crystal Asset Management, and Sword Industrial Partners, among other institutional co-investors."
      }
    }
  ]
}
</script>
```

---

## 4. Implementation Instructions

### Option A: WPCode Plugin (Recommended — Free)
1. Install WPCode via WordPress Admin → Plugins → Add New
2. WPCode → Code Snippets → Add New
3. Title: e.g., "MAGCP — Person Schema — Dax Mitchell"
4. Type: HTML/JavaScript
5. Paste JSON-LD block
6. Location: Site-Wide Header (for global schema) OR use Smart Conditional Logic → Page URL contains → "team" (for page-specific)
7. Activate and save
8. Validate at: https://search.google.com/test/rich-results

### Option B: Yoast SEO Premium
Yoast Premium provides Schema Blocks for Gutenberg editor — drag and drop per page.

### Option C: functions.php (Developer)
```php
add_action('wp_head', function() {
    if (is_page('team')) {
        echo '<script type="application/ld+json">' . json_encode([
            // Person schema array
        ]) . '</script>';
    }
});
```

### Validation Steps After Deployment
1. Google Rich Results Test: https://search.google.com/test/rich-results
2. Schema.org Validator: https://validator.schema.org/
3. Monitor Google Search Console → Enhancements tab for errors
4. After 1–2 weeks: check for Knowledge Panel updates for key principals

### Implementation Priority Order
1. Person schema for all 26 team members on /team/
2. Enhanced Organization schema on homepage
3. LocalBusiness on /connect/
4. FinancialService on /our-investments/
5. FAQPage on new /faq/ page
6. NewsArticle on individual press posts (if created)
