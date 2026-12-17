from pathlib import Path
from html import escape as esc
from urllib.parse import quote
import json,re
levels=['Foundation','Diploma','UG','PG','Top-up']
base='https://pages.invalid'
def a(u,label,c=''):return f'<a class="{c}" href="{esc(u)}">{esc(str(label))}</a>'
def t(en,my):return my if m else en
slug="study-in-singapore/"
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
  (dest/'index.html').write_text(f'<!doctype html><html lang="{t("en","my")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(head)} | Abtrow Myanmar</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{base}{home}{suffix}">{metadata}<link rel="icon" href="/logo.jpg"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/finder.css"><link rel="stylesheet" href="/uk.css"><link rel="stylesheet" href="/de.css"><link rel=stylesheet href=/vn.css><link rel=stylesheet href=/sg.css></head><body>{pageNav}<main class="hu uk de vn sg">{content}</main>{foot}')
 def hero(back,label,h,sub):
  return f'<div class="sky"><section>{a(back,label)}<h1>{esc(h)}</h1><p>{esc(sub)}</p></section></div>'
 def enquiry(n):
  return a('mailto:ab4trow@gmail.com?subject='+quote('Singapore study planning | '+n)+'&body='+quote(t('Please help me check my intended course, study level and current restrictions before I make any payment.','ငွေမပေးမီ သင်တန်း၊ အတန်းအဆင့်နဲ့ လက်ရှိကန့်သတ်ချက်တွေကို စစ်ဆေးပေးပါ။')),t('Ask Abtrow','ဆွေးနွေးရန်'),'btn')
 title=t('Study in Singapore','စင်ကာပူမှာ ပညာသင်ကြမယ်')
 intro=t('Compare four institutions in Singapore. Explore a first diploma, a degree after your HND or a master’s programme.','စင်ကာပူရှိ ကျောင်း ၄ ကျောင်းကို နှိုင်းယှဉ်ပါ။ ဒီပလိုမာ၊ HND ပြီးနောက် ဘွဲ့ဆက်တက်နိုင်မယ့် လမ်းကြောင်းနဲ့ မဟာဘွဲ့သင်တန်းတွေကို ရှာကြည့်ပါ။')
 h=hero(home+'#countries',t('Destinations','နိုင်ငံများ'),title,intro)+'<section id="directory">'
 h+='<div class="quick">'+a('#why',t('Why Singapore?','ဘာကြောင့် စင်ကာပူလဲ'))+a('#visa',t('Student’s Pass','Student’s Pass'))+a('#find',t('Compare universities ↓','ကျောင်းများ နှိုင်းယှဉ်ရန် ↓'))+'</div>'
 h+='<h2 id="why">'+t('Why study in Singapore?','စင်ကာပူမှာ ဘာကြောင့် ပညာသင်သင့်လဲ')+'</h2><div class="guides">'
 for heading,body in [
 (t('Start with a diploma','ဒီပလိုမာနဲ့ စတင်ပါ'),t('PSB offers business and engineering diplomas. TMC has a foundation route for students preparing for tertiary study. Send your Myanmar school results to admissions to check your starting level and English requirements.','PSB မှာ စီးပွားရေးနဲ့ အင်ဂျင်နီယာ ဒီပလိုမာတွေ ရှိပါတယ်။ TMC မှာ အဆင့်မြင့်ပညာအတွက် အကြိုတန်း ရှိပါတယ်။ မြန်မာနိုင်ငံက အမှတ်စာရင်းပို့ပြီး ဘယ်အဆင့်က စတက်နိုင်လဲ၊ အင်္ဂလိပ်စာ ဘယ်လောက်လိုလဲ မေးပါ။')),
 (t('Compare international degrees','နိုင်ငံတကာဘွဲ့တွေ နှိုင်းယှဉ်ပါ'),t('Explore Curtin’s Bachelor of Commerce or Coventry University’s Computing Science degree at PSB. If you hold an HND, ask TMC for a written credit assessment before budgeting for a top-up.','Curtin ရဲ့ စီးပွားကူးသန်းဘွဲ့နဲ့ PSB မှာ သင်ကြားတဲ့ Coventry University ရဲ့ ကွန်ပျူတာသိပ္ပံဘွဲ့ကို လေ့လာပါ။ HND ရထားရင် Top-up စရိတ်မတွက်မီ TMC ကို ခရက်ဒစ် စစ်ဆေးပြီး စာဖြင့် အတည်ပြုခိုင်းပါ။')),
 (t('Choose where you study','သင်ယူမယ့်နေရာ ရွေးပါ'),t('You can study in Singapore or consider a programme that moves across countries. SP Jain’s Global MBA includes Singapore and Dubai. Compare housing, flights, insurance and immigration costs for every stage.','စင်ကာပူမှာပဲ တက်နိုင်သလို နိုင်ငံစုံမှာ သင်ယူရတဲ့ သင်တန်းကိုလည်း ရွေးနိုင်ပါတယ်။ SP Jain ရဲ့ Global MBA မှာ စင်ကာပူနဲ့ ဒူဘိုင်း ပါဝင်ပါတယ်။ အဆင့်တိုင်းအတွက် နေစရိတ်၊ လေယာဉ်ခ၊ အာမခံနဲ့ ဗီဇာစရိတ် တွက်ပါ။'))]:
  h+=f'<div><h3>{heading}</h3><p>{body}</p></div>'
 h+='</div><h2 id="visa">'+t('Student’s Pass for Myanmar applicants','မြန်မာကျောင်းသားများအတွက် Student’s Pass')+'</h2>'
 h+='<div class="alert"><strong>'+t('Private education institutions · Apply 2 to 3 months before classes start','ပုဂ္ဂလိကကျောင်းများအတွက် အတန်းမစမီ ၂ လမှ ၃ လအတွင်း လျှောက်ပါ')+'</strong><p>'+t('For full-time study, check with Singapore’s Immigration & Checkpoints Authority (ICA) whether your existing pass exempts you. Visitor entry alone does not cover a full degree.','အချိန်ပြည့်တက်မယ်ဆိုရင် လက်ရှိ ကိုင်ဆောင်ထားတဲ့ နေထိုင်ခွင့်နဲ့ ကင်းလွတ်ခွင့်ရမရ ICA မှာ စစ်ပါ။ အလည်အပတ် ဝင်ခွင့်တစ်ခုတည်းနဲ့ ဘွဲ့သင်တန်းတစ်ခုလုံး တက်လို့မရပါ။')+'</p></div><ol class="steps">'
 for step,body in [
 (t('Confirm your offer','ဝင်ခွင့် အတည်ပြုပါ'),t('Check the school’s current EduTrust certification and confirm your full-time course supports a Student’s Pass. Get the registration details from the school.','ကျောင်းရဲ့ EduTrust အသိအမှတ်ပြုမှု သက်တမ်းနဲ့ အချိန်ပြည့်သင်တန်းအတွက် Student’s Pass လျှောက်နိုင်မနိုင် စစ်ပါ။ မှတ်ပုံတင်ရန် အချက်အလက်တွေကို ကျောင်းကနေ ရယူပါ။')),
 (t('Prepare your documents','စာရွက်စာတမ်း ပြင်ဆင်ပါ'),t('Use ICA’s checklist. Prepare your passport, recent digital photo, education history, financial support details and local address. For Burmese documents, supply originals and official English translations accepted by ICA.','ICA စာရင်းအတိုင်း ပတ်စပို့၊ လတ်တလော ဒစ်ဂျစ်တယ်ဓာတ်ပုံ၊ ပညာရေးမှတ်တမ်း၊ ငွေကြေးထောက်ပံ့မှုနဲ့ စင်ကာပူလိပ်စာ ပြင်ပါ။ မြန်မာဘာသာ စာရွက်စာတမ်းတွေအတွက် မူရင်းနဲ့ ICA လက်ခံတဲ့ တရားဝင် အင်္ဂလိပ်ဘာသာပြန် ပေးပါ။')),
 (t('Apply online','အွန်လိုင်း လျှောက်ပါ'),t('Follow the school’s instructions for ICA’s e-Service. Pay the non-refundable S$45 processing fee and check your application status before travelling.','ကျောင်းညွှန်ကြားချက်အတိုင်း ICA e-Service မှာ လျှောက်ပါ။ ပြန်မအမ်းတဲ့ လျှောက်လွှာကြေး S$45 ပေးပြီး ခရီးမထွက်မီ ရလဒ်ကို စစ်ပါ။')),
 (t('Read your approval letter','ခွင့်ပြုစာကို ဖတ်ပါ'),t('If approved, check the dates and conditions in your In-Principle Approval (IPA) letter. Present it at immigration. Entry remains subject to clearance.','အတည်ပြုရင် In-Principle Approval (IPA) စာမှာ ရက်စွဲနဲ့ စည်းကမ်းချက်တွေ စစ်ပါ။ လူဝင်မှုကြီးကြပ်ရေးမှာ စာပြပါ။ ဝင်ခွင့်ကို စစ်ဆေးပြီးမှ ဆုံးဖြတ်ပါတယ်။')),
 (t('Get your digital pass','ဒစ်ဂျစ်တယ်ကတ် ရယူပါ'),t('Complete any required medical examination and ICA appointment. Pay S$60 for issuance and S$30 for a Multiple Journey Visa if applicable. Retrieve your digital pass via FileSG or Singpass. Check current fees on ICA before paying.','လိုအပ်ပါက ဆေးစစ်ပြီး ICA ရက်ချိန်း သွားပါ။ ကတ်ထုတ်ခ S$60 နဲ့ Multiple Journey Visa လိုအပ်ရင် S$30 ထပ်ပေးပါ။ FileSG သို့မဟုတ် Singpass မှာ ဒစ်ဂျစ်တယ်ကတ် ယူပါ။ ငွေမပေးမီ ICA မှာ လက်ရှိနှုန်း စစ်ပါ။'))]:
  h+=f'<li><strong>{step}</strong><p>{body}</p></li>'
 data=json.load(open('sg.json'))
 h+='</ol><div class="quick">'+a('https://www.ica.gov.sg/information-and-e-services/long-term-visit-and-study/student-s-pass/student%27s-pass-application-renewal/approved-private-education-institutions','ICA · '+t('Application checklist ↗','လျှောက်ရန် စာရင်း ↗'))+a('https://www.ica.gov.sg/information-and-e-services/long-term-visit-and-study/student-s-pass/completion-of-formalities-and-issuance-of-student%27s-pass','ICA · '+t('After approval ↗','ခွင့်ပြုချက်ရပြီးနောက် ↗'))+'</div>'
 subjects=dict(zip('bceph',t(['Business','Computing','Engineering','Preparation','Hospitality & tourism'],['စီးပွားရေး','ကွန်ပျူတာ','အင်ဂျင်နီယာ','အကြိုတန်း','ဟိုတယ်နဲ့ ခရီးသွားလုပ်ငန်း'])))
 cards=[]
 for code,name,city,raw,urls,url in data:
  routes={};rows=summary=''
  for j,r in enumerate(raw.split(';')):
   level=next(k for k in levels if r.startswith(k));key=r[len(level)];course=r[len(level)+1:]
   routes.setdefault(level,[]).append(key)
   rows+=f'<div><b>{level}</b><div>{a(urls[j],course+" ↗")}</div></div>'
   summary+=(' · ' if summary else '')+course
  note={'psb':t('Which partner degrees accept my diploma and how many modules remain?','ဒီပလိုမာကို ဘယ်ဘွဲ့သင်တန်းတွေက လက်ခံပြီး ဘာသာရပ် ဘယ်နှခု ကျန်မလဲ။'),'curtin':t('Which commerce majors are available in Singapore for my intake?','တက်မယ့်အချိန်မှာ စင်ကာပူမှာ ဘယ်စီးပွားရေးမေဂျာတွေ ဖွင့်မလဲ။'),'sp-jain':t('The February 2027 Global MBA lists four months in Singapore and eight in Dubai. Check work experience requirements and both visa routes.','၂၀၂၇ ဖေဖော်ဝါရီ Global MBA မှာ စင်ကာပူ ၄ လနဲ့ ဒူဘိုင်း ၈ လ ပါပါတယ်။ လုပ်သက်နဲ့ နှစ်နိုင်ငံဗီဇာ လိုအပ်ချက်ကို စစ်ပါ။'),'tmc':t('Send your HND transcript and module descriptions. Ask whether a higher diploma is required before top-up entry.','HND အမှတ်စာရင်းနဲ့ ဘာသာရပ်အသေးစိတ် ပို့ပါ။ Top-up မတက်မီ Higher Diploma လိုမလို မေးပါ။')}[code]
  link=path+code+'/'
  logo=''
  detail=hero(path,title,name,city)+'<section class="profile">'+logo+'<h2>'+t('Study routes','ပညာသင်လမ်းကြောင်းများ')+'</h2><div class="routes">'+rows+'</div><h2>'+t('Questions for admissions','ဝင်ခွင့်ဌာနကို မေးရန်')+'</h2><p>'+note+'</p><p>'+t('Confirm the teaching campus, language, degree provider, intake and total fees for your chosen course.','ရွေးထားတဲ့သင်တန်းရဲ့ ကျောင်းခွဲ၊ သင်ကြားမယ့်ဘာသာစကား၊ ဘွဲ့ပေးအဖွဲ့၊ အတန်းဖွင့်ချိန်နဲ့ စုစုပေါင်းကျောင်းလခကို အတည်ပြုပါ။')+'</p><div class="actions">'+a(url,t('School website ↗','ကျောင်းဝက်ဘ်ဆိုက် ↗'),'btn')+enquiry(name)+a(path+'#visa','Student’s Pass')+'</div></section>'
  write(code,name+' · '+title,summary,detail)
  tags=''.join('<span>'+k+'</span>' for k in routes)
  search=' '.join([code,name,city,summary,'HND' if code=='tmc' else '', 'Curtin University Singapore' if code=='curtin' else '',*routes,*[subjects[x] for v in routes.values() for x in v]])
  cards.append(f'<article class="uni" data-note="{esc(note)}" data-routes="{esc(json.dumps(routes))}"  data-nation="{city}" data-search="{esc(search)}"><div class="place">{city}</div><h3>{a(link,name)}</h3><p>{esc(summary)}</p><div class="tags">{tags}</div><div class="actions">{a(link,go,"btn")}<label><input class="pick" type="checkbox" aria-label="{compare} {esc(name)}"> {compare}</label></div></article>')
 h+='<h2 id="find">'+t('Compare universities in Singapore','ပညာသင်လမ်းကြောင်း ရှာပါ')+'</h2>'
 h+='<form id="filters"><label>'+t('School or course','ကျောင်း၊ သင်တန်း')+'<input id="q" type="search" placeholder="PSB, HND, MBA…"></label>'
 h+=opts('level',t('Study level','ပညာရေးအဆင့်'),dict(zip(levels,t(['Foundation','Diploma','UG · Undergraduate','PG · Postgraduate','Top-up'],['Foundation · အကြို','Diploma','UG · ဘွဲ့ကြို','PG · ဘွဲ့လွန်','Top-up']))))
 h+=opts('subject',t('Subject','ဘာသာရပ်'),subjects)+opts('nation',t('Study location','နေရာ'),{x:x for x in sorted(set(city for d in data for city in d[2].split(' · ')))})+'</form>'
 h+='<p class="note">'+t('Select two or three universities to compare. Courses are examples across campuses. Confirm your location and intake with the school.','ကျောင်းနှစ်ခု သို့မဟုတ် သုံးခု ရွေးပြီး နှိုင်းယှဉ်ပါ။ သင်တန်းများမှာ ကျောင်းခွဲအသီးသီးမှ နမူနာများ ဖြစ်ပါတယ်။ တက်ရမယ့်ကျောင်းခွဲနဲ့ အတန်းဖွင့်ချိန်ကို အတည်ပြုပါ။')+'</p>'
 h+='<div class="row tools"><strong id="count" aria-live="polite"></strong><button id="clear">'+t('Reset filters','ပြန်စမယ်')+'</button><button id="compare" disabled>'+compare+'</button></div><p id="empty" hidden>'+t('No examples match. Clear a filter or search by university.','ကိုက်ညီတဲ့နမူနာ မရှိပါ။ ရွေးချယ်မှု လျှော့ပြီး ပြန်ရှာပါ။')+'</p>'
 h+='<dialog><button id="close">'+t('Close comparison','ပိတ်ရန်')+'</button><div id="comparison"></div></dialog><div id="schools">'+''.join(cards)+'</div></section>'
 h+='<script src="/sg.js"></script>'
 write('',title,intro,h)
 front=Path('dist'+home+'index.html')
 s=front.read_text()
 if title not in s:s=s.replace('<p class="shortcut">', '<p class="shortcut">'+a(path,title)+' · ')
 front.write_text(s)
Path('dist/sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+'/'+(f.parent.relative_to('dist').as_posix()+'/' if f.parent!=Path('dist') else '')+'</loc></url>' for f in sorted(Path('dist').rglob('index.html')))+'</urlset>')
