"""Facebook / Messenger / Viber link previews: Open Graph + Twitter tags on every page.

Runs last (after stories.py). Share images live in assets/share/<key>-<lang>.jpg (1200x630),
made by tools/make_share.py. og:image and og:url must be absolute, so SITE is the public address.
"""
import re, html
from pathlib import Path

SITE = 'https://abtrow.pages.dev'
KEYS = {'united-kingdom', 'germany', 'hungary', 'thailand', 'singapore', 'vietnam', 'new-zealand', 'malaysia', 'canada'}
root = Path('dist')
for page in root.rglob('index.html'):
    rel = page.parent.relative_to(root).as_posix()
    rel = '' if rel == '.' else rel + '/'
    lang = 'my' if rel.startswith('my/') or rel == 'my/' else 'en'
    inner = rel[3:] if lang == 'my' else rel
    first = inner.split('/')[0]
    key = first.removeprefix('study-in-') if first.startswith('study-in-') and first.removeprefix('study-in-') in KEYS else ('stories' if first == 'student-preparation' else 'home')
    s = page.read_text()
    if 'property="og:title"' in s:
        continue
    title = re.search(r'<title>(.*?)</title>', s, re.S).group(1).strip()
    m = re.search(r'<meta name="description" content="(.*?)">', s, re.S)
    desc = html.unescape(m.group(1)) if m else ''
    desc = desc[:197] + '…' if len(desc) > 200 else desc
    img = f'{SITE}/share/{key}-{lang}.jpg'
    tags = (f'<meta property="og:type" content="website"><meta property="og:site_name" content="Abtrow Education">'
            f'<meta property="og:locale" content="{"my_MM" if lang == "my" else "en_GB"}">'
            f'<meta property="og:title" content="{html.escape(title, quote=True)}">'
            f'<meta property="og:description" content="{html.escape(desc, quote=True)}">'
            f'<meta property="og:url" content="{SITE}/{rel}">'
            f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image">')
    s = s.replace('</title>', '</title>' + tags, 1)
    page.write_text(s)
