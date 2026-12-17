from pathlib import Path
from html import escape as esc
from urllib.parse import quote
import json,re
levels=['Foundation','Top-up','UG','PG','PhD']
base='https://pages.invalid'
def a(u,label,c=''):return f'<a class="{c}" href="{esc(u)}">{esc(str(label))}</a>'
def t(en,my):return my if m else en
slug="study-in-germany/"
def source(key,label):return a(R[key],label)
def opts(key,label,items):
 return '<label>'+label+f'<select id="{key}"><option value="">'+t('All','အားလုံး')+'</option>'+''.join(f'<option value="{v}">{s}</option>' for v,s in items.items())+'</select></label>'
for m in [0,1]:
 home='/my/' if m else '/'; path=home+slug; folder=Path('dist'+path)
 src=(folder/'index.html').read_text()
 nav='<header>'+src.split('<header>')[1].split('</header>')[0]+'</header>'
 foot='<footer'+src.split('<footer')[1]
 go=t('View profile','ကျောင်းအကြောင်း')
 compare=t('Compare','နှိုင်းယှဉ်ရန်')
 def write(code,head,desc,content):
  suffix=slug+(code+'/' if code else '')
  metadata=''.join(f'<link rel="alternate" hreflang="{lang}" href="{base}{prefix}{suffix}">' for lang,prefix in [('en','/'),('my','/my/')])
  dest=folder/code;dest.mkdir(exist_ok=True)
  pageNav=nav.replace(slug,suffix)
  (dest/'index.html').write_text(f'<!doctype html><html lang="{t("en","my")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(head)} | Abtrow Myanmar</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{base}{home}{suffix}">{metadata}<link rel="icon" href="/logo.jpg"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/finder.css"><link rel="stylesheet" href="/uk.css"><link rel="stylesheet" href="/de.css"></head><body>{pageNav}<main class="hu uk de">{content}</main>{foot}')
 def hero(back,label,h,sub):
  return f'<div class="sky"><section>{a(back,label)}<h1>{esc(h)}</h1><p>{esc(sub)}</p></section></div>'
 def enquiry(n):
  return a('mailto:ab4trow@gmail.com?subject='+quote('Germany study planning | '+n)+'&body='+quote(t('Please help me check my intended course, study level and current restrictions before I make any payment.','ငွေမပေးမီ သင်တန်း၊ အတန်းအဆင့်နဲ့ လက်ရှိကန့်သတ်ချက်တွေကို စစ်ဆေးပေးပါ။')),t('Ask Abtrow','ဆွေးနွေးရန်'),'btn')
 title=t('Germany university finder','ဂျာမနီ တက္ကသိုလ်ရှာရန်')
 intro=t('Compare 27 universities, campuses and pathway providers in Germany. Select two or three to compare their courses.','ဂျာမနီရှိ တက္ကသိုလ်၊ ကျောင်းခွဲနဲ့ အကြိုသင်တန်း ၂၇ ခုထဲက နှစ်ခု သို့မဟုတ် သုံးခု ရွေးပြီး နှိုင်းယှဉ်ပါ။')
 h=hero(home+'#countries',t('Destinations','နိုင်ငံများ'),title,intro)+'<section id="directory">'
 h+='<div class="quick">'+a('#checks',t('Recognition and funding','အသိအမှတ်ပြုမှုနဲ့ ငွေကြေး'))+a('#find',t('Jump to universities ↓','ကျောင်းစာရင်းသို့ ↓'))+'</div>'
 h+='<h2 id="checks">'+t('Before you apply','မလျှောက်မီ စစ်ဆေးရန်')+'</h2><div class="guides">'
 for key,heading,body,url in [
 ('anabin',t('Check your qualifications','ပညာအရည်အချင်း စစ်ဆေးရန်'),t('Look up your school certificate, university or degree by country. For a Myanmar school certificate, check whether you may need preparatory study. The university decides admission.','နိုင်ငံအလိုက် အထက်တန်းအောင်လက်မှတ်၊ တက္ကသိုလ်နဲ့ ဘွဲ့ကို ရှာပါ။ မြန်မာအထက်တန်းအောင်လက်မှတ်နဲ့ အကြိုတန်း လိုမလို စစ်ကြည့်ပါ။ ဝင်ခွင့်ကို တက္ကသိုလ်က ဆုံးဖြတ်ပါတယ်။'),'https://anabin.kmk.org/'),
 ('ZAB',t('When you need a statement','ဘွဲ့အဆင့် အတည်ပြုစာ'),t('A Statement of Comparability explains how a completed foreign university degree compares with a German qualification. Ask the organisation requesting proof whether you need one before paying. It does not grant admission.','နိုင်ငံခြားတက္ကသိုလ်ဘွဲ့က ဂျာမနီရဲ့ ဘယ်ပညာရေးအဆင့်နဲ့ ညီမျှသလဲဆိုတာ ဖော်ပြတဲ့စာပါ။ ငွေမပေးမီ သက်ဆိုင်ရာဌာနကို လိုမလို မေးပါ။ ကျောင်းဝင်ခွင့်စာ မဟုတ်ပါ။'),'https://zab.kmk.org/en/statement-comparability'),
 ('Sperrkonto',t('Blocked account','လစဉ် ထုတ်ယူနိုင်တဲ့ ငွေစာရင်း'),t('One way to prove living costs for a study visa. You deposit funds in advance and can withdraw only a set amount each month. Budget separately for tuition and bank fees.','ကျောင်းသားဗီဇာအတွက် နေထိုင်စရိတ်ရှိကြောင်း ပြနိုင်တဲ့ နည်းတစ်ခုပါ။ ကြိုသွင်းထားတဲ့ငွေကို လစဉ် သတ်မှတ်ပမာဏအထိ ထုတ်နိုင်ပါတယ်။ ကျောင်းလခနဲ့ ဘဏ်ခ သီးခြားတွက်ပါ။'),'https://www.auswaertiges-amt.de/en/visa-service/visabestimmungen-node/sperrkonto-seite')]:
  h+=f'<div><strong>{key}</strong><h3>{heading}</h3><p>{body}</p>'+a(url,key+' ↗')+'</div>'
 h+='</div><div class="alert"><strong>2026 · €11,904 / '+t('year','နှစ်')+' · €992 / '+t('month','လ')+'</strong><p>'+t('For students admitted to study in Germany. A qualifying scholarship or formal declaration of commitment may also count. Before transferring money, check the amount for your visa type and year with the German mission.','ဂျာမနီမှာ ကျောင်းဝင်ခွင့်ရပြီးသူများအတွက် ဖြစ်ပါတယ်။ သတ်မှတ်ချက်ပြည့်မီတဲ့ ပညာသင်ဆု သို့မဟုတ် တရားဝင် ငွေကြေးတာဝန်ယူစာကိုလည်း လက်ခံနိုင်ပါတယ်။ ငွေမလွှဲမီ လျှောက်မယ့်နှစ်နဲ့ ဗီဇာအမျိုးအစားအတွက် လိုအပ်ငွေကို သံရုံးမှာ စစ်ပါ။')+'</p>'+a('https://www.make-it-in-germany.com/en/visa-recognition/visa-types/studying','Make it in Germany ↗')+' · '+a('https://rangun.diplo.de/mm-en','German Embassy Yangon ↗')+'</div>'
 data=json.load(open('de.json'))
 subjects=dict(zip('bcaesp',t(['Business & finance','Computing & AI','Media & design','Engineering','International relations','Preparation'],['စီးပွားရေးနှင့် ဘဏ္ဍာရေး','ကွန်ပျူတာနှင့် AI','မီဒီယာနှင့် ဒီဇိုင်း','အင်ဂျင်နီယာ','နိုင်ငံတကာဆက်ဆံရေး','အကြိုသင်တန်း'])))
 focus={'A':t('Applied study','လက်တွေ့ဘာသာရပ်'),'R':t('Research','သုတေသန'),'P':t('Preparation','အကြိုသင်တန်း')}
 cards=[]
 for code,name,city,raw,url in data:
  routes={};rows=summary=''
  for r in raw.split(';'):
   level=next(k for k in levels if r.startswith(k));key=r[len(level)];course=r[len(level)+1:]
   routes.setdefault(level,[]).append(key)
   rows+=f'<div><b>{level}</b><div>{esc(course)}</div></div>'
   if course not in summary:summary+=(' · ' if summary else '')+course
  f='P' if 'Foundation' in routes else 'R' if 'PhD' in routes else 'A'
  note={'P':t('Which degrees accept this pathway, and what grades and language scores do I need to progress?','ဒီအကြိုတန်းပြီးရင် ဘယ်ဘွဲ့တွေ ဆက်တက်နိုင်လဲ။ အမှတ်နဲ့ ဘာသာစကားအဆင့် ဘယ်လောက်လိုလဲ။'),'R':t('Which supervisor works on my topic? Ask about the proposal and funding deadline.','မိမိသုတေသနအတွက် ကြီးကြပ်သူ၊ သုတေသနအဆိုပြုလွှာနဲ့ ရန်ပုံငွေလျှောက်ရက်ကို မေးပါ။'),'A':t('Ask which modules include a company project or internship and whether German is required.','ကုမ္ပဏီပရောဂျက် သို့မဟုတ် အလုပ်သင်ပါတဲ့ ဘာသာရပ်တွေနဲ့ ဂျာမန်ဘာသာ လိုမလို မေးပါ။')}[f]
  if code in ['bsbi','eu','icn','nec','aber-berlin','schiller']:note=t('Ask for the exact qualification, awarding institution and country in writing before paying a deposit.','စရံမပေးမီ ဘွဲ့အမည်၊ ဘွဲ့ပေးမယ့်ကျောင်းနဲ့ နိုင်ငံကို စာဖြင့် အတည်ပြုခိုင်းပါ။')
  if code=='arden':note=t('For top-up entry, send your HND transcript and module descriptions for individual credit assessment.','Top-up အတွက် HND အမှတ်စာရင်းနဲ့ ဘာသာရပ်အသေးစိတ်ကို ပို့ပြီး ခရက်ဒစ် စစ်ဆေးခိုင်းပါ။')
  link=path+code+'/'
  logo=f'<img class="schoolmark" src="/{code}.webp" alt="">' if code in ('lancaster','whitecliffe') else ''
  detail=hero(path,title,name,city+' · '+focus[f])+'<section class="profile">'+logo+'<h2>'+t('Study routes','ပညာသင်လမ်းကြောင်းများ')+'</h2><div class="routes">'+rows+'</div><h2>'+t('Questions for admissions','ဝင်ခွင့်ဌာနကို မေးရန်')+'</h2><p>'+note+'</p><p>'+t('Confirm the teaching campus, language, degree provider, intake and total fees for your chosen course.','ရွေးထားတဲ့သင်တန်းရဲ့ ကျောင်းခွဲ၊ သင်ကြားမယ့်ဘာသာစကား၊ ဘွဲ့ပေးအဖွဲ့၊ အတန်းဖွင့်ချိန်နဲ့ စုစုပေါင်းကျောင်းလခကို အတည်ပြုပါ။')+'</p><div class="actions">'+a(url,t('Programme information ↗','သင်တန်းအချက်အလက် ↗'),'btn')+enquiry(name)+a(path+'#checks','anabin · ZAB · Sperrkonto')+'</div></section>'
  write(code,name+' · '+title,summary,detail)
  tags=''.join('<span>'+k+'</span>' for k in routes)
  search=' '.join([code,name,city,summary,*routes,*[subjects[x] for v in routes.values() for x in v],{'cbs':'CBS International Business School','icn':'ICN Creative Business School','arden':'HND','mdh':'Media Design University'}.get(code,'')])
  cards.append(f'<article class="uni" data-note="{esc(note)}" data-routes="{esc(json.dumps(routes))}" data-focus="{f}" data-nation="{city}" data-search="{esc(search)}"><div class="place">{city} · {focus[f]}</div><h3>{a(link,name)}</h3><p>{esc(summary)}</p><div class="tags">{tags}</div><div class="actions">{a(link,go,"btn")}<label><input class="pick" type="checkbox" aria-label="{compare} {esc(name)}"> {compare}</label></div></article>')
 h+='<h2 id="find">'+t('Find your study route','ပညာသင်လမ်းကြောင်း ရှာပါ')+'</h2>'
 h+='<form id="filters"><label>'+t('University, city or course','ကျောင်း၊ မြို့၊ သင်တန်း')+'<input id="q" type="search" placeholder="UE, Berlin, MBA…"></label>'
 h+=opts('level',t('Study level','ပညာရေးအဆင့်'),dict(zip(levels,t(['Foundation','Top-up','UG · Undergraduate','PG · Postgraduate','PhD · Doctoral'],['Foundation · အကြို','Top-up · ဘွဲ့ဆက်တက်ရန်','UG · ဘွဲ့ကြို','PG · ဘွဲ့လွန်','PhD · ပါရဂူ']))))
 h+=opts('subject',t('Subject','ဘာသာရပ်'),subjects)+opts('focus',t('Study focus','သင်ယူမှုပုံစံ'),focus)+opts('nation',t('Location','နေရာ'),{x:x for x in sorted(set(d[2] for d in data))})+'</form>'
 h+='<p class="note">'+t('Filters show selected examples. Check the exact campus, awarding body and current intake before applying. Search German institutions in ','သင်တန်းနမူနာများသာ ဖော်ပြထားပါတယ်။ မလျှောက်မီ ကျောင်းခွဲ၊ ဘွဲ့ပေးအဖွဲ့နဲ့ အတန်းဖွင့်ချိန်ကို စစ်ပါ။ ဂျာမန်ကျောင်းများကို ဒီမှာ ရှာပါ။ ')+a('https://www.hochschulkompass.de/en/','Hochschulkompass ↗')+'</p>'
 h+='<div class="row tools"><strong id="count" aria-live="polite"></strong><button id="clear">'+t('Reset filters','ပြန်စမယ်')+'</button><button id="compare" disabled>'+compare+'</button></div><p id="empty" hidden>'+t('No examples match. Clear a filter or search by university.','ကိုက်ညီတဲ့နမူနာ မရှိပါ။ ရွေးချယ်မှု လျှော့ပြီး ပြန်ရှာပါ။')+'</p>'
 h+='<dialog><button id="close">'+t('Close comparison','ပိတ်ရန်')+'</button><div id="comparison"></div></dialog><div id="schools">'+''.join(cards)+'</div></section>'
 h+='<script src="/de.js"></script>'
 write('',title,intro,h)
 front=Path('dist'+home+'index.html')
 s=front.read_text()
 if title not in s:s=s.replace('<p class="shortcut">', '<p class="shortcut">'+a(path,title)+' · ')
 front.write_text(s)
Path('dist/sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+'/'+(f.parent.relative_to('dist').as_posix()+'/' if f.parent!=Path('dist') else '')+'</loc></url>' for f in sorted(Path('dist').rglob('index.html')))+'</urlset>')
