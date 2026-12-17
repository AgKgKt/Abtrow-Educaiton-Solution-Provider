"""Rebuild docs from source with Python 3.10+ and no third-party packages."""
import argparse, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from urllib.parse import urlsplit
root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--url',default='',help='Public HTTPS site URL including any repository path')
base=args.parse_args().url.rstrip('/')
u=urlsplit(base)
if base and (u.scheme!='https' or not u.hostname or u.username or u.query or u.fragment or re.search(r'[<>"\s&]',base)):
    args.error('Use a public HTTPS URL without credentials, query or fragment')
marker='https://pages.invalid'
docs=root/'docs'
with tempfile.TemporaryDirectory() as tmp:
    src=Path(tmp)/'source'
    shutil.copytree(root/'source',src)
    subprocess.run([sys.executable,'-B','-X','utf8','finder.py'],cwd=src,check=True)
    out=src/'dist'
    shutil.copytree(src/'assets',out,dirs_exist_ok=True)
    for p in out.rglob('*.html'):
        prefix='../' * len(p.parent.relative_to(out).parts) or './'
        s=p.read_text(encoding='utf8')
        s=re.sub(r'((?:href|src)="?)/(?!/)',lambda m:m[1]+prefix,s)
        s=s.replace(marker+'/',base+'/' if base else prefix)
        p.write_text(s,encoding='utf8')
    for p in out.glob('*.css'):
        p.write_text(p.read_text(encoding='utf8').replace('url(/','url(./'),encoding='utf8')
    if base:
        for p in [out/'robots.txt',out/'sitemap.xml']:
            p.write_text(p.read_text(encoding='utf8').replace(marker,base),encoding='utf8')
    else:
        (out/'sitemap.xml').unlink()
        (out/'robots.txt').write_text('User-agent: *\nAllow: /\n',encoding='utf8')
    (out/'.nojekyll').touch()
    if (docs/'CNAME').exists():
        shutil.copyfile(docs/'CNAME',out/'CNAME')
    subprocess.run([sys.executable,'-B',str(root/'verify.py'),str(out)],check=True)
    if docs.exists():
        if not (docs/'.nojekyll').exists():raise SystemExit('Unrecognised docs folder. Back it up before replacing.')
        shutil.rmtree(docs)
    shutil.copytree(out,docs)
