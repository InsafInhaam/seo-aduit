import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import json

HEADERS = {"User-Agent": "SEO-Audit-Bot/1.0"}
IMAGE_SIZE_LIMIT_KB = 200
MAX_LINKS_PER_PAGE = 100


def fetch_html(url):
    r = requests.get(url, headers=HEADERS, timeout=15, allow_redirects=True)
    r.raise_for_status()
    return r.text, r.url, r.headers


def audit_page(url):
    html, final_url, headers = fetch_html(url)
    soup = BeautifulSoup(html, "lxml")

    report = {
        "url": final_url,
        "page_structure": {},
        "images": {},
        "links": {},
        "indexing": {},
        "open_graph": {},
        "schema": {},
        "technical": {},
    }

    # -------------------------
    # A. PAGE STRUCTURE
    # -------------------------
    h1s = soup.find_all("h1")
    report["page_structure"]["h1_count"] = len(h1s)
    report["page_structure"]["h2_to_h6_present"] = any(
        soup.find_all(tag) for tag in ["h2", "h3", "h4", "h5", "h6"]
    )

    title = soup.title.string.strip() if soup.title and soup.title.string else None
    report["page_structure"]["title"] = {
        "present": bool(title),
        "length": len(title) if title else 0,
    }

    meta_desc = soup.find("meta", attrs={"name": "description"})
    desc_content = meta_desc.get("content", "").strip() if meta_desc else ""
    report["page_structure"]["meta_description"] = {
        "present": bool(desc_content),
        "length": len(desc_content),
    }

    # -------------------------
    # IMAGES
    # -------------------------
    images = soup.find_all("img")
    missing_alt = []
    large_images = []
    broken_images = []

    for img in images:
        src = img.get("src")
        if not src:
            continue

        full_src = urljoin(final_url, src)

        if not img.get("alt"):
            missing_alt.append(full_src)

        try:
            r = requests.head(full_src, headers=HEADERS, timeout=10)
            if r.status_code >= 400:
                broken_images.append(full_src)

            size = int(r.headers.get("Content-Length", 0)) / 1024
            if size > IMAGE_SIZE_LIMIT_KB:
                large_images.append(
                    {"url": full_src, "size_kb": round(size, 1)})
        except Exception:
            broken_images.append(full_src)

    report["images"] = {
        "total": len(images),
        "missing_alt": missing_alt,
        "large_images": large_images,
        "broken_images": broken_images,
    }

    # -------------------------
    # LINKS
    # -------------------------
    links = soup.find_all("a", href=True)
    broken_links = []
    external_no_noopener = []

    internal_count = 0
    external_count = 0

    domain = urlparse(final_url).netloc

    for link in links:
        href = urljoin(final_url, link["href"])
        parsed = urlparse(href)

        try:
            r = requests.head(href, headers=HEADERS,
                              timeout=10, allow_redirects=True)
            if r.status_code >= 400:
                broken_links.append(href)
        except Exception:
            broken_links.append(href)

        if parsed.netloc == domain:
            internal_count += 1
        else:
            external_count += 1
            rel = link.get("rel", [])
            if "noopener" not in rel:
                external_no_noopener.append(href)

    report["links"] = {
        "total": len(links),
        "internal": internal_count,
        "external": external_count,
        "broken": broken_links,
        "external_without_noopener": external_no_noopener,
        "too_many_links": len(links) > MAX_LINKS_PER_PAGE,
    }

    # -------------------------
    # INDEXING SIGNALS
    # -------------------------
    robots_meta = soup.find("meta", attrs={"name": "robots"})
    report["indexing"]["noindex"] = (
        "noindex" in robots_meta.get("content", "").lower()
        if robots_meta
        else False
    )

    canonical = soup.find("link", rel="canonical")
    report["indexing"]["canonical"] = canonical.get(
        "href") if canonical else None

    robots_txt_url = f"{urlparse(final_url).scheme}://{domain}/robots.txt"
    try:
        r = requests.get(robots_txt_url, timeout=10)
        report["indexing"]["robots_txt_accessible"] = r.status_code == 200
    except Exception:
        report["indexing"]["robots_txt_accessible"] = False

    # -------------------------
    # OPEN GRAPH
    # -------------------------
    og_tags = ["og:title", "og:description", "og:image", "og:url"]
    og_data = {}

    for tag in og_tags:
        metas = soup.find_all("meta", property=tag)
        og_data[tag] = {
            "count": len(metas),
            "values": [m.get("content") for m in metas if m.get("content")],
        }

    report["open_graph"] = og_data

    twitter_card = soup.find("meta", attrs={"name": "twitter:card"})
    report["open_graph"]["twitter_card_present"] = bool(twitter_card)

    # -------------------------
    # SCHEMA
    # -------------------------
    schemas = soup.find_all("script", type="application/ld+json")
    schema_types = []

    for s in schemas:
        try:
            data = json.loads(s.string)
            if isinstance(data, dict):
                schema_types.append(data.get("@type"))
        except Exception:
            pass

    report["schema"] = {
        "json_ld_present": bool(schemas),
        "types_detected": list(set(schema_types)),
    }

    # -------------------------
    # TECHNICAL
    # -------------------------
    report["technical"] = {
        "https": final_url.startswith("https"),
        "html_size_kb": round(len(html.encode("utf-8")) / 1024, 1),
        "viewport_present": bool(
            soup.find("meta", attrs={"name": "viewport"})
        ),
        "lang_attribute": soup.html.get("lang") if soup.html else None,
    }

    return report


if __name__ == "__main__":
    url = input("Enter URL: ").strip()
    data = audit_page(url)

    with open("seo_audit.json", "w") as f:
        json.dump(data, f, indent=2)

    print("Audit complete. Saved as seo_audit.json")
