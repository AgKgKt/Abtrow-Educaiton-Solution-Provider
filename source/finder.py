import hungary
import json,re,html,urllib.parse
from pathlib import Path
from xml.etree import ElementTree as ET
from build import base
raw=json.load(open('courses.json'))
facts=json.load(open('facts.json'));fees=facts['fees']
guides=[s.strip().split('|') for s in open('guide.txt')]
names={k:u for u,k,n in raw}; links={r[0]:l for r,l in zip(guides,facts['l'])}
mm='မြန်မာ'
def typ(n):
 for j,r in enumerate(['BIC Partner|foundation|Pre-|Preparatory|Premedical|Language Courses|Pre Med','PhD','MD\\)|PharmD|Undivided','Postgraduate','Minor','Major|BSc|BA\\)','MSc|MA\\)|MBA|LL.M']):
  if re.search(r,n,re.I):return j
 raise ValueError(n)
sub=['Business & economics','Engineering','Computing & data','Health & medicine','Arts & media','Science & agriculture','Society & education','Other']
submm=['စီးပွားရေး','အင်ဂျင်နီယာ','ကွန်ပျူတာနှင့် ဒေတာ','ကျန်းမာရေး','အနုပညာနှင့် မီဒီယာ','သိပ္ပံနှင့် စိုက်ပျိုးရေး','လူမှုရေးနှင့် ပညာရေး','အခြား']
def subject(n):
 a=[]
 for i,r in enumerate(['business|econom|management|finance|marketing|tourism|commerce|lean','engineer|architecture|construction|vehicle|pilot','computer|data|intelligence|cyber|informatics|IT Track|IT Programs|autonomous systems|digital','medic|nurs|dent|pharma|health|physio|nutrit|psycholog|pre med|sport','art |design|film|media|communication|music|instrument|singing|animation|cinema|journalism','biolog|biotech|agri|chem|physics|math|earth|geogra|food|environment|horticultur|plant|crop|animal','language|english|relation|education|teaching|law|history|social|sociolog|hungarian|philolog|studies|philosoph|romology|pedagogy|linguist|politic']):
  if re.search(r,n,re.I):a.append(str(i))
 return ' '.join(a or ['7'])
manual={}
for ids,v in [([0,1,2],4500),([3,4,5],3000),([13],3200),([21],3500),([40],4000),([44,45,47,53,54],3000),([49,51,52],2175),([55],2900),([56],3400),([62,63],3500),([66],8000),([67],7900),([68],5420),([95],3200),([105],4000),([121],4300),([131,132,135],3500),([137,146],3900),([138,139,141,147,149],4990),([142,143,145],3600),([144],4100),([148],3990),([166],2900),([173],-16750),([174],-17350),([213,214],-19500),([215],-8000),([236],-8000),(range(273,287),-6500),([281],-12500),([283],-16900),([286],-10000)]:
 for i in ids: manual[i]=v
manual.update({75:2600,87:2200,81:3500,86:2500,89:2300,151:-4000,156:2800,159:4500,165:2500,172:2500,177:4500,181:2200,185:3300,206:-6000,209:-7500,210:-10000,245:-8500,246:-6000,249:-8000,251:-5500,252:-5500,254:-8000,265:-7000})
def price(i,k,n):
 f=manual.get(i,fees.get(k+n,0))
 if k=='UD' and i not in manual:
  f=-fees.get('UD'+n.split(' (')[0]+(' UG' if typ(n)==5 else ' PG'),0) if typ(n) in [5,6] else 0
 return f
def tx(a,b):return b if m else a
def a(h,t):return f'<a href="{html.escape(h)}">{html.escape(t)}</a>'
def options(items):return ''.join(f'<option value="{k}">{v}</option>' for k,v in items)
def contact(k,n):
 return 'mailto:ab4trow@gmail.com?subject='+urllib.parse.quote('Hungary enquiry | '+k+' | '+n)+'&body='+urllib.parse.quote(tx('Please confirm the next intake, fees, English requirements and funding options. My latest qualification is ','ကျောင်းဝင်ချိန်၊ ကျောင်းလခ၊ အင်္ဂလိပ်စာနဲ့ ပညာသင်ဆုအကြောင်း သိချင်ပါတယ်။ ကျွန်တော်/ကျွန်မရဲ့ ပညာအရည်အချင်းက '))
for m in [0,1]:
 home=tx('/','/my/');path=home+'study-in-hungary/';root=Path('dist'+path)
 src=(root/'index.html').read_text()
 header=src.split('<main>')[0].replace('</head>','').replace('<body>','<link rel="stylesheet" href="/finder.css"><link rel="stylesheet" href="/uk.css"><link rel="stylesheet" href="/de.css"><link rel="stylesheet" href="/vn.css"><link rel="stylesheet" href="/hu.css"></head><body>')
 foot=src[src.index('<footer'):]
 levels=tx(['Foundation & pathways','Doctoral','One-tier degree','Postgraduate diploma / course','Minor','Bachelor’s & majors','Master’s / LL.M.'],['အကြိုတန်းနှင့် ဆက်တက်လမ်းကြောင်း','ပါရဂူ','တစ်ဆက်တည်းဘွဲ့','ဘွဲ့လွန်သင်တန်း','တွဲဖက်ဘာသာ','ဘွဲ့ကြိုနှင့် အထူးပြုဘာသာ','မဟာဘွဲ့ / LL.M.'])
 finder=tx('Hungary course finder','ဟန်ဂေရီ သင်တန်းရှာရန်')
 funds=tx('Scholarships','ပညာသင်ဆုများ')
 def page(k):return path+k.lower()+'/'
 def record(i):
  u,k,n=raw[i];f=price(i,k,n);j=typ(n);s=subject(n)
  if i==13:n='Pre-Engineering'
  if i in range(6,13):n=n.replace('BIC Partner Pathway:','BIC pathway ·')
  if i==133:n='Finance and Accounting · confirm degree title'
  unit='usdyear' if k=='UD' or i in [173,174] else ('usdsem' if f<0 else 'eursem')
  label=tx('Confirm tuition','ကျောင်းလခ မေးရန်')
  if f:
   label=('USD ' if f<0 else '€')+f'{abs(f):,}'+(' / '+tx('year','နှစ်') if unit=='usdyear' else ' / '+tx('semester','စာသင်နှစ်ဝက်'))
   if k=='BME' and i!=13:label=label.replace('/ '+tx('semester','စာသင်နှစ်ဝက်'),tx('first semester','ပထမနှစ်ဝက်'))
  period={'UD':'2027/28','UoD':'2027/28','METU':'2026/27','SZTE':'2026/27','ELTE':'2027','IBS':'Feb 2027'}.get(k,tx('Published rate','ထုတ်ပြန်ကြေး')) if f else tx('Ask for latest rate','လက်ရှိနှုန်း စစ်ပါ')
  dates={'BGE':'31 May 2027','UD':'15 May 2027','METU':'30 Jun 2027'}.get(k) if i>12 else None
  if i in [59,153]:dates='31 May 2027'
  if i==95:dates='30 Apr 2027'
  if i in [3,4,5]:dates='15 Jul 2027'
  if i in [105,121]:dates='31 Dec 2026'
  if dates:period+='<br>'+tx('Apply by ','နောက်ဆုံးရက် ')+dates
  return f'<div class="course" data-school="{k}" data-aid="{int(k in ["UD","IBS","PTE"])}" data-level="{j}" data-sub="{s}" data-unit="{unit}" data-fee="{abs(f)}"><div><small>{levels[j]} · {k}</small><h3>{html.escape(n)}</h3>{a(page(k),u)}</div><div><strong>{label}</strong><small>{period}</small></div><div>{a(contact(k,n),tx("Enquire","မေးမြန်းရန်"))}</div></div>'
 rows=[record(i) for i in range(len(raw))]
 if not m:print('fees',sum(bool(price(i,k,n)) for i,(_,k,n) in enumerate(raw)))
 warning=tx('Reviewed 16 December 2026 for non-EU applicants. These listings include pathways and minors. Check the linked university before applying. Earlier fees are estimates for planning. Dates and language rules apply only to the examples named.','၂၀၂၆ ဒီဇင်ဘာ ၁၆ တွင် EU ပြင်ပကျောင်းသားများအတွက် စစ်ဆေးထားပါတယ်။ အကြိုတန်းနဲ့ တွဲဖက်ဘာသာတွေ ပါပါတယ်။ ယခင်ကျောင်းလခကို ခန့်မှန်းဖို့သာ သုံးပါ။ ဖော်ပြထားတဲ့ ရက်စွဲနဲ့ ဘာသာစကားသတ်မှတ်ချက်တွေက သက်ဆိုင်ရာ နမူနာအတွက်သာ ဖြစ်ပါတယ်။')
 def save(k,title,desc,content):
  pre=re.sub('<title>.*?</title>',f'<title>{title} | Abtrow Myanmar</title>',header)
  pre=re.sub('<meta name="description" content=".*?">',f'<meta name="description" content="{html.escape(desc)}">',pre)
  if k:pre=pre.replace('study-in-hungary/','study-in-hungary/'+k.lower()+'/')
  p=root/k.lower();p.mkdir(exist_ok=True)
  (p/'index.html').write_text(pre+'<main class="hu uk de vn magyar">'+content+'</main>'+foot)
 def hero(title,subtitle,back,bt):
  return f'<div class="sky"><section>{a(back,bt)}<h1>{title}</h1><p>{subtitle}</p><div class="actions"><a class="btn" href="#courses">{tx("Find a course","သင်တန်းရှာရန်")}</a>{a(path+"#funding",funds)}{a(home+"#budget",tx("Cost planner","စရိတ်တွက်ရန်"))}</div></section></div>'
 for no,(k,en,my) in enumerate(guides):
  title=names[k];desc=tx(en,my);indices=[i for i,r in enumerate(raw) if r[1]==k]
  refs=[tx('Fees & programme','ကျောင်းလခနှင့် သင်တန်း'),tx('Admissions','ဝင်ခွင့်'),tx('Requirements','လိုအပ်ချက်များ'),tx('Partner routes','ဆက်တက်နိုင်သောကျောင်းများ')]
  if k=='ELTE':refs[1]=tx('Faculty fee page','ဌာနကျောင်းလခ')
  if k in ['PTE','UD','IBS']:refs[2]=funds
  if k=='IBS':refs[1]='Health Management'
  if k=='McDaniel':refs[2]=tx('Calendar','ပြက္ခဒိန်')
  h=hero(title,tx('Study in Hungary','ဟန်ဂေရီမှာ ပညာသင်ရန်')+' · '+k,path,finder)
  h+='<section class="quick">'+a(path+"#visa",tx("Student visa","ကျောင်းသားဗီဇာ"))+a(path+"#schools",tx("Compare universities","နှိုင်းယှဉ်ရန်"))+"</section>"
  h+='<section><h2>'+tx('Admission notes','ဝင်ခွင့်မှတ်စု')+'</h2><p>'+desc+'</p><div class="actions">'+''.join(a(u,refs[i]) for i,u in enumerate(links[k]))+'</div>'
  if k in ['HUSS','KJU','DGU']:h+='<p>'+tx('Only the BIC pathway is listed below. The example degree fee excludes the foundation course.','အောက်မှာ BIC အကြိုလမ်းကြောင်းသာ ပါပါတယ်။ ဘွဲ့ကြေးနမူနာမှာ အကြိုသင်တန်းကြေး မပါပါ။')+'</p>'
  h+='<p class="note">'+warning+'</p><h2 id="courses">'+tx('Courses and pathways','သင်တန်းနှင့် လမ်းကြောင်းများ')+'</h2>'+''.join(rows[i] for i in indices)+'</section>'
  save(k,title+' · Hungary',desc,h)
 h=hero(tx("Study in Hungary","ဟန်ဂေရီမှာ ပညာသင်ကြမယ်"),tx('Explore 301 courses and pathways at 15 institutions for your 2027 study plans.','၂၀၂၇ အတွက် ကျောင်း ၁၅ ကျောင်းမှ သင်တန်းနှင့် ပညာရေးလမ်းကြောင်း ၃၀၁ ခုကို ရှာဖွေပါ။'),home,tx('Abtrow home','ပင်မစာမျက်နှာ'))
 h+=hungary.intro(tx,a)
 h+='<section id="courses"><h2>'+finder+'</h2><form id="filters"><label>'+tx('Search by course or university','သင်တန်း သို့မဟုတ် ကျောင်းအမည်')+'<input type="search" placeholder="Electrical Engineering, BME…" id="query"></label>'
 for id,name,opts in [('school',tx('Institution','ကျောင်း'),sorted(names.items(),key=lambda v:v[1])),('level',tx('Study level','အတန်းအဆင့်'),enumerate(levels)),('sub',tx('Subject','ဘာသာရပ်'),enumerate(tx(sub,submm))),('unit',tx('Tuition currency and period','ကျောင်းလခနှင့် ကာလ'),[('eursem','EUR / '+tx('semester','စာသင်နှစ်ဝက်')),('usdyear','USD / '+tx('year','နှစ်')),('usdsem','USD / '+tx('semester','စာသင်နှစ်ဝက်'))])]:
  h+=f'<label>{name}<select id="{id}"><option value="">{tx("All","အားလုံး")}</option>{options(opts)}</select></label>'
 h+='<label>'+tx('Maximum tuition','အများဆုံးကျောင်းလခ')+'<input type="number" id="cap" min="0" disabled placeholder="'+tx('Choose currency first','ငွေကြေး အရင်ရွေးပါ')+'"></label></form><label class="fundonly"><input id="aid" type="checkbox">'+tx('Only institutions with a linked funding guide (eligibility varies)','ပညာသင်ဆုလမ်းညွှန်ပါ ကျောင်းများသာ ပြရန်')+'</label><p class="note">'+warning+' '+tx('Select a currency and period to filter published amounts only.','ငွေကြေးနဲ့ ကာလ ရွေးရင် ကြေးဖော်ပြထားတဲ့ သင်တန်းတွေပဲ ပြပါမယ်။')+'</p>'
 h+='<div class="row"><h3 aria-live="polite"><span id="count">301</span> '+tx('results','ခု တွေ့ရှိပါတယ်')+'</h3><button id="clear">'+tx('Reset filters','ပြန်စမယ်')+'</button>'+a('#results',tx('Jump to courses ↓','သင်တန်းများသို့ ↓'))+'</div>'+hungary.cards(tx,a,raw,names,guides,page,typ)+'<div id="results"><h2>'+tx('Courses and pathways','သင်တန်းနှင့် လမ်းကြောင်းများ')+'</h2><p id="empty" hidden>'+tx('No matches. Reset the filters or try another subject.','ကိုက်ညီတဲ့ သင်တန်းမရှိပါ။ စစ်ထုတ်မှုကို ပြန်စပါ။')+'</p>'+''.join(rows)+'</div><button hidden id="more">'+tx('Show more courses','ထပ်ကြည့်ရန်')+'</button></section>'
 h+='<div class="light" id="funding"><section><h2>'+funds+'</h2>'
 for name,url,info in [('Stipendium Hungaricum',facts['sh'],tx('2027/28 deadline · 15 January 2027 at 14:00 CET. Check your citizenship, sending partner and eligible study fields first. Myanmar eligibility has not been confirmed.','၂၀၂၇ ဇန်နဝါရီ ၁၅၊ ဥရောပအလယ်ပိုင်းစံတော်ချိန် ၁၄ နာရီ နောက်ဆုံးပါ။ နိုင်ငံသား၊ စေလွှတ်အဖွဲ့နဲ့ ဘာသာရပ်ကို အရင်စစ်ပါ။ မြန်မာနိုင်ငံသား လျှောက်ခွင့် အတည်မပြုရသေးပါ။')),('IBS Starter Scholarship',links['IBS'][2],tx('Eligible bachelor’s applicants can receive 25% off the first semester. Check the academic criteria and application steps.','သတ်မှတ်ချက်ပြည့်မီတဲ့ ဘွဲ့ကြိုကျောင်းသားများ ပထမနှစ်ဝက် ၂၅% လျှော့ကြေးရနိုင်ပါတယ်။')),('University of Debrecen',links['UD'][2],tx('Eligible enrolled students can earn a reduction of up to 20% for a semester. Budget for full tuition at entry.','တက်ရောက်နေတဲ့ အရည်အချင်းပြည့်မီသူများ တစ်နှစ်ဝက်အတွက် ၂၀% အထိ လျှော့ကြေးရနိုင်ပါတယ်။ စတက်ချိန်အတွက် အပြည့်တွက်ပါ။')),('University of Pécs',links['PTE'][2],tx('Check the faculty list for awards in your field and whether you must already be enrolled.','သက်ဆိုင်ရာဌာနရဲ့ ပညာသင်ဆုနဲ့ ကျောင်းတက်နေသူဖြစ်ဖို့ လိုမလို စစ်ပါ။'))]:
  h+='<h3>'+a(url,name)+'</h3><p>'+info+'</p>'
 h+='</section></div><script src="/hungary.js"></script>'
 save('',finder,tx('Compare study options in Hungary for Myanmar students, including tuition fees, scholarships, 2027 deadlines and English requirements.',warning),h)
 front=Path('dist'+home+'index.html')
 front.write_text(front.read_text().replace('</article>',f'<p class="shortcut">{a(path,finder)}</p></article>'))
Path('dist/sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+'/'+str(f.parent.relative_to('dist')).replace('.','').strip('/')+('/' if f.parent!=Path('dist') else '')+'</loc></url>' for f in sorted(Path('dist').rglob('index.html')))+'</urlset>')
import runpy; runpy.run_path('uk.py')
runpy.run_path('germany.py')
runpy.run_path('vietnam.py')
runpy.run_path('singapore.py')
runpy.run_path('abroad.py')
runpy.run_path('planner.py')
runpy.run_path('visa.py')
runpy.run_path('stories.py')
runpy.run_path('redesign.py')
runpy.run_path('og.py')
