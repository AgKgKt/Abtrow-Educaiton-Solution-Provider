"""Check every external link on the site. Run weekly by .github/workflows/check-links.yml.

    python3 tools/check_links.py            # from the project folder (docs/ must exist)

Exits with an error (and GitHub emails you) if any link is broken.
"""
import concurrent.futures, pathlib, re, sys, urllib.error, urllib.request

DOCS = pathlib.Path("docs")
# Sites that block automatic checks; they are skipped, not reported.
SKIP = ("facebook.com", "m.me", "docs.google.com/forms", "t.me", "viber://")

links = {}
for f in DOCS.rglob("*.html"):
    for url in re.findall(r'href="(https?://[^"#\s]+)', f.read_text("utf-8")):
        url = url.replace("&amp;", "&")
        if not any(s in url for s in SKIP):
            links.setdefault(url, f.parent.relative_to(DOCS).as_posix() or "/")
for f in DOCS.glob("*.js"):
    for url in re.findall(r'"(https?://[^"\s]+)"', f.read_text("utf-8")):
        if not any(s in url for s in SKIP):
            links.setdefault(url.split("#")[0], f.name)

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; AbtrowLinkCheck/1.0)", "Accept": "*/*"}

def check(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25) as r:
                return url, r.status
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405, 429, 501):
                continue          # some sites refuse HEAD; retry with GET
            return url, e.code
        except Exception as e:
            if method == "HEAD":
                continue
            return url, type(e).__name__
    return url, "unknown"

with concurrent.futures.ThreadPoolExecutor(8) as ex:
    results = sorted(ex.map(check, links))

# 401/403/429 usually mean "robots not welcome", not a dead page
broken = [(u, s) for u, s in results if s not in (200, 401, 403, 429)]
print(f"Checked {len(results)} links: {len(broken)} broken")
for u, s in broken:
    print(f"- [{s}] {u}   (first seen on {links[u]})")
sys.exit(1 if broken else 0)
