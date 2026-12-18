"""Write docs/sitemap.xml (every page, with its Myanmar/English pair) and docs/robots.txt pointing to it."""
from datetime import date
from pathlib import Path
BASE = 'https://abtrow.pages.dev'
D = Path('docs')
pages = sorted('/' + p.parent.relative_to(D).as_posix().strip('.').strip('/') + '/' for p in D.rglob('index.html'))
pages = [p.replace('//', '/') for p in pages if not p.startswith(('/ai/', '/share/', '/portal/', '/my/portal/', '/staff/'))]
today = date.today().isoformat()
def url(p):
    en = p[3:] if p.startswith('/my/') else p
    my = '/my' + en
    alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{q}"/>' for l, q in (('en', en), ('my', my)) if q.replace('//', '/') in pages)
    return f'<url><loc>{BASE}{p}</loc><lastmod>{today}</lastmod>{alt}</url>'
(D / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
                               + ''.join(url(p) for p in pages) + '</urlset>\n', encoding='utf8')
(D / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /staff/\nSitemap: {BASE}/sitemap.xml\n', encoding='utf8')
print('sitemap:', len(pages), 'pages')
