"""New Zealand, Malaysia and Canada: country guide, university finder and one profile page per institution.

Data: abroad.json (public research only). Myanmar text for lines the research gives only in English is below.
Runs after singapore.py, before planner.py / visa.py / stories.py, which add the cost, visa and story links.
"""
from pathlib import Path
from html import escape as esc
from urllib.parse import quote
import json, re

base = 'https://pages.invalid'
DATA = json.load(open('abroad.json', encoding='utf8'))
IMG = {'new-zealand': 6, 'malaysia': 7, 'canada': 8}
CREDITS = json.load(open('photo-credits.json', encoding='utf8'))
NAME_MY = {'new-zealand': 'နယူးဇီလန်', 'malaysia': 'မလေးရှား', 'canada': 'ကနေဒါ'}
DIGITS = str.maketrans('0123456789', '၀၁၂၃၄၅၆၇၈၉')
LEVELS = ['Pathway', 'Associate', 'Diploma', 'UG', 'PG']
LEVEL_LABEL = {'Pathway': ('Pathway · progression college', 'Pathway · ဆက်တက်လမ်းကြောင်း'),
               'Associate': ('Associate degree', 'Associate ဘွဲ့'),
               'Diploma': ('Diploma', 'Diploma · ဒီပလိုမာ'),
               'UG': ('UG · Undergraduate', 'UG · ဘွဲ့ကြို'), 'PG': ('PG · Postgraduate', 'PG · ဘွဲ့လွန်')}
SUBJECT_KEY = {'Business and finance': 'b', 'Computing': 'c', 'Engineering and design': 'e', 'Health and nursing': 'h',
               'Agriculture and environment': 'g', 'Hospitality and tourism': 't', 'Arts': 'a'}
SUBJECT_LABEL = {'b': ('Business & finance', 'စီးပွားရေး'), 'c': ('Computing', 'ကွန်ပျူတာ'),
                 'e': ('Engineering & design', 'အင်ဂျင်နီယာ'), 'h': ('Health & nursing', 'ကျန်းမာရေး'),
                 'g': ('Agriculture & environment', 'ပတ်ဝန်းကျင်'), 't': ('Hospitality & tourism', 'ခရီးသွားနှင့် ဝန်ဆောင်မှု'),
                 'a': ('Arts', 'ဝိဇ္ဇာ')}
NOTE_MY = {
    'Compare compulsory modules, placement availability and extra term fees.': 'မဖြစ်မနေယူရမယ့် ဘာသာရပ်တွေ၊ လက်တွေ့ဆင်းခွင့်နဲ့ အပိုစာသင်ကာလကြေးတွေကို နှိုင်းယှဉ်ပါ။',
    'Check maths, programming modules and separate co-op selection.': 'သင်္ချာ၊ ပရိုဂရမ်းမင်း ဘာသာရပ်တွေနဲ့ co-op အလုပ်သင်ရွေးချယ်မှုကို သီးခြားစစ်ပါ။',
    'Check maths and physics prerequisites and recognition at this campus.': 'သင်္ချာနဲ့ ရူပဗေဒ ကြိုတင်လိုအပ်ချက်နဲ့ ဒီကျောင်းဝင်းက ဘွဲ့အသိအမှတ်ပြုမှုကို စစ်ပါ။',
    'Request progression grades, credit awarded and time to complete the receiving degree.': 'ဆက်တက်ဖို့လိုတဲ့အမှတ်၊ ရမယ့်ခရက်ဒစ်နဲ့ ဆက်တက်မယ့်ဘွဲ့ ပြီးဖို့ကြာချိန်ကို စာနဲ့တောင်းပါ။',
    'Confirm placement, language and professional registration rules separately.': 'လက်တွေ့ဆင်းရမယ့်နေရာ၊ ဘာသာစကားနဲ့ လုပ်ငန်းလိုင်စင်မှတ်ပုံတင်ခြင်း စည်းကမ်းတွေကို သီးခြားစီ အတည်ပြုပါ။',
    'Check practical hours, placement fees and equipment costs.': 'လက်တွေ့နာရီ၊ လက်တွေ့ဆင်းကြေးနဲ့ ပစ္စည်းစရိတ်ကို စစ်ပါ။',
    'Check fieldwork, equipment and travel costs.': 'ကွင်းဆင်းလေ့လာမှု၊ ပစ္စည်းကိရိယာနဲ့ ခရီးစရိတ်ကို စစ်ပါ။',
    'Ask which majors accept prior study credits.': 'ယခင်သင်ခဲ့တဲ့ ခရက်ဒစ်ကို ဘယ်အဓိကဘာသာတွေက လက်ခံသလဲ မေးပါ။',
}
# extra sentences after the standard note: public wording (EN, MY)
EXTRA = {
    'Drive says WelTec. Verify Whitireia campus and awarding provider.':
        ('Confirm whether teaching is at the Whitireia or WelTec campus and who awards the degree.',
         'Whitireia နဲ့ WelTec ဘယ်ကျောင်းဝင်းမှာ သင်မလဲ၊ ဘွဲ့ကို ဘယ်သူပေးမလဲ အတည်ပြုပါ။'),
    'April and September listed. Four years including placement year. International fee MYR 49,500 per year. Verify extras.':
        ('April and September intakes are listed. Four years including the placement year. International fee MYR 49,500 per year. Check extra charges.',
         'ဧပြီနဲ့ စက်တင်ဘာ အတန်းဖွင့်ချိန် ဖော်ပြထားပါတယ်။ လက်တွေ့ဆင်းနှစ်အပါအဝင် ၄ နှစ်ပါ။ နိုင်ငံတကာကျောင်းလခ တစ်နှစ် MYR 49,500 ပါ။ အပိုကြေးတွေ စစ်ပါ။'),
    'September and January listed. Confirm year of entry.':
        ('September and January intakes are listed. Confirm your year of entry.',
         'စက်တင်ဘာနဲ့ ဇန်နဝါရီ အတန်းဖွင့်ချိန် ဖော်ပြထားပါတယ်။ ဝင်ခွင့်ရမယ့်နှစ်ကို အတည်ပြုပါ။'),
}
MY_TEXT = {
    'new-zealand': {
        'admissions': 'University of Auckland လျှောက်မယ့်သူတွေက ကိုယ်ရေးအထောက်အထားနဲ့ တရားဝင်အမှတ်စာရင်း ပြင်ထားပါ။ နောက်ဆုံးရလဒ်ထွက်ရင် တင်ပေးပြီး လိုအပ်ရင် အင်္ဂလိပ်စာအထောက်အထားနဲ့ မှန်ကန်ကြောင်းအတည်ပြုထားတဲ့ ဘာသာပြန်တွေ ပေးပါ။',
        'work': 'ဗီဇာက ခွင့်ပြုထားရင် အရည်အချင်းပြည့်မီတဲ့ ကျောင်းသားတွေ တစ်ပတ် ၂၅ နာရီအထိ အလုပ်လုပ်နိုင်ပါတယ်။ အလုပ်မလက်ခံခင် ကိုယ့်ဗီဇာစည်းကမ်းကို စစ်ပါ။ အလုပ်ဝင်ငွေကို အားမကိုးဘဲ ဘတ်ဂျက်တွက်ပါ။',
        'fees': [('တစ်နှစ် NZD 35,000–55,000', 'ဘွဲ့ကြိုသင်တန်း တစ်နှစ်စာ ကျောင်းလခ ခန့်မှန်းအပိုင်းအခြားပါ။ အထူးပြုသင်တန်းတွေက ပိုများနိုင်ပါတယ်။'),
                 ('NZD 20,000', 'တက္ကသိုလ်ကျောင်းသား တစ်နှစ်စာ နေထိုင်စရိတ်ပြငွေပါ။ တစ်နှစ်အောက်သင်တန်းဆိုရင် တစ်လ NZD 1,667 ပါ။ အပြန်ခရီးစရိတ် သီးခြားပါ။ Auckland မှာ တစ်နှစ် NZD 20,000–27,000 ခန့် ကုန်နိုင်ပါတယ်။')],
        'fee_heads': [('Tuition · bachelor’s', 'ကျောင်းလခ · ဘွဲ့ကြို'), ('Living funds · per year', 'နေထိုင်စရိတ်ပြငွေ · တစ်နှစ်')],
        'visa_name': ('Fee Paying Student Visa', 'Fee Paying Student Visa'),
        'links_my': ['Fee Paying Student Visa', 'အွန်လိုင်းလျှောက်ရန်', 'ငွေကြေးအထောက်အထား', 'ကျောင်းလခနဲ့ နေထိုင်စရိတ်', 'အလုပ်လုပ်ခွင့်', 'Auckland · စာရွက်စာတမ်း', 'Auckland · ကျောင်းလခဇယား'],
        'hero': ('Compare research universities, applied study and nursing in nine New Zealand institutions.', 'နယူးဇီလန်ရှိ ကျောင်း ၉ ကျောင်းက တက္ကသိုလ်ဘွဲ့၊ လက်တွေ့သင်ကြားမှုနဲ့ သူနာပြုသင်တန်းတွေကို နှိုင်းယှဉ်ပါ။'),
        'ask': ('Which intake is open for my course, and what English score and clinical or placement rules apply?', 'ကျွန်တော်/ကျွန်မ သင်တန်းအတွက် ဘယ်အတန်းဖွင့်ချိန် ဖွင့်ထားလဲ၊ အင်္ဂလိပ်စာအမှတ်နဲ့ လက်တွေ့ဆင်းစည်းကမ်း ဘာလိုလဲ။'),
    },
    'malaysia': {
        'admissions': 'University of Reading Malaysia လျှောက်ရင် သင်တန်းရွေး၊ portal အကောင့်ဖွင့်ပြီး ညွှန်ကြားချက်အတိုင်း စာရွက်တင်ပါ။ ငွေမပေးခင် နိုင်ငံတကာလျှောက်လွှာကြေးနဲ့ သင်တန်းအလိုက် လိုအပ်တဲ့ အထောက်အထား စစ်ပါ။',
        'work': 'အချိန်ပိုင်းအလုပ်ကို သတ်မှတ်ထားတဲ့ ကျောင်းပိတ်ရက်တွေနဲ့ ခွင့်ပြုထားတဲ့ လုပ်ငန်းတွေမှာသာ ကြိုတင်ခွင့်ပြုချက်နဲ့ လုပ်ခွင့်ရှိပါတယ်။ အလုပ်မလက်ခံခင် ကျောင်းကို လက်ရှိစည်းကမ်း မေးပါ။ အလုပ်ဝင်ငွေကို အားမကိုးဘဲ ဘတ်ဂျက်တွက်ပါ။',
        'fees': [('တစ်နှစ် MYR 20,000–50,000', 'MYCAS ရဲ့ ယူကေ သို့မဟုတ် ဩစတြေးလျ တက္ကသိုလ်ခွဲ ဘွဲ့သင်တန်း တစ်နှစ်စာ ခန့်မှန်းကြေးပါ။ ကျောင်းဝင်းကနေ ဈေးနှုန်းတောင်းပါ။ Reading Malaysia ရဲ့ BSc Accounting & Finance က နိုင်ငံတကာကျောင်းသားအတွက် တစ်နှစ် MYR 49,500 ပါ။ အခွန်နဲ့ လက်တွေ့ဆင်းနှစ်ကြေး စစ်ပါ။'),
                 ('တစ်လ MYR 1,100', 'MYCAS ရဲ့ နမူနာအရ နေရာထိုင်ခင်းအပါအဝင် တစ်လ MYR 1,100 ခန့်ပါ။ လက်ရှိအိမ်ငှားခ၊ စပေါ်ငွေနဲ့ သွားလာစရိတ် စုံစမ်းပါ။ ဒါက ဗီဇာအတွက် အနည်းဆုံးပြငွေ မဟုတ်ပါ။')],
        'fee_heads': [('Tuition · branch-campus degree', 'ကျောင်းလခ · တက္ကသိုလ်ခွဲဘွဲ့'), ('Living · per month', 'နေထိုင်စရိတ် · တစ်လ')],
        'fee_values_en': [None, 'MYR 1,100 per month'],
        'visa_name': ('Student Pass via EMGS', 'EMGS မှ Student Pass'),
        'links_my': ['EMGS စာရွက်စာတမ်း', 'ဝင်ရောက်ခြင်းနဲ့ ဆေးစစ်ခြင်း', 'Single Entry Visa စာရင်း', 'အသိအမှတ်ပြုမှတ်ပုံတင် (MQR)', 'ကျောင်းလခနဲ့ နေထိုင်စရိတ်', 'အလုပ်လုပ်ခွင့်', 'Reading · လျှောက်ရန်', 'Reading · ကျောင်းလခနမူနာ'],
        'hero': ('Compare five Malaysian providers and international branch campuses, from a diploma to engineering and computing degrees.', 'မလေးရှားရှိ ကျောင်း ၅ ကျောင်းနဲ့ နိုင်ငံတကာ တက္ကသိုလ်ခွဲတွေက ဒီပလိုမာကနေ အင်ဂျင်နီယာ၊ ကွန်ပျူတာဘွဲ့အထိ နှိုင်းယှဉ်ပါ။'),
        'ask': ('Who awards the degree, is this programme at this campus listed in the MQR, and what does the full course cost?', 'ဘွဲ့ကို ဘယ်သူပေးမလဲ၊ ဒီကျောင်းဝင်းက ဒီသင်တန်း MQR မှာ ပါသလား၊ သင်တန်းတစ်ခုလုံး ဘယ်လောက်ကျမလဲ။'),
    },
    'canada': {
        'admissions': 'Simon Fraser လျှောက်သူတွေက ကိုယ့်အတွက်ပေးထားတဲ့ စာရွက်စာရင်းအတိုင်း လုပ်ပါ။ တရားဝင်ရလဒ်ကို ကျောင်းက ဘယ်လိုပို့ရမလဲ စစ်ပါ။ အထက်တန်းနဲ့ ယခင်တက္ကသိုလ်မှတ်တမ်း၊ အင်္ဂလိပ်စာအထောက်အထားနဲ့ ခရက်ဒစ်လွှဲလိုရင် သင်ရိုးအသေးစိတ် ပြင်ပါ။',
        'work': 'လက်ရှိစည်းကမ်းအရ အရည်အချင်းပြည့်မီတဲ့ ကျောင်းသားတွေ ပုံမှန်စာသင်ကာလမှာ ကျောင်းပြင်ပ တစ်ပတ် ၂၄ နာရီအထိ အလုပ်လုပ်နိုင်ပါတယ်။ မစခင် ကိုယ့်ပါမစ်စာသား၊ သင်တန်းနဲ့ ကျောင်းအပ်ထားမှုကို အတည်ပြုပါ။ အလုပ်ဝင်ငွေကို အားမကိုးဘဲ ဘတ်ဂျက်တွက်ပါ။',
        'fees': [('တစ်နှစ် CAD 16,000–25,000', 'EduCanada ရဲ့ ကောလိပ်ဒီပလိုမာ တစ်နှစ်စာ ကျောင်းလခ (မဖြစ်မနေကြေးများအပါ) ပါ။ တက္ကသိုလ်ဘွဲ့တွေအတွက် ဒီပမာဏကို မသုံးပါနဲ့။'),
                 ('CAD 23,448', '၂၀၂၆ စက်တင်ဘာ ၁ ရက်မှစပြီး Quebec ပြင်ပမှာ လျှောက်တဲ့ တစ်ဦးတည်းအတွက်ပါ။ တစ်နှစ်စာ နေထိုင်စရိတ်ပြငွေမှာ ကျောင်းလခနဲ့ ခရီးစရိတ် မပါပါ။ မိသားစုဝင်ပါရင် ပမာဏ ပြောင်းပါတယ်။')],
        'fee_heads': [('Tuition · college diploma', 'ကျောင်းလခ · ကောလိပ်ဒီပလိုမာ'), ('Living funds · per year', 'နေထိုင်စရိတ်ပြငွေ · တစ်နှစ်')],
        'visa_name': ('Study permit', 'Study permit'),
        'links_my': ['Study permit စာရွက်စာတမ်း', 'အွန်လိုင်းလျှောက်ရန်', 'နေထိုင်စရိတ်ပြငွေ', 'PAL/TAL ကင်းလွတ်ခွင့်', 'DLI နဲ့ PGWP စစ်ရန်', 'ရန်ကုန် Canada VAC', 'ရောက်ရှိချိန်', 'ကျောင်းလခနဲ့ နေထိုင်စရိတ်', 'အလုပ်လုပ်ခွင့်', 'SFU စာရွက်စာတမ်း'],
        'hero': ('Compare 42 universities, colleges and pathway colleges across Canada, from diplomas to master’s degrees.', 'ကနေဒါတစ်ဝှမ်းက တက္ကသိုလ်၊ ကောလိပ်နဲ့ ဆက်တက်လမ်းကြောင်းကောလိပ် ၄၂ ခုကို ဒီပလိုမာကနေ မဟာဘွဲ့အထိ နှိုင်းယှဉ်ပါ။'),
        'ask': ('Is this exact programme and campus on the DLI list, do I need a PAL/TAL, and what are the progression or co-op conditions?', 'ဒီသင်တန်းနဲ့ ကျောင်းဝင်း DLI စာရင်းမှာ ပါသလား၊ PAL/TAL လိုသလား၊ ဆက်တက်ခွင့် သို့မဟုတ် co-op စည်းကမ်း ဘာလဲ။'),
    },
}


def slugify(s):
    s = re.sub(r'\(.*?\)', '', s).lower().replace('’', '').replace("'", '')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def a(u, label, c=''):
    cls = f' class="{c}"' if c else ''
    return f'<a{cls} href="{esc(u)}">{esc(str(label))}</a>'


def ext(u, label, c=''):
    cls = f' class="{c}"' if c else ''
    return f'<a{cls} href="{esc(u)}" target="_blank" rel="noopener noreferrer">{esc(str(label))}</a>'


def split_note(note):
    for std in NOTE_MY:
        if note.startswith(std):
            rest = note[len(std):].strip()
            return std, rest
    raise ValueError(note)


for key, c in DATA.items():
    tr = MY_TEXT[key]
    for m in [0, 1]:
        def t(en, my):
            return my if m else en
        home = '/my/' if m else '/'
        slug = f'study-in-{key}/'
        path = home + slug
        folder = Path('dist' + path)
        src = (folder / 'index.html').read_text()       # basic page written by build.py
        nav = '<header>' + src.split('<header>')[1].split('</header>')[0] + '</header>'
        foot = '<footer' + src.split('<footer')[1]
        country = t(c['name'], NAME_MY[key])
        title = t('Study in ' + c['name'], NAME_MY[key] + 'မှာ ပညာသင်ကြမယ်')
        go = t('View profile', 'ကျောင်းအကြောင်း')
        compare = t('Compare', 'နှိုင်းယှဉ်ရန်')
        visa_name = t(*tr['visa_name'])

        def write(code, head, desc, content):
            suffix = slug + (code + '/' if code else '')
            alt = ''.join(f'<link rel="alternate" hreflang="{lang}" href="{base}{prefix}{suffix}">' for lang, prefix in [('en', '/'), ('my', '/my/')])
            dest = folder / code
            dest.mkdir(exist_ok=True)
            page_nav = nav.replace(slug, suffix)
            (dest / 'index.html').write_text(
                f'<!doctype html><html lang="{t("en", "my")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>{esc(head)} | Abtrow Myanmar</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{base}{home}{suffix}">{alt}'
                f'<link rel="icon" href="/logo.jpg"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/finder.css"><link rel="stylesheet" href="/uk.css">'
                f'<link rel="stylesheet" href="/de.css"><link rel="stylesheet" href="/vn.css"><link rel="stylesheet" href="/ab.css"></head><body>{page_nav}'
                f'<main class="hu uk de vn ab {key}">{content}</main>{foot}')

        def hero(back, label, h, sub):
            cr = CREDITS[str(IMG[key])]
            credit = f'<small class="credit">{t("Photo", "ဓာတ်ပုံ")}: {esc(cr["title"].rstrip(" 0123456789"))} · {esc(cr["artist"])} · <a href="{cr["page"]}" rel="noopener">{cr["license"]}</a></small>'
            return f'<div class="sky"><section>{a(back, label)}<h1>{esc(h)}</h1><p>{esc(sub)}</p></section>{credit}</div>'

        def enquiry(n):
            body = t('Please help me check this course, the intake, total fees and entry requirements before I make any payment.',
                     'ငွေမပေးမီ ဒီသင်တန်း၊ အတန်းဖွင့်ချိန်၊ စုစုပေါင်းကျောင်းလခနဲ့ ဝင်ခွင့်လိုအပ်ချက်တွေကို စစ်ပေးပါ။')
            return a('mailto:ab4trow@gmail.com?subject=' + quote(c['name'] + ' study planning | ' + n) + '&body=' + quote(body), t('Ask Abtrow', 'ဆွေးနွေးရန်'), 'btn')

        insts = c['institutions']
        n = len(insts)
        count = str(n).translate(DIGITS) if m else str(n)
        intro = t(*tr['hero'])
        h = hero(home + '#countries', t('Destinations', 'နိုင်ငံများ'), title, intro) + '<section id="directory">'
        h += '<div class="quick">' + a('#why', t(f'Why {c["name"]}?', f'ဘာကြောင့် {country}လဲ')) + a('#money', t('Costs', 'စရိတ်')) + a('#visa', visa_name) + a('#find', t(f'Compare {n} institutions ↓', f'ကျောင်း {count} ခု နှိုင်းယှဉ်ရန် ↓')) + '</div>'
        h += f'<p class="lead">{esc(c["intro"][m])}</p>'
        h += '<h2 id="why">' + t(f'Why study in {c["name"]}?', f'{country}မှာ ဘာကြောင့် ပညာသင်သင့်လဲ') + '</h2><div class="guides">'
        for head, body in [(t('Compare like for like', 'တူညီတဲ့သင်တန်းချင်း နှိုင်းယှဉ်ပါ'), c['why'][m]),
                           (t('Before applying', 'မလျှောက်ခင်'), c['before'][m]),
                           (t('Where you can study', 'တက်နိုင်တဲ့နေရာ'), t(f'{n} institutions in ' + ', '.join(sorted({i["city"] for i in insts})[:6]) + (' and more' if len({i["city"] for i in insts}) > 6 else '') + '. Filter by level, subject and city below.',
                                                                         f'ကျောင်း {count} ခု — ' + '၊ '.join(sorted({i["city"] for i in insts})[:6]) + (' စသည်' if len({i["city"] for i in insts}) > 6 else '') + '။ အောက်မှာ အဆင့်၊ ဘာသာရပ်နဲ့ မြို့အလိုက် ရှာပါ။'))]:
            h += f'<div><h3>{head}</h3><p>{esc(body)}</p></div>'
        h += '</div>'
        # costs
        h += '<h2 id="money">' + t('What the first year costs', 'ပထမနှစ် ကုန်ကျစရိတ်') + '</h2><div class="facts">'
        for i, (amount, note) in enumerate(c['fees']):
            head = t(*tr['fee_heads'][i])
            en_amount = (tr.get('fee_values_en') or [None, None])[i] or amount
            h += f'<div><small>{esc(head)}</small><strong>{esc(t(en_amount, tr["fees"][i][0]))}</strong><p>{esc(t(note, tr["fees"][i][1]))}</p></div>'
        h += '</div><div class="formula"><h3>' + t('How to calculate', 'တွက်နည်း') + '</h3><p>' + esc(c['budget'][m]) + '</p>'
        h += a(home + f'?country={key}#budget', t('Open the cost planner →', 'စရိတ်တွက်စက် ဖွင့်ရန် →'), 'btn') + '</div>'
        # visa
        h += '<h2 id="visa">' + t(f'{visa_name} for Myanmar applicants', f'မြန်မာကျောင်းသားများအတွက် {visa_name}') + '</h2>'
        steps = [s.strip() for s in re.split(r'(?<=[.။])\s+', c['visa'][m]) if s.strip()]
        h += '<ol class="steps">' + ''.join(f'<li><p>{esc(s)}</p></li>' for s in steps) + '</ol><div class="guides">'
        for head, body in [(t('Visa documents', 'ဗီဇာစာရွက်စာတမ်း'), c['docs'][m]),
                           (t('Admissions example', 'ဝင်ခွင့်လျှောက်ပုံ နမူနာ'), t(c['admissions'][0], tr['admissions'])),
                           (t('Work during study', 'ကျောင်းတက်ရင်း အလုပ်လုပ်ခြင်း'), t(c['work'][0], tr['work']))]:
            h += f'<div><h3>{head}</h3><p>{esc(body)}</p></div>'
        h += '</div>'
        # finder
        h += '<h2 id="find">' + t(f'Compare institutions in {c["name"]}', f'{country}ရှိ ကျောင်းများ နှိုင်းယှဉ်ရန်') + '</h2>'
        h += '<form id="filters"><label>' + t('School, course or city', 'ကျောင်း၊ သင်တန်း၊ မြို့') + '<input id="q" type="search" placeholder="' + esc({'new-zealand': 'Nursing, Auckland…', 'malaysia': 'Engineering, Reading…', 'canada': 'MBA, Vancouver, co-op…'}[key]) + '"></label>'

        def opts(k, label, items):
            return f'<label>{label}<select id="{k}"><option value="">' + t('All', 'အားလုံး') + '</option>' + ''.join(f'<option value="{esc(v)}">{esc(s)}</option>' for v, s in items) + '</select></label>'
        h += opts('level', t('Study level', 'ပညာရေးအဆင့်'), [(l, t(*LEVEL_LABEL[l])) for l in LEVELS if any(i['level'] == l for i in insts)])
        h += opts('subject', t('Subject', 'ဘာသာရပ်'), [(k, t(*v)) for k, v in SUBJECT_LABEL.items() if any(SUBJECT_KEY[i['subject']] == k for i in insts)])
        h += opts('nation', t('City', 'မြို့'), [(x, x) for x in sorted({i['city'] for i in insts})]) + '</form>'
        h += '<p class="note">' + t('Each card shows one example course to start your search. It is not a guarantee of an open intake, a place or visa eligibility. Tick two or three to compare, then confirm the campus, dates, fees and English minimum with the school.',
                                    'ကတ်တစ်ခုစီမှာ စတင်ရှာဖွေဖို့ နမူနာသင်တန်း တစ်ခုစီ ပါပါတယ်။ အတန်းဖွင့်မှု၊ ဝင်ခွင့် သို့မဟုတ် ဗီဇာရမှုကို အာမမခံပါ။ နှစ်ခု သို့မဟုတ် သုံးခု ရွေးပြီး နှိုင်းယှဉ်ပါ။ ကျောင်းဝင်း၊ ရက်စွဲ၊ ကျောင်းလခနဲ့ အင်္ဂလိပ်စာအနည်းဆုံးအမှတ်ကို ကျောင်းနဲ့ အတည်ပြုပါ။') + '</p>'
        h += '<div class="row tools"><strong id="count" aria-live="polite"></strong><button id="clear">' + t('Reset filters', 'ပြန်စမယ်') + '</button><button id="compare" disabled>' + compare + '</button></div><p id="empty" hidden>' + t('No examples match. Clear a filter or search by university.', 'ကိုက်ညီတဲ့နမူနာ မရှိပါ။ ရွေးချယ်မှု လျှော့ပြီး ပြန်ရှာပါ။') + '</p>'
        cards = []
        used = set()
        for inst in insts:
            code = slugify(inst['name'])
            assert code not in used, code
            used.add(code)
            std, rest = split_note(inst['note'])
            note = t(std, NOTE_MY[std]) + ((' ' + t(*EXTRA[rest])) if rest else '')
            subj = SUBJECT_KEY[inst['subject']]
            routes = {inst['level']: [subj]}
            level_txt = t(*LEVEL_LABEL[inst['level']])
            subj_txt = t(*SUBJECT_LABEL[subj])
            link = path + code + '/'
            detail = hero(path, title, inst['name'], inst['city'] + ' · ' + country) + '<section class="profile">'
            detail += '<h2>' + t('Example study route', 'နမူနာ ပညာသင်လမ်းကြောင်း') + f'</h2><div class="routes"><div><b>{esc(inst["level"])}</b><div>{ext(inst["programme"], inst["course"] + " ↗")}<small>{esc(level_txt)} · {esc(subj_txt)}</small></div></div></div>'
            detail += '<h2>' + t('Questions for admissions', 'ဝင်ခွင့်ဌာနကို မေးရန်') + f'</h2><p>{esc(note)}</p><p>{esc(t(*tr["ask"]))}</p>'
            detail += '<p class="note">' + t('The programme name is a search label. Confirm the teaching campus, awarding institution, intake, total fees and English minimum before paying a deposit.',
                                            'သင်တန်းအမည်က ရှာဖွေရန် အညွှန်းသာ ဖြစ်ပါတယ်။ စပေါ်ငွေမသွင်းခင် သင်ကြားမယ့်ကျောင်းဝင်း၊ ဘွဲ့ပေးမယ့်ကျောင်း၊ အတန်းဖွင့်ချိန်၊ စုစုပေါင်းကျောင်းလခနဲ့ အင်္ဂလိပ်စာအနည်းဆုံးအမှတ်ကို အတည်ပြုပါ။') + '</p>'
            detail += '<div class="actions">' + ext(inst['site'], t('School website ↗', 'ကျောင်းဝက်ဘ်ဆိုက် ↗'), 'btn') + enquiry(inst['name']) + a(path + '#visa', visa_name) + a(path + '#find', t('All institutions', 'ကျောင်းအားလုံး')) + '</div></section>'
            write(code, inst['name'] + ' · ' + title, f'{inst["course"]} · {inst["city"]}. {note}', detail)
            search = ' '.join([code, inst['name'], inst['city'], inst['course'], inst['level'], level_txt, inst['subject'], subj_txt, inst['subject_my']])
            cards.append(f'<article class="uni" data-note="{esc(note)}" data-routes="{esc(json.dumps(routes))}" data-nation="{esc(inst["city"])}" data-search="{esc(search)}">'
                         f'<div class="place">{esc(inst["city"])}</div><h3>{a(link, inst["name"])}</h3><p>{esc(inst["course"])}</p>'
                         f'<div class="tags"><span>{esc(inst["level"])}</span><span>{esc(subj_txt)}</span></div>'
                         f'<div class="actions">{a(link, go, "btn")}<label><input class="pick" type="checkbox" aria-label="{compare} {esc(inst["name"])}"> {compare}</label></div></article>')
        h += '<dialog><button id="close">' + t('Close comparison', 'ပိတ်ရန်') + '</button><div id="comparison"></div></dialog><div id="schools">' + ''.join(cards) + '</div></section>'
        h += '<script src="/abroad.js"></script>'
        write('', title, intro, h)
        front = Path('dist' + home + 'index.html')
        s = front.read_text()
        if title not in s:
            s = s.replace('<p class="shortcut">', '<p class="shortcut">' + a(path, title) + ' · ')
        front.write_text(s)

Path('dist/sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join('<url><loc>' + base + '/' + (f.parent.relative_to('dist').as_posix() + '/' if f.parent != Path('dist') else '') + '</loc></url>' for f in sorted(Path('dist').rglob('index.html'))) + '</urlset>')
