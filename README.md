# Free Live DNS MX-Verified B2B SaaS & AI Leads (2026 Sample CSV + Python Verifier)

![Live DNS MX-Verified US & UK B2B SaaS Leads Preview](preview_verified_leads.png)

> **0% Dead Domains · Live DNS MX Verified · Direct CSV Import Ready for Instantly, Smartlead, Lemlist, HubSpot, Clay & Google Sheets.**

This repository contains:
1. **`sample_25_verified_b2b_saas_leads_2026.csv`** — 25 US & UK B2B software/AI company domains with a live DNS MX record and verified contact email checked on `2026-12-13` (placeholder `555` phones & internal devsecops/noreply addresses scrubbed).
2. **`verify_mx.py`** — Lightweight Python `dnspython` script to check any domain list for live MX records and tag mail providers (`Google Workspace`, `Microsoft 365`, `Proofpoint`, `Custom MX`) before you pay for enrichment or send cold emails.

---

## Real Benchmark Data (268 US & UK B2B SaaS / AI Domains)

Across 4 hubs (**San Francisco, New York, Austin, and London**), running async Python + live DNS MX checks cost **$0.0145** in cloud compute. Mail provider breakdown (sums to 100%):

| Mail Provider | Count (of 268) | Share |
| :--- | :---: | :---: |
| **Google Workspace** | 244 | **91.0%** |
| **Microsoft 365** | 11 | **4.1%** |
| **Custom / Self-Hosted MX** | 11 | **4.1%** |
| **Proofpoint** | 2 | **0.7%** |

*Additional deliverability note: **243 of the 268 domains (90.7%)** carried a same-domain MX-verified email address (`HIGH` deliverability tag).*

---

## Get More Verified Leads (Zero Subscription)

| Option | What You Get | Price | Link |
| :--- | :--- | :---: | :--- |
| **Free 25-Lead Sample CSV** | 25 live MX-verified US/UK B2B SaaS leads (Gumroad `$0` download) | **`$0+`** | [Download Free on Gumroad](https://flybear.gumroad.com/l/free-25-verified-b2b-saas-leads-2026) |
| **Full 257-Lead Clean Dataset (CSV)** | 257 scrubbed US & UK B2B SaaS/AI leads (0 `555` phones, 7-day refund guarantee) | **`$9`** *(code `LAUNCH9`, reg. `$19`)* | [Get 257 Leads Pack ($9)](https://flybear.gumroad.com/l/verified-b2b-saas-leads-2026/LAUNCH9) |
| **Custom Industry + City API / MCP** | Pull unlimited MX-verified leads by keyword + city (`$0` on empty/bounced) | **`$1.90 / 1,000`** *(fits `$5/mo` free tier)* | [Run B2B Leads Finder on Apify](https://apify.com/flymilkbear/b2b-leads-finder-apollo-alternative) |
| **0.3s Browser Live DNS MX Checker** | Test any domain in your browser with zero login + Claude/Cursor MCP setup | **Free** | [Open Live MX Checker](https://flymilkbear.com/mcp/) |

### More Cost-Capped B2B & E-Commerce Actors by FlyMilkBear
- **Shopify Store Analyzer (`$4.50/1K` · 35+ Apps, Pricing & MX Emails):** https://apify.com/flymilkbear/shopify-store-analyzer-apps-mx-emails
- **UK Companies House Scraper (`$4.00/1K` · Active Directors & SIC, No API Key):** https://apify.com/flymilkbear/uk-companies-house-b2b-leads-mx-scraper
- **German & DACH Impressum Scraper (`$3.90/1K` · CEO, HRB, VAT ID & MX):** https://apify.com/flymilkbear/german-dach-impressum-b2b-leads-scraper
- **30s Video Walkthrough:** https://youtu.be/S9y-cReAFWE

---

## Quick Start: Run the Live DNS MX Verifier Locally

```bash
pip install dnspython
python3 verify_mx.py sample_25_verified_b2b_saas_leads_2026.csv
```

### Example Output
```text
abacum.ai            | MX=TRUE  | Google Workspace
ad.army              | MX=TRUE  | Google Workspace
algolia.com          | MX=TRUE  | Google Workspace
altair-health.com    | MX=TRUE  | Microsoft 365
```

---

## Connect Directly to Claude Code, Cursor, ChatGPT (MCP) & n8n

```bash
claude mcp add --transport http flymilkbear-leads-finder \
  "https://mcp.apify.com/?actors=flymilkbear/b2b-leads-finder-apollo-alternative" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

- **MCP Hub & 0.3s Live MX Tool:** https://flymilkbear.com/mcp/
- **Open-Source n8n Workflows:** https://github.com/flymilkbearman/cost-capped-apify-n8n-workflows
- **Glama Verified MCP Connector (`Healthy`):** https://glama.ai/mcp/connectors/io.github.flymilkbearman/flymilkbear-b2b-data-mcp

## License
MIT License — free to use `verify_mx.py` and the 25-row sample CSV in your own outreach, n8n, or Python workflows.
