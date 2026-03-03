# SEO Report

Full-site SEO audit tool and report generator for Claude Code.

---

## What's in here

- **Full audit reports** — technical SEO, content, schema, images, sitemap, performance, GEO (AI search)
- **PDF generator** — clean, professional audit PDFs ready to send to clients
- **Action plans** — prioritized fixes ranked by impact and effort
- **Schema library** — ready-to-use JSON-LD snippets for any site type
- **90-day strategy** — keyword targets, content roadmap, KPI tracking

## Run a full audit

Open Claude Code and run:

```bash
/seo audit https://yoursite.com
```

Covers 12 audit categories with parallel subagents. Outputs score 0–100 with prioritized action plan.

## Generate a PDF report

```bash
python3 generate_pdf_magcp.py
```

Outputs a clean, multi-section PDF ready for client delivery. No AI branding.

## Sample reports

- [`FULL-AUDIT-REPORT.md`](FULL-AUDIT-REPORT.md) — MAG Capital Partners (magcp.com) — Score: 44/100
- [`ACTION-PLAN.md`](ACTION-PLAN.md) — Prioritized fixes
- [`SCHEMA-REPORT.md`](SCHEMA-REPORT.md) — JSON-LD snippets
- [`GEO-ANALYSIS.md`](GEO-ANALYSIS.md) — AI search readiness
- [`SEO-STRATEGY.md`](SEO-STRATEGY.md) — 90-day roadmap

## License

MIT
