# SEO Audit Tool

## SEO Audit Tool Features

## 1. Input & Scope Control

- Website URL input (single page or homepage by default)
- Automatic redirect handling (http → https, www ↔ non-www)
- Canonical final URL detection
- Timestamped audit run
- Manual re-run option

---

## 2. Page Structure & On-Page SEO

- H1 count (0 / 1 / multiple)
- H1 text extraction
- H2–H6 presence check
- Title tag presence
- Title tag character length check
- Meta description presence
- Meta description character length check
- Duplicate title detection (same page only – no crawling)
- Duplicate meta description detection (same page only)

---

## 3. Content Signals (Basic, Honest)

- Visible text word count
- Thin content flag (below threshold)
- Presence of strong tags (`<strong>`, `<em>`)
- Internal anchor text presence
- Multiple H1 misuse flag

(No keyword stuffing nonsense. Keep it clean.)

---

## 4. Images Audit

- Total image count
- Images missing `alt` attribute
- Empty `alt` attributes
- Broken image URLs (4xx / 5xx)
- Large images based on file size
- Image file format detection (jpg, png, webp, svg)
- Decorative image detection (`role="presentation"` where applicable)

---

## 5. Links Audit

- Total links count
- Internal links count
- External links count
- Broken internal links
- Broken external links
- External links missing `rel="noopener"`
- External links missing `rel="noreferrer"`
- No-follow vs follow link count
- Excessive links per page flag

---

## 6. Indexing & Crawl Signals (Public Data Only)

- Meta robots `noindex` detection
- Meta robots `nofollow` detection
- Canonical tag presence
- Canonical self-reference check
- Multiple canonical tags detection
- Robots.txt availability
- Homepage blocked by robots.txt (basic check)
- Sitemap.xml availability

---

## 7. Open Graph & Social Meta

- `og:title` presence
- `og:description` presence
- `og:image` presence
- `og:url` presence
- Duplicate OG tags detection
- Invalid OG image URL detection
- Twitter card meta presence
- Twitter card type validation (basic)

---

## 8. Structured Data (Schema)

- JSON-LD presence detection
- Schema syntax validation
- Schema type detection:

  - Organization
  - WebSite
  - Article
  - Product

- Multiple schema blocks detection
- Missing required fields (basic, non-AI)
- Invalid JSON-LD flag

---

## 9. Technical SEO Basics

- HTTPS usage check
- Mixed content detection (http assets on https)
- HTML page size (KB)
- GZIP / Brotli compression header check
- Viewport meta tag presence
- Language attribute `<html lang="">`
- Charset meta detection
- Favicon presence

---

## 10. Performance (Phase 2 – Optional)

- HTML response time
- Total page weight (HTML only)
- External JS count
- External CSS count

(PageSpeed API comes later — don’t mix phases.)

---

## 11. Index Visibility (Public Search Signals)

- Domain visibility via `site:` search (manual or explained)
- Indexed pages presence indicator
- Clear disclaimer about limitations
- Recommendation to connect Google Search Console

---

## 12. Scoring & Severity System (Critical)

- Issue severity levels:

  - Critical
  - Medium
  - Low

- Issue count per category
- No fake “SEO score”
- Action-based issue descriptions

---

## 13. Report Generation

- JSON audit output
- PDF report generation
- Clean, branded layout
- Executive summary section
- Detailed issue breakdown
- Client-friendly explanations
- Technical appendix
- Legal disclaimer

---

## 14. UI / UX (Minimal but Professional)

- URL input form
- Audit progress indicator
- Download PDF button
- Mobile-friendly layout
- White-label support (logo, colors)

---

## 15. Future Integrations (Explicitly Marked)

- Google Search Console integration
- PageSpeed Insights API
- Keyword research module
- Rank tracking
- Competitor comparison

---

## Setup & Configurations

### Step 1: Navigate to the traffic controller directory

```bash
cd seo-audit
```

---

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

---

### Step 3: Activate the virtual environment

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows (Command Prompt / PowerShell)**

```bash
venv\Scripts\activate
```

---

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

---

### Step 5: Run the traffic controller

```bash
python3 seo_audit.py
```

- Or

```bash
python seo_audit.py
```
