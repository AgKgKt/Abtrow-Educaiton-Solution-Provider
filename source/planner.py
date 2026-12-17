from pathlib import Path
import re
for lang in ('','my/'):
 root=Path('dist')/lang
 f=root/'index.html'
 s=f.read_text()
 start=s.index('<section id="budget">')
 end=s.index('</section>',start)
 s=s[:start]+'<section id="budget"><h2>'+('ပထမနှစ် ကုန်ကျစရိတ်တွက်မယ်' if lang else 'First-year cost planner')+'</h2>'+s[end:]
 s=s.replace('<body>','<link rel="stylesheet" href="/costs.css"><body>').replace('<script src="/app.js"></script>','<script src="/app.js"></script><script src="/costs.js"></script>')
 f.write_text(s)
 for folder in root.glob('study-in-*'):
  country=folder.name[9:]
  for p in folder.rglob('index.html'):
   s=p.read_text().replace('/'+lang+'#budget','/'+lang+'?country='+country+'#budget')
   p.write_text(s)
   if country not in ['thailand','hungary']:
    jump='<a class="costjump" href="/'+lang+'?country='+country+'#budget">'+('ပထမနှစ် စရိတ်တွက်ရန်' if lang else 'Estimate first-year costs')+' →</a>'
    p.write_text(s.replace('</section></div>',''+jump+'</section></div>',1))
