from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote
import re,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'docs'
pages=list(root.rglob('*.html'))
ids={}
links=[]
class Scan(HTMLParser):
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if 'id' in d: ids[file].add(d['id'])
        for key in ('src','href','action'):
            if d.get(key):links.append((file,d[key]))
for file in pages:
    ids[file]=set()
    Scan().feed(file.read_text(encoding='utf8'))
for file in root.glob('*.css'):
    for url in re.findall(r'url\([\'"]?([^\'")]+)',file.read_text(encoding='utf8')):
        links.append((file,url))
errors=set()
n=0
for file,url in links:
    if urlsplit(url).scheme:continue
    n+=1
    dest=urlsplit(urljoin('/test-repo/'+file.relative_to(root).as_posix(),url))
    if not dest.path.startswith('/test-repo/'):
        errors.add('Outside repository '+url)
        continue
    path=root/unquote(dest.path[11:])
    if path.is_dir():path=path/'index.html'
    if not path.is_file():errors.add(str(path))
    elif dest.fragment and unquote(dest.fragment) not in ids.get(path,set()):errors.add(str(path)+'#'+dest.fragment)
if errors:raise SystemExit('\n'.join(sorted(errors)[:15]))
print(len(pages),'pages and',n,'local links and asset references verified')
