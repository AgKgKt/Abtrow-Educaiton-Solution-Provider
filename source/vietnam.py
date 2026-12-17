from pathlib import Path
from html import escape as esc
from urllib.parse import quote
import json,re
levels=['Foundation','Associate','UG','PG','PhD']
base='https://pages.invalid'
def a(u,label,c=''):return f'<a class="{c}" href="{esc(u)}">{esc(str(label))}</a>'
def t(en,my):return my if m else en
slug="study-in-vietnam/"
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
  (dest/'index.html').write_text(f'<!doctype html><html lang="{t("en","my")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(head)} | Abtrow Myanmar</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{base}{home}{suffix}">{metadata}<link rel="icon" href="/logo.jpg"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/finder.css"><link rel="stylesheet" href="/uk.css"><link rel="stylesheet" href="/de.css"><link rel=stylesheet href=/vn.css></head><body>{pageNav}<main class="hu uk de vn">{content}</main>{foot}')
 def hero(back,label,h,sub):
  return f'<div class="sky"><section>{a(back,label)}<h1>{esc(h)}</h1><p>{esc(sub)}</p></section></div>'
 def enquiry(n):
  return a('mailto:ab4trow@gmail.com?subject='+quote('Vietnam study planning | '+n)+'&body='+quote(t('Please help me check my intended course, study level and current restrictions before I make any payment.','ငွေမပေးမီ သင်တန်း၊ အတန်းအဆင့်နဲ့ လက်ရှိကန့်သတ်ချက်တွေကို စစ်ဆေးပေးပါ။')),t('Ask Abtrow','ဆွေးနွေးရန်'),'btn')
 title=t('Study in Vietnam','ဗီယက်နမ်မှာ ပညာသင်ကြမယ်')
 intro=t('Explore English-taught courses near home, from a first qualification in Hue to postgraduate study in Ho Chi Minh City.','မြန်မာနိုင်ငံနဲ့ နီးတဲ့ ဗီယက်နမ်မှာ Hue မြို့က အခြေခံဘွဲ့သင်တန်းတွေကနေ ဟိုချီမင်းမြို့က ဘွဲ့လွန်သင်တန်းတွေအထိ အင်္ဂလိပ်လို သင်ယူနိုင်မယ့် လမ်းကြောင်းတွေ ရှာကြည့်ပါ။')
 h=hero(home+'#countries',t('Destinations','နိုင်ငံများ'),title,intro)+'<section id="directory">'
 h+='<div class="quick">'+a('#why',t('Why Vietnam?','ဘာကြောင့် ဗီယက်နမ်လဲ'))+a('#visa',t('Student visa','ကျောင်းသားဗီဇာ'))+a('#find',t('Compare universities ↓','ကျောင်းများ နှိုင်းယှဉ်ရန် ↓'))+'</div>'
 h+='<h2 id="why">'+t('Why study in Vietnam?','ဗီယက်နမ်မှာ ဘာကြောင့် ပညာသင်သင့်လဲ')+'</h2><div class="guides">'
 for heading,body in [
 (t('Choose your city','နေထိုင်မယ့်မြို့ကို ရွေးပါ'),t('Hanoi and nearby Ecopark offer options in the north. Hue is in central Vietnam, while Ho Chi Minh City is in the south. Compare rent and travel time from your accommodation to the teaching campus.','မြောက်ပိုင်းမှာ ဟနွိုင်းနဲ့ အနီးက Ecopark၊ အလယ်ပိုင်းမှာ Hue၊ တောင်ပိုင်းမှာ ဟိုချီမင်းမြို့တို့ ရှိပါတယ်။ အိမ်ငှားခနဲ့ ကျောင်းသွားချိန်ကို နှိုင်းယှဉ်ပါ။')),
 (t('Study in English','အင်္ဂလိပ်လို သင်ယူပါ'),t('Explore Australian programmes at RMIT or British qualifications at BUV. If you have a Myanmar school certificate, ask whether your grades and English results allow direct entry or a foundation route.','RMIT မှာ ဩစတြေးလျ သင်ရိုးတွေ၊ BUV မှာ ဗြိတိန်ဘွဲ့တွေကို လေ့လာနိုင်ပါတယ်။ မြန်မာအထက်တန်းအောင်လက်မှတ်နဲ့ အင်္ဂလိပ်စာရမှတ်အရ တိုက်ရိုက်ဝင်ခွင့်ရမလား၊ အကြိုတန်းလိုမလား မေးပါ။')),
 (t('Plan a transfer','ကျောင်းပြောင်းဖို့ စီစဉ်ပါ'),t('KUV offers associate degrees with transfer options. Before choosing a two-country route, ask the receiving university which credits count and budget for both stages, including visas and insurance.','KUV ရဲ့ Associate ဘွဲ့ကနေ တခြားနိုင်ငံမှာ ဆက်တက်နိုင်တဲ့ လမ်းကြောင်းတွေ ရှိပါတယ်။ လက်ခံမယ့်ကျောင်းက အသိအမှတ်ပြုတဲ့ ခရက်ဒစ်ကို စစ်ပြီး နှစ်နိုင်ငံလုံးအတွက် ဗီဇာနဲ့ အာမခံအပါအဝင် ကုန်ကျစရိတ် တွက်ပါ။'))]:
  h+=f'<div><h3>{heading}</h3><p>{body}</p></div>'
 h+='</div><h2 id="visa">'+t('Student visa for Myanmar passport holders','မြန်မာနိုင်ငံကူးလက်မှတ် ကိုင်ဆောင်သူများအတွက် ကျောင်းသားဗီဇာ')+'</h2>'
 h+='<div class="alert"><strong>'+t('Ask your university to sponsor a DH study visa before you travel.','ခရီးမထွက်မီ DH ကျောင်းသားဗီဇာအတွက် ကျောင်းရဲ့ ထောက်ခံမှုကို တောင်းပါ။')+'</strong><p>'+t('Do not rely on a short visa-free visit or a tourist e-visa for enrolment. Confirm the entry route with your international office before booking flights.','ခရီးတို ဗီဇာကင်းလွတ်ခွင့် သို့မဟုတ် အလည်အပတ် e-visa နဲ့ ကျောင်းတက်လို့ရမယ်လို့ မယူဆပါနဲ့။ လေယာဉ်လက်မှတ် မဝယ်မီ ကျောင်းရဲ့ နိုင်ငံတကာရေးရာဌာနနဲ့ အတည်ပြုပါ။')+'</p></div><ol class="steps">'
 for step,body in [
 (t('Accept your offer','ဝင်ခွင့်ကို လက်ခံပါ'),t('Ask for the visa checklist and deadline for your intake. KUV requests your arrival details at least six weeks in advance. Other schools set their own deadlines.','ဗီဇာစာရွက်စာတမ်းစာရင်းနဲ့ နောက်ဆုံးရက်ကို မေးပါ။ KUV မှာ ရောက်ရှိမယ့်ရက်ကို အနည်းဆုံး ခြောက်ပတ်ကြိုပေးရပါတယ်။ ကျောင်းအလိုက် ရက်ကွာနိုင်ပါတယ်။')),
 (t('Send documents to your school','ကျောင်းကို စာရွက်စာတမ်း ပေးပို့ပါ'),t('Prepare a passport scan, recent portrait, admission documents and any required payment receipt. Confirm passport validity, arrival date and where you will collect the visa.','နိုင်ငံကူးလက်မှတ် မိတ္တူ၊ လတ်တလော ဓာတ်ပုံ၊ ဝင်ခွင့်စာရွက်စာတမ်းနဲ့ လိုအပ်တဲ့ ငွေသွင်းပြေစာ ပြင်ပါ။ ပတ်စပို့သက်တမ်း၊ ဝင်ရောက်မယ့်ရက်နဲ့ ဗီဇာထုတ်ယူမယ့်နေရာ အတည်ပြုပါ။')),
 (t('Wait for immigration approval','လူဝင်မှုကြီးကြပ်ရေး ခွင့်ပြုချက်ကို စောင့်ပါ'),t('Your school coordinates the sponsorship request. Check your name, passport number, dates and collection point on the visa approval or invitation letter.','ကျောင်းက ထောက်ခံချက်အတွက် လျှောက်ပေးပါမယ်။ ခွင့်ပြုစာ သို့မဟုတ် ဖိတ်စာမှာ နာမည်၊ ပတ်စပို့နံပါတ်၊ ရက်စွဲနဲ့ ဗီဇာထုတ်ယူမယ့်နေရာကို စစ်ပါ။')),
 (t('Collect your visa','ဗီဇာထုတ်ယူပါ'),t('If your letter specifies Yangon, contact the Vietnamese Embassy there for the current form, fee, appointment and originals. Follow the location on your letter. Check the DH code, entry dates and number of entries.','စာမှာ ရန်ကုန်လို့ သတ်မှတ်ထားရင် ဗီယက်နမ်သံရုံးမှာ လျှောက်လွှာ၊ အခကြေးငွေ၊ ရက်ချိန်းနဲ့ မူရင်းစာရွက်စာတမ်းတွေ မေးပါ။ စာမှာပါတဲ့နေရာမှာ ထုတ်ယူပြီး DH ကုဒ်၊ ဝင်ခွင့်ရက်နဲ့ အကြိမ်ရေကို စစ်ပါ။')),
 (t('Register after arrival','ရောက်တာနဲ့ နေထိုင်ရာစာရင်း သွင်းပါ'),t('Check in with your school. Ask your landlord or dormitory to register your temporary address immediately. Keep confirmation and ask the school when to start renewal.','ကျောင်းကို ရောက်ရှိကြောင်း အကြောင်းကြားပါ။ အိမ်ရှင် သို့မဟုတ် အဆောင်ကို ယာယီနေရပ်လိပ်စာ ချက်ချင်း စာရင်းသွင်းခိုင်းပါ။ အထောက်အထားသိမ်းပြီး သက်တမ်းတိုးရမယ့်ရက် မေးပါ။'))]:
  h+=f'<li><strong>{step}</strong><p>{body}</p></li>'
 data=json.load(open('vn.json'))
 h+='</ol><div class="quick">'+a('https://vnembassy-yangon.mofa.gov.vn/',t('Vietnamese Embassy in Yangon ↗','ရန်ကုန်ရှိ ဗီယက်နမ်သံရုံး ↗'))+a(data[0][-1],'RMIT · DH visa ↗')+a(data[1][-1],'BUV · International admissions ↗')+a(data[2][-1],'KUV · Visa guide ↗')+'</div>'
 subjects=dict(zip('bcaphr',t(['Business','Technology & data','Design','Preparation','Hospitality','Research'],['စီးပွားရေး','နည်းပညာနဲ့ ဒေတာ','ဒီဇိုင်း','အကြိုတန်း','ဟိုတယ်လုပ်ငန်း','သုတေသန'])))
 cards=[]
 for code,name,city,raw,urls,url in data:
  routes={};rows=summary=''
  for j,r in enumerate(raw.split(';')):
   level=next(k for k in levels if r.startswith(k));key=r[len(level)];course=r[len(level)+1:]
   routes.setdefault(level,[]).append(key)
   rows+=f'<div><b>{level}</b><div>{a(urls[j],course+" ↗")}</div></div>'
   summary+=(' · ' if summary else '')+course
  note={'rmit':t('Check whether your major runs at Hanoi or Saigon South for your intake.','ရွေးထားတဲ့ မေဂျာကို ဟနွိုင်းမှာလား၊ Saigon South မှာလား စစ်ပါ။'),'buv':t('Check which university awards your degree and what foundation grades you need to progress.','ဘွဲ့ပေးမယ့်ကျောင်းနဲ့ အကြိုတန်းပြီးရင် လိုအပ်တဲ့အမှတ်ကို စစ်ပါ။'),'kuv':t('An associate degree is a separate qualification. Ask for written confirmation of transfer credits and remaining tuition.','Associate ဘွဲ့ဟာ သီးခြားအရည်အချင်းတစ်ခုပါ။ လွှဲပြောင်းနိုင်တဲ့ ခရက်ဒစ်နဲ့ ကျန်ကျောင်းလခကို စာနဲ့ အတည်ပြုခိုင်းပါ။')}[code]
  link=path+code+'/'
  logo=''
  detail=hero(path,title,name,city)+'<section class="profile">'+logo+'<h2>'+t('Study routes','ပညာသင်လမ်းကြောင်းများ')+'</h2><div class="routes">'+rows+'</div><h2>'+t('Questions for admissions','ဝင်ခွင့်ဌာနကို မေးရန်')+'</h2><p>'+note+'</p><p>'+t('Confirm the teaching campus, language, degree provider, intake and total fees for your chosen course.','ရွေးထားတဲ့သင်တန်းရဲ့ ကျောင်းခွဲ၊ သင်ကြားမယ့်ဘာသာစကား၊ ဘွဲ့ပေးအဖွဲ့၊ အတန်းဖွင့်ချိန်နဲ့ စုစုပေါင်းကျောင်းလခကို အတည်ပြုပါ။')+'</p><div class="actions">'+a(url,t('International student support ↗','နိုင်ငံတကာကျောင်းသား လမ်းညွှန် ↗'),'btn')+enquiry(name)+a(path+'#visa','DH visa')+'</div></section>'
  write(code,name+' · '+title,summary,detail)
  tags=''.join('<span>'+k+'</span>' for k in routes)
  search=' '.join([code,name,city,summary,*routes,*[subjects[x] for v in routes.values() for x in v]])
  cards.append(f'<article class="uni" data-note="{esc(note)}" data-routes="{esc(json.dumps(routes))}"  data-nation="{city}" data-search="{esc(search)}"><div class="place">{city}</div><h3>{a(link,name)}</h3><p>{esc(summary)}</p><div class="tags">{tags}</div><div class="actions">{a(link,go,"btn")}<label><input class="pick" type="checkbox" aria-label="{compare} {esc(name)}"> {compare}</label></div></article>')
 h+='<h2 id="find">'+t('Compare universities in Vietnam','ပညာသင်လမ်းကြောင်း ရှာပါ')+'</h2>'
 h+='<form id="filters"><label>'+t('University, city or course','ကျောင်း၊ မြို့၊ သင်တန်း')+'<input id="q" type="search" placeholder="RMIT, Hue, MBA…"></label>'
 h+=opts('level',t('Study level','ပညာရေးအဆင့်'),dict(zip(levels,t(['Foundation','Associate','UG · Undergraduate','PG · Postgraduate','PhD · Doctoral'],['Foundation · အကြို','Associate','UG · ဘွဲ့ကြို','PG · ဘွဲ့လွန်','PhD · ပါရဂူ']))))
 h+=opts('subject',t('Subject','ဘာသာရပ်'),subjects)+opts('nation',t('Location','နေရာ'),{x:x for x in sorted(set(city for d in data for city in d[2].split(' · ')))})+'</form>'
 h+='<p class="note">'+t('Select two or three universities to compare. Courses are examples across campuses. Confirm your location and intake with the school.','ကျောင်းနှစ်ခု သို့မဟုတ် သုံးခု ရွေးပြီး နှိုင်းယှဉ်ပါ။ သင်တန်းများမှာ ကျောင်းခွဲအသီးသီးမှ နမူနာများ ဖြစ်ပါတယ်။ တက်ရမယ့်ကျောင်းခွဲနဲ့ အတန်းဖွင့်ချိန်ကို အတည်ပြုပါ။')+'</p>'
 h+='<div class="row tools"><strong id="count" aria-live="polite"></strong><button id="clear">'+t('Reset filters','ပြန်စမယ်')+'</button><button id="compare" disabled>'+compare+'</button></div><p id="empty" hidden>'+t('No examples match. Clear a filter or search by university.','ကိုက်ညီတဲ့နမူနာ မရှိပါ။ ရွေးချယ်မှု လျှော့ပြီး ပြန်ရှာပါ။')+'</p>'
 h+='<dialog><button id="close">'+t('Close comparison','ပိတ်ရန်')+'</button><div id="comparison"></div></dialog><div id="schools">'+''.join(cards)+'</div></section>'
 h+='<script src="/vn.js"></script>'
 write('',title,intro,h)
 front=Path('dist'+home+'index.html')
 s=front.read_text()
 if title not in s:s=s.replace('<p class="shortcut">', '<p class="shortcut">'+a(path,title)+' · ')
 front.write_text(s)
Path('dist/sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+'/'+(f.parent.relative_to('dist').as_posix()+'/' if f.parent!=Path('dist') else '')+'</loc></url>' for f in sorted(Path('dist').rglob('index.html')))+'</urlset>')
