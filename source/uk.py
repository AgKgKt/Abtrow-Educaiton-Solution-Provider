from pathlib import Path
from html import escape as esc
from urllib.parse import quote
import json,re
D=json.load(open('uk-review.json')); R=D['refs']; P=D['p']
N=[s.strip().split('|') for s in open('uk-notes.txt')]
assert len(N)==len(P)==27 and all(len(r)==6 for r in N)
levels=['Foundation','Top-up','UG','PG','PhD']
base='https://pages.invalid'
slug='study-in-united-kingdom/'
codes='abertay bcu bnu coventry london-met lsbu queens-belfast regents st-clares greenwich reading winchester aberdeen aberystwyth bedfordshire brighton chester uws portsmouth uwe-bristol falmouth uca ucb uel roehampton hertfordshire aston-london'.split()
def a(u,label,c=''):return f'<a class="{c}" href="{esc(u)}">{esc(str(label))}</a>'
def t(en,my):return my if m else en
def source(key,label):return a(R[key],label)
def opts(key,label,items):
 return '<label>'+label+f'<select id="{key}"><option value="">'+t('All','အားလုံး')+'</option>'+''.join(f'<option value="{v}">{s}</option>' for v,s in items.items())+'</select></label>'
for m in [0,1]:
 home='/my/' if m else '/'; path=home+slug; folder=Path('dist'+path)
 src=(folder/'index.html').read_text()
 nav='<header>'+src.split('<header>')[1].split('</header>')[0]+'</header>'
 foot='<footer'+src.split('<footer')[1]
 title=t('UK university finder','ယူကေ တက္ကသိုလ်ရှာရန်')
 go=t('View profile','ကျောင်းအကြောင်း')
 compare=t('Compare','နှိုင်းယှဉ်ရန်')
 notice=t('Myanmar nationals · UK Student visa restriction','မြန်မာနိုင်ငံသားများအတွက် UK Student ဗီဇာ ကန့်သတ်ချက်')
 warning=t('From 26 March 2026, the UK refuses Student visa applications made outside the UK when the main applicant declares Myanmar, Afghanistan, Cameroon or Sudan as their main nationality. This applies wherever you live, even with a CAS. Existing visas remain valid under their conditions. Eligible in-country applications are separate. Check the rules before paying a deposit.','၂၀၂၆ မတ် ၂၆ မှစ၍ အဓိကလျှောက်ထားသူက မြန်မာ၊ အာဖဂန်နစ္စတန်၊ ကင်မရွန်း သို့မဟုတ် ဆူဒန်ကို အဓိကနိုင်ငံသားအဖြစ် ဖော်ပြထားပြီး ယူကေပြင်ပမှ Student ဗီဇာလျှောက်လျှင် ငြင်းပယ်ပါတယ်။ နေထိုင်ရာနိုင်ငံနဲ့ မသက်ဆိုင်ဘဲ CAS ရှိလည်း အကျုံးဝင်ပါတယ်။ ရရှိပြီးသားဗီဇာက မူလစည်းကမ်းအတိုင်း သက်တမ်းရှိပါတယ်။ ယူကေတွင်းမှ လျှောက်ခွင့်ရှိသူများအတွက် သီးခြားစည်းမျဉ်းရှိပါတယ်။ စပေါ်ငွေမပေးမီ စစ်ပါ။')
 banner=f'<div class="alert"><strong>{notice}</strong><p>{warning}</p>{source("visa","GOV.UK · Visa brake")} · {a(home+"#countries",t("Other destinations","အခြားနိုင်ငံများ"))}</div>'
 status={'listed':t('Sponsor listed','စာရင်းတွင် ပါရှိ'), 'plan':t('Subject to action plan','ပြင်ဆင်ရေးအစီအစဉ် အောက်တွင်ရှိ'), 'revoked':t('Licence revoked','လိုင်စင် ရုပ်သိမ်းထား')}
 focus={'I':t('Industry links','လုပ်ငန်းချိတ်ဆက်မှု'),'R':t('Research','သုတေသန'),'P':t('Preparation','အကြိုသင်တန်း'),'X':t('Reference only','ကိုးကားရန်သာ')}
 subjects=dict(zip('games arts business engineering health science education prep computing'.split(),t(['Games & creative technology','Art, design & architecture','Business, finance & hospitality','Engineering & robotics','Health, sport & psychology','Science & environment','Education & society','University preparation','Computing & data'],['ဂိမ်းနှင့် ဖန်တီးမှု','အနုပညာနှင့် ဒီဇိုင်း','စီးပွားရေးနှင့် ဘဏ္ဍာရေး','အင်ဂျင်နီယာနှင့် စက်ရုပ်','ကျန်းမာရေးနှင့် အားကစား','သိပ္ပံနှင့် ပတ်ဝန်းကျင်','ပညာရေးနှင့် လူမှုရေး','တက္ကသိုလ်အကြို','ကွန်ပျူတာနှင့် ဒေတာ'])))
 rates=t('Regional position is our count in the Complete University Guide (CUG) 2027 regional list, in displayed order. National ties are marked =. A dash means no matched entry. Scores belong to the institution, not a course or branch.','ဒေသအဆင့်ကို CUG ၂၀၂၇ ဒေသစာရင်း ဖော်ပြထားတဲ့အစဉ်အတိုင်း ရေတွက်ထားပါတယ်။ = က အဆင့်တူ၊ — က အချက်အလက် မတွေ့တာပါ။ တက္ကသိုလ်တစ်ခုလုံးရဲ့ ရလဒ်ဖြစ်ပါတယ်။')
 sponsorNote=t('Register checked 16 December 2026. A listing does not guarantee a CAS or a visa. An action plan requires checks with the university and is distinct from revocation. Public traffic-light ratings are planned for summer 2027.','၂၀၂၆ ဒီဇင်ဘာ ၁၆ မှာ စစ်ထားပါတယ်။ စာရင်းပါရုံနဲ့ CAS သို့မဟုတ် ဗီဇာရမယ်လို့ အာမမခံပါ။ ပြင်ဆင်ရေးအစီအစဉ်ရှိရင် ကျောင်းနဲ့ စစ်ပါ။ လိုင်စင်ရုပ်သိမ်းခြင်းနဲ့ ကွာပါတယ်။ အရောင်အလိုက် အဆင့်တွေကို ၂၀၂၇ နွေရာသီမှာ ထုတ်ပြန်ဖို့ စီစဉ်ထားပါတယ်။')
 gov=source('reg','UKVI register')+' · '+source('csv','16 Dec 2026 CSV')+' · '+source('action','Compliance')+' · '+source('policy','Home Office')
 def write(code,head,desc,content):
  suffix=slug+(code+'/' if code else '')
  metadata=''.join(f'<link rel="alternate" hreflang="{lang}" href="{base}{prefix}{suffix}">' for lang,prefix in [('en','/'),('my','/my/')])
  dest=folder/code;dest.mkdir(exist_ok=True)
  pageNav=nav.replace(slug,suffix)
  (dest/'index.html').write_text(f'<!doctype html><html lang="{t("en","my")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(head)} | Abtrow Myanmar</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{base}{home}{suffix}">{metadata}<link rel="icon" href="/logo.jpg"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/finder.css"><link rel="stylesheet" href="/uk.css"></head><body>{pageNav}<main class="hu uk">{content}</main>{foot}')
 def hero(back,label,h,sub):
  return f'<div class="sky"><section>{a(back,label)}<h1>{esc(h)}</h1><p>{esc(sub)}</p></section></div>'
 def rank(p):
  r=p['region']
  reg=a(r[3],r[0].title()+f' · {r[1]}/{r[2]}') if r else '—'
  return '<div class="ranks"><div>CUG 2027<strong>'+source('cug',p['cug'] or '—')+'</strong></div><div>Guardian 2027<strong>'+source('guardian',p['guardian'] or '—')+'</strong></div><div>'+t('Regional','ဒေသအဆင့်')+'<strong>'+reg+'</strong></div></div>'
 def enquiry(n):
  return a('mailto:ab4trow@gmail.com?subject='+quote('UK study planning | '+n)+'&body='+quote(t('Please help me check my intended course, study level and current restrictions before I make any payment.','ငွေမပေးမီ သင်တန်း၊ အတန်းအဆင့်နဲ့ လက်ရှိကန့်သတ်ချက်တွေကို စစ်ဆေးပေးပါ။')),t('Ask Abtrow','ဆွေးနွေးရန်'),'btn')
 intro=t('Compare subjects, study routes and career goals across 27 UK institutions and campuses.','ယူကေရှိ ကျောင်းနှင့် ကျောင်းခွဲ ၂၇ ခုရဲ့ ဘာသာရပ်၊ ပညာသင်လမ်းကြောင်းနဲ့ အလုပ်အကိုင်ရည်မှန်းချက်တွေကို နှိုင်းယှဉ်ပါ။')
 cards=[]
 for i,(p,n) in enumerate(zip(P,N)):
  subj,ug,pg,f,en,my=n; note=t(en,my);name=p['name'];urls=p['urls'];code=codes[i];link=path+code+'/'
  state='revoked' if i==2 else 'plan' if i in [5,19,21] else 'listed'
  org={9:'London and South East University Group',26:'Aston University · Birmingham',19:'University of the West of England',24:'Roehampton University',25:'University of Hertfordshire Higher Education Corporation',7:"Regent’s University London Limited",8:"St. Clare’s, Oxford"}.get(i,name)
  badge=f'<span class="badge {state}">{status[state]}</span>'
  special=t('Aston University overall · West Midlands. London has no separate rank here.','Aston တက္ကသိုလ်တစ်ခုလုံး၏ West Midlands ရလဒ်ပါ။ လန်ဒန်ကျောင်းခွဲ သီးခြားအဆင့် မဟုတ်ပါ။') if i==26 else ''
  head=hero(path,title,name,p['city']+' · '+p['nation'])+'<section class="profile">'+banner
  labels=[t('Foundation route','အကြိုတန်း'),p['top'],ug,pg,t('Doctoral study','ပါရဂူသင်တန်း')]
  if i==26:labels[3]='MSc · Advanced Computer Science, Business Analytics, Cyber Security Management, Data Science, Global Business and Management, Project Management'
  if i==1:labels[4]='Computing research'
  if i==7:labels[4]='Collaborative research degree · confirm intake'
  if i==17:labels[0]='Business pathway · 2025/26 example'
  if i==25:labels[4]='Physics research'
  if i==9:labels[4]='Human Sciences'
  if i==18:labels[4]='Cosmology and Astrophysics'
  if i==17:labels[4]="Engineering research"
  if i==10:labels[4]='Meteorology'
  if i==25:labels[0]='International Business with Foundation Year'
  if i==19:labels[0]='International Business with Foundation Year'
  if i==5:labels[0]='Accounting and Finance with Foundation Year'
  if i==15:labels[0]='Design Engineering with integrated foundation'
  if i==7:labels[0]='International Business with Foundation'
  if i==9:labels[0]='Biology (Extended)'
  if i==8:labels[0]='University Foundation Programme'
  def group(j):
   s=labels[j].lower()
   if j==0:return 'prep'
   if j==4 and labels[j] in ['Doctoral study','ပါရဂူသင်တန်း']:return 'research'
   if 'game' in s:return 'games'
   if 'engineering' in s:return 'engineering'
   if re.search('computer science|computing|data analytics',s):return 'computing'
   if re.search('business|finance|management|accounting|hospitality|tourism',s):return 'business'
   if re.search('photography|fashion|design|jewellery',s):return 'arts'
   if re.search('health|sport|nursing',s):return 'health'
   if 'international relations' in s:return 'education'
   if j==1:return 'other'
   return subj
  routeMap={levels[j]:[group(j)] for j in range(5) if urls[j]}
  if i==7:routeMap["PhD"]=["research"]
  if i==26:routeMap['PG']=['computing','business']
  if i==9:routeMap['PG']=['health','science']
  if i==25:routeMap['PhD']=['science']
  if i==1:routeMap['PhD']=['computing']
  if i==20:routeMap['PG']=['other']
  if i==18:routeMap['PhD']=['science']
  if i==24:routeMap['PG']=['health']
  for k in routeMap:
   if k=='PhD' and 'research' in routeMap[k]:routeMap[k]=['research']
  badges=''.join(f'<span>{k}</span>' for k in routeMap)
  courseRows=''.join('<div><b>'+levels[j]+'</b><div>'+(a(urls[j],labels[j]) if urls[j] else t('No confirmed example','အတည်ပြုထားသည့် နမူနာ မရှိပါ'))+'</div></div>' for j in range(5))
  check=t('Confirm the current intake, international availability, fees and placement terms. A top-up requires individual credit assessment. Earlier course guides are for reference.','လက်ရှိအတန်း၊ နိုင်ငံတကာဝင်ခွင့်၊ ကျောင်းလခနဲ့ အလုပ်သင်စည်းကမ်းတွေကို စစ်ပါ။ Top-up အတွက် ခရက်ဒစ်ကို တစ်ဦးချင်း စစ်ဆေးပါတယ်။ အဟောင်းတွေကို ကိုးကားဖို့သာ သုံးပါ။')
  summary=' · '.join(dict.fromkeys(v for v in [ug,pg if i!=20 else '',p['top']] if v)) or 'University preparation'
  if i==26:summary='Business · Computer Science · Data Science · Cyber Security'
  if i==2:summary=t('Licence revoked · No new Student sponsorship','လိုင်စင် ရုပ်သိမ်းထား၍ Student sponsor အသစ် မပေးနိုင်ပါ')
  if i==8:summary='University Foundation Programme'
  h=head+'<h2>'+t('Student sponsorship','ကျောင်း၏ ဗီဇာထောက်ခံခွင့်')+'</h2>'+badge+' '+esc(org)
  if i==9:h+=' · '+source('green','Group merger')
  if i==2:h+=' · '+source('bnu','Home Office · 3 Dec 2026')
  if i==26:h+='<p>'+t('Check the CAS issuer and London teaching address directly.','CAS ထုတ်ပေးမယ့်အဖွဲ့နဲ့ လန်ဒန်သင်ကြားရေးလိပ်စာကို တိုက်ရိုက်စစ်ပါ။')+'</p>'
  h+='<p>'+sponsorNote+'</p>'+gov+'<h2>'+t('Study routes','ပညာသင်လမ်းကြောင်းများ')+'</h2><div class="routes">'+courseRows+'</div><p class="note">'+check+'</p>'
  h+='<h2>'+focus[f]+'</h2><p>'+note+'</p>'+a(urls[5],t('University evidence','ကျောင်း၏ ကိုးကားချက်'))+'<h2>'+t('UK and regional rankings','ယူကေနှင့် ဒေသအဆင့်များ')+'</h2><b class="parent">'+special+'</b>'+rank(p)+'<p class="note">'+rates+'</p>'
  h+='<div class="actions">'+a(path,title,'btn')+a(p['site'],t('University website','ကျောင်းဝက်ဘ်ဆိုက်'))+(enquiry(name) if i!=2 else '')+'</div></section>'
  write(code,name+' · '+title,summary,h)
  tags=json.dumps(routeMap,separators=(',',':'))
  search=' '.join([name,code,p['city'],p['nation'],*labels,summary,{'london-met':'LMU','queens-belfast':'QUB','uwe-bristol':'UWE','aston-london':'Aston University London'}.get(code,'')])
  card=f'''<article class="uni" data-note="{esc(note)}" data-key="{code}" data-state="{state}" data-focus="{f}" data-nation="{p['nation']}" data-search="{esc(search)}" data-routes="{esc(tags)}" data-rank="{str(p['cug'] or 999).strip('=')}" data-guardian="{p['guardian'] or 999}">
  <div class="place">{p['city']} · {focus[f]}</div><h3>{a(link,name)}</h3>{badge}<p>{esc(summary)}</p><div class="tags">{badges}</div><div class="parent">{special}</div>{rank(p)}<div class="actions">{a(link,go,'btn')}<label><input class="pick" type="checkbox" aria-label="{compare} {esc(name)}"> {compare}</label></div></article>'''
  cards.append(card)
 h=hero(home+'#countries',t('Destinations','နိုင်ငံများ'),title,intro)+'<section id="directory">'+banner
 h+='<div class="quick">'+a(path+'aston-london/','Aston University London')+a('#pathways',t('Pathways','အကြိုတန်းများ'))+a('#method',t('Sources & method','ကိုးကားချက်များ'))+a(home+'#budget',t('Budget planner','စရိတ်တွက်ရန်'))+'</div>'
 h+='<h2>'+t('Find your study route','ပညာသင်လမ်းကြောင်း ရှာပါ')+'</h2>'
 h+='<form id="filters"><label>'+t('University, city or course','ကျောင်း၊ မြို့၊ သင်တန်း')+'<input id="q" type="search" placeholder="Aston, London, Robotics…"></label>'
 h+=opts('level',t('Study level','ပညာရေးအဆင့်'),dict(zip(levels,t(['Foundation','Top-up','UG · Undergraduate','PG · Postgraduate','PhD · Doctoral'],['Foundation · အကြို','Top-up · ဘွဲ့ဆက်တက်ရန်','UG · ဘွဲ့ကြို','PG · ဘွဲ့လွန်','PhD · ပါရဂူ']))))
 h+=opts('subject',t('Subject examples','ဘာသာရပ်များ'),subjects|{'research':t('General doctoral routes','ပါရဂူ အထွေထွေ'),'other':t('General course directories','အထွေထွေ သင်တန်းစာရင်း')})
 h+=opts('focus',t('Featured opportunity','အထူးဖော်ပြချက်'),focus)+opts('nation',t('Home nation','ကျောင်းအခြေစိုက်ရာ'),{k:k for k in ['England','Scotland','Wales','Northern Ireland']})
 h+='<label>'+t('Sort by','စီရန်')+'<select id="sort"><option value="name">'+t('Name A–Z','ကျောင်းအမည်')+'</option><option value="rank">CUG 2027</option><option value="guardian">Guardian 2027</option></select></label></form>'
 h+='<p class="note">'+t('The level and subject filters match linked examples, not the full prospectus. Research and industry labels highlight one opportunity per institution. Check teaching locations by course.','အဆင့်နဲ့ဘာသာရပ် ရွေးချယ်မှုက ဖော်ပြထားတဲ့နမူနာတွေကိုသာ ရှာပေးပါတယ်။ သုတေသနနဲ့ လုပ်ငန်းချိတ်ဆက်မှုက ကျောင်းတစ်ခုစီရဲ့ နမူနာတစ်ခုပါ။')+'</p>'
 h+='<details><summary>'+t('Sponsor checks · 3 action plans and 1 revoked licence','ထောက်ခံခွင့် စစ်ဆေးချက် · ပြင်ဆင်ရေး ၃ ကျောင်း၊ ရုပ်သိမ်း ၁ ကျောင်း')+'</summary><p>London South Bank University · UWE Bristol · University for the Creative Arts</p><p>'+sponsorNote+'</p>'+gov+'<p>'+a(path+'bnu/',t('Buckinghamshire New University · licence revoked','Buckinghamshire New University · လိုင်စင်ရုပ်သိမ်း'))+'</p></details>'
 h+='<div class="row tools"><strong id="count" aria-live="polite"></strong><label><input id="show" type="checkbox"> '+t('Include revoked listing','ရုပ်သိမ်းထားသော ကျောင်းပါ ပြရန်')+'</label><button id="clear">'+t('Reset filters','ပြန်စမယ်')+'</button><button id="compare" disabled>'+compare+'</button></div><p id="empty" hidden>'+t('No examples match. Clear a filter or search by university.','ကိုက်ညီတဲ့နမူနာ မရှိပါ။ ရွေးချယ်မှု လျှော့ပြီး ပြန်ရှာပါ။')+'</p>'
 h+='<dialog><button id="close">'+t('Close comparison','ပိတ်ရန်')+'</button><div id="comparison"></div></dialog><div id="schools">'+''.join(cards)+'</div></section>'
 h+='<div class="light"><section id="pathways"><h2>'+t('Pathway providers','အကြိုသင်တန်း ပံ့ပိုးသူများ')+'</h2><p>'+t('Check the teaching centre, progression conditions and actual sponsor. The same visa restriction applies to Student visa applications for pathways.','သင်ကြားရာဌာန၊ ဘွဲ့ဆက်တက်ခွင့်နဲ့ sponsor ကို စစ်ပါ။ အကြိုတန်းအတွက် Student ဗီဇာလျှောက်ရင်လည်း ကန့်သတ်ချက် အကျုံးဝင်ပါတယ်။')+'</p><div class="actions">'+''.join(a(u,n) for n,u,*_ in json.load(open('uk.json'))[27:])+'</div></section></div>'
 h+='<section id="method"><h2>'+t('How to compare universities','ကျောင်းတွေကို နှိုင်းယှဉ်နည်း')+'</h2><p>'+rates+'</p>'+source('cug','Complete University Guide')+' · '+source('guardian','Guardian University Guide')+'<p>'+t('A study of British league tables highlights how the choice of indicators matters to students. Compare modules and facilities before using the overall rank to narrow your choices.','အဆင့်တွက်တဲ့ အချက်တွေအလိုက် ရလဒ်ကွာနိုင်လို့ သင်ရိုးနဲ့ သင်ကြားရေးပစ္စည်းတွေကိုပါ နှိုင်းယှဉ်ပါ။')+' '+source('paper','Quality in Higher Education')+'</p><p>'+t('A study of 268 accounting and finance students found higher final-year marks after placements. This is one cohort. Ask about employer selection and placement costs. For a PhD, check recent work and supervisor availability.','စာရင်းကိုင်နဲ့ ဘဏ္ဍာရေးကျောင်းသား ၂၆၈ ဦးကို လေ့လာရာမှာ အလုပ်သင်ပြီးနောက် နောက်ဆုံးနှစ်အမှတ် ပိုကောင်းလာတာ တွေ့ပါတယ်။ အလုပ်သင်စရိတ်နဲ့ ရွေးချယ်ပုံကို မေးပါ။ ပါရဂူအတွက် ကြီးကြပ်သူ ရှိမရှိ စစ်ပါ။')+' '+source('placement','University of Bath')+' · '+source('kef','UKRI · KEF')+'</p></section><script src="/uk.js"></script>'
 write('',title,intro,h)
 front=Path('dist'+home+'index.html')
 s=front.read_text()
 if title not in s:s=s.replace('<p class="shortcut">', '<p class="shortcut">'+a(path,title)+' · ')
 if 'class="uknotice"' not in s:s=s.replace('<section id="countries">','<section id="countries"><div class="uknotice" style="margin-bottom:26px">'+a(path,notice)+'</div>')
 front.write_text(s)
Path('dist/sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+'/'+(f.parent.relative_to('dist').as_posix()+'/' if f.parent!=Path('dist') else '')+'</loc></url>' for f in sorted(Path('dist').rglob('index.html')))+'</urlset>')
