import re,json
from pathlib import Path
from html import escape
base='https://pages.invalid'
form='https://docs.google.com/forms/d/e/1FAIpQLSe1FFn11pQPsbmjucH_OSfwyMfJFQ-RCqFuWWo3_b0xaGpAJw/viewform'
def cta(label):return f'<a class="btn" href="{form}" target="_blank" rel="noopener noreferrer">{label}</a>'
data=json.load(open('visa.json'))
refs={k:v[2][:2] for k,v in data.items()}
refs['united-kingdom'].append(['UKVI documents','UKVI စာရွက်စာတမ်းများ','https://www.gov.uk/student-visa/documents-you-must-provide'])
refs['germany'].append(data['germany'][2][3])
refs['vietnam']=data['vietnam'][2][:3]
refs['singapore']=data['singapore'][2][:3]
refs['new-zealand']=[['Fee Paying Student Visa','ကျောင်းသားဗီဇာ','https://www.immigration.govt.nz/visas/fee-paying-student-visa/'],['Traveller declaration','ခရီးသည်ကြေညာချက်','https://www.travellerdeclaration.govt.nz/']]
for m,lang in enumerate(['','my/']):
 t=lambda a,b:(a,b)[m]
 root=Path('dist')/lang
 url='/'+lang+'student-preparation/'
 title=t('Student preparation stories','နိုင်ငံခြားပညာသင်ဖို့ ပြင်ဆင်ပုံများ')
 dest=''
 body=''
 for i,block in enumerate(Path('journeys.txt').read_text().strip().split('\n\n')):
  head,*lines=block.splitlines()
  key,en,mm=head.split('|')
  name=t(en,mm)
  sub,a,b,c,d,e,f=[x.split('|')[m] for x in lines]
  dest+=f'<a href="#{key}">{name}</a>'
  steps=''.join(f'<li>{x}</li>' for x in [a,b,c])
  def tick(x):return f'<label><input type="checkbox"><span>{x}</span></label>'
  docs='<h3>'+t('School application','ကျောင်းလျှောက်ရန်')+'</h3>'+tick(t('Passport, certificates, transcripts and required language results','ပတ်စပို့၊ အောင်လက်မှတ်၊ အမှတ်စာရင်းနဲ့ လိုအပ်တဲ့ ဘာသာစကားရလဒ်'))+tick(d)+'<h3>'+t('Immigration · if eligible','လျှောက်ခွင့်ရှိပါက ဗီဇာအတွက်')+'</h3>'+tick(e)+tick(f)
  links=''.join(f'<a href="{escape(x[2])}" target="_blank" rel="noopener noreferrer">{x[m]} ↗</a>' for x in refs[key])
  body+=f'<div class="chapter" id="{key}"><strong>0{i+1} &nbsp; / &nbsp; {name}</strong><h2>{sub}</h2><div class="split"><div><ol>{steps}</ol><div class="sources">{links}</div></div><div class="papers">{docs}</div></div><div class="finish">{cta(t("Ask Abtrow","ဆွေးနွေးရန်"))}<a href="#choose">{t("All destinations","နိုင်ငံများ")} ↑</a></div></div>'
 intro=t('Choose a country and follow a fictional student from course selection to enrolment or a change of plan. Tick the documents you have ready. Your school and immigration authority may request additional evidence, translations or certified copies. Check their latest instructions before paying.','နိုင်ငံရွေးပြီး သင်တန်းရွေးချိန်ကနေ ကျောင်းအပ်ချိန် သို့မဟုတ် အစီအစဉ်ပြောင်းချိန်အထိ စိတ်ကူးယဉ် ကျောင်းသားဥပမာတွေ ဖတ်ကြည့်ပါ။ အသင့်ဖြစ်တဲ့ စာရွက်တွေကို အမှန်ခြစ်ပါ။ ကျောင်းနဲ့ လူဝင်မှုရုံးက ထပ်ဆောင်းစာရွက်၊ ဘာသာပြန်နဲ့ အတည်ပြုမိတ္တူ တောင်းနိုင်လို့ ငွေမသွင်းမီ နောက်ဆုံးညွှန်ကြားချက် စစ်ပါ။')
 home=(root/'index.html').read_text()
 header=home[home.index('<header>'):home.index('</header>')+9].replace('class="lang" href="'+t('/my/','/')+'"','class="lang" href="'+t('/my/','/')+'student-preparation/"')
 footer=home[home.index('<footer'):]
 path=root/'student-preparation'
 path.mkdir(exist_ok=True)
 (path/'index.html').write_text(f'''<!doctype html><html lang="{t('en','my')}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Abtrow Myanmar</title><meta name="description" content="{intro}"><link rel="canonical" href="{base}{url}"><link rel="alternate" hreflang="my" href="{base}/my/student-preparation/"><link rel="alternate" hreflang="en" href="{base}/student-preparation/"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/stories.css"><body>{header}<main class="stories"><div id="choose"><section><strong>ABTROW &nbsp; / &nbsp; 17 DEC 2026</strong><h1>{title}</h1><p>{intro}</p><div class="choose">{dest}</div></section></div><section>{body}</section></main><script src="/stories.js"></script>{footer}''')
 for page in root.rglob('index.html'):
  if not m and page.is_relative_to('dist/my'):continue
  s=page.read_text()
  s=re.sub('<a [^>]*>(Talk to a counsellor|Ask Abtrow|ဆွေးနွေးမယ်|ဆွေးနွေးရန်)</a>',lambda r:cta(r[1]),s)
  if page.parent!=path:
   key=page.parent.name.removeprefix('study-in-')
   jump=url+('#'+key if key in refs and key!='thailand' else '')
   link=f'<a href="{jump}" style="display:inline-block;text-decoration:underline;font-weight:bold;line-height:2">{title} →</a>'
   s=s.replace('<footer id="contact"><aside>','<footer id="contact"><aside>'+link)
   banner='<div style="background:#ffedc2;color:#021438;text-align:center;padding:16px">'+link+' · '+t('Document checklists','စာရွက်စာတမ်းစာရင်း')+'</div>'
   if page.parent==root:s=s.replace('<section id="countries">',banner+'<section id="countries">')
   elif key in refs and key!='thailand':s=s.replace('<div class="visalinks" id="visa-links">',banner+'<div class="visalinks" id="visa-links">')
  page.write_text(s)
 sm=Path('dist/sitemap.xml')
 if base+url not in sm.read_text():sm.write_text(sm.read_text().replace('</urlset>',f'<url><loc>{base}{url}</loc></url></urlset>'))
