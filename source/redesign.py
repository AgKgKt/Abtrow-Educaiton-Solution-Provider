"""Site-wide redesign (Dec 2026): one header, footer and mobile contact bar on every page; a short home page;
separate Destinations, Universities, Costs, About and Contact pages; summary-first country pages with
collapsible guide sections.

Runs after stories.py and before og.py. Pages in dist/ still use absolute paths here (generate.py makes them relative).
"""
import re
from datetime import date
from html import escape
from pathlib import Path
import visit

base = 'https://pages.invalid'
D = Path('dist')
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSe1FFn11pQPsbmjucH_OSfwyMfJFQ-RCqFuWWo3_b0xaGpAJw/viewform'
PHONE, PHONE_LABEL = '+959891118887', '+95 9 891 118 887'
MESSENGER, VIBER = 'https://m.me/100057232518522', 'viber://chat?number=%2B959891118887'
EMAIL, FACEBOOK = 'ab4trow@gmail.com', 'https://www.facebook.com/profile.php?id=100057232518522'
COUNTRIES = [('united-kingdom', 'United Kingdom', 'ယူကေ', 'europe'), ('germany', 'Germany', 'ဂျာမနီ', 'europe'),
             ('hungary', 'Hungary', 'ဟန်ဂေရီ', 'europe'), ('thailand', 'Thailand', 'ထိုင်း', 'asia'),
             ('singapore', 'Singapore', 'စင်ကာပူ', 'asia'), ('vietnam', 'Vietnam', 'ဗီယက်နမ်', 'asia'),
             ('new-zealand', 'New Zealand', 'နယူးဇီလန်', 'oceania'), ('malaysia', 'Malaysia', 'မလေးရှား', 'asia'),
             ('canada', 'Canada', 'ကနေဒါ', 'americas')]
COUNT = {k: sum(1 for p in (D / f'study-in-{k}').iterdir() if p.is_dir()) for k, *_ in COUNTRIES}
TOTAL = sum(COUNT.values())
TOTAL_ROUND = TOTAL // 10 * 10
MYD = str.maketrans('0123456789', '၀၁၂၃၄၅၆၇၈၉')


def num(n, m):
    return str(n).translate(MYD) if m else str(n)


def finder_anchor(k):
    return '' if not COUNT[k] else ('#courses' if k == 'hungary' else '#find')


def make_t(m):
    return lambda a, b: b if m else a


# ---------------------------------------------------------------- shared header, footer, dock
def header(m, path, lang_href):
    t = make_t(m); home = t('/', '/my/')
    items = [('destinations/', t('Destinations', 'နိုင်ငံများ')), ('universities/', t('Universities', 'တက္ကသိုလ်များ')),
             ('costs/', t('Costs', 'စရိတ်တွက်ရန်')), ('about/', t('About', 'ကျွန်ုပ်တို့အကြောင်း')), ('contact/', t('Contact', 'ဆက်သွယ်ရန်'))]
    inner = path[len(home):] if path.startswith(home) else path.lstrip('/')
    def current(slug):
        return inner.startswith(slug) or (slug == 'destinations/' and inner.startswith('study-in-'))
    menu = ''.join(f'<a href="{home}{s}"{" aria-current=page" if current(s) else ""}>{n}</a>' for s, n in items)
    # Student login: hidden until /api/portal/config says the portal is switched on (site.js shows it)
    menu += f'<a class="plink" href="{home}portal/"{" aria-current=page" if inner.startswith("portal/") else ""} hidden>{t("Student login", "ကျောင်းသား ဝင်ရန်")}</a>'
    return (f'<header class="top"><nav><a class="logo" href="{home}"><img src="/logo-mark.png" alt="" width="46" height="46"><span><strong>ABTROW</strong><small>A Better Tomorrow</small></span></a>'
            f'<div class="menu" id="menu">{menu}</div><a class="lang" href="{lang_href}">{t("မြန်မာ", "English")}</a>'
            f'<a class="btn" href="{home}contact/#enquiry">{t("Free consultation", "အခမဲ့ ဆွေးနွေးမယ်")}</a>'
            f'<button class="burger" aria-controls="menu" aria-expanded="false" aria-label="{t("Menu", "မီနူး")}">☰</button></nav></header>')


def footer(m):
    t = make_t(m); home = t('/', '/my/')
    dests = ''.join(f'<a href="{home}study-in-{k}/">{t(en, my)}</a>' for k, en, my, _ in COUNTRIES)
    site = ''.join(f'<a href="{home}{s}">{n}</a>' for s, n in [
        ('universities/', t('Find a university', 'တက္ကသိုလ်ရှာမယ်')), ('costs/', t('Cost planner', 'စရိတ်တွက်ရန်')),
        ('student-preparation/', t('Student stories', 'ပြင်ဆင်ပုံ ဇာတ်လမ်းများ')), ('about/', t('About us', 'ကျွန်ုပ်တို့အကြောင်း')),
        ('contact/', t('Contact', 'ဆက်သွယ်ရန်'))])
    return (f'<footer class="foot" id="contact"><div class="band"><section><div><h2>{t("Ready to plan your studies?", "ပညာသင်ခရီး စီစဉ်ကြမလား")}</h2>'
            f'<p>{t("Tell us your subject, latest grades, budget and start date. There is no payment at the enquiry stage. Please don’t send passport or bank details.", "ဘာသာရပ်၊ နောက်ဆုံးအမှတ်၊ ဘတ်ဂျက်နဲ့ စတက်လိုတဲ့အချိန်ကို ပြောပြပါ။ စုံစမ်းမေးမြန်းချိန်မှာ ငွေပေးစရာ မလိုပါ။ ပတ်စပို့နဲ့ ဘဏ်အချက်အလက် မပို့ပါနဲ့။")}</p></div>'
            f'<div class="actions"><a class="btn" href="{home}contact/#enquiry">{t("Free consultation", "အခမဲ့ ဆွေးနွေးမယ်")}</a>'
            f'<a class="chip" href="{MESSENGER}">Messenger</a><a class="chip" href="{VIBER}">Viber</a><a class="chip" href="tel:{PHONE}">{PHONE_LABEL}</a></div></section></div>'
            f'<section class="cols"><div><img src="/logo-mark.png" alt="" width="52" height="52"><p><strong>Abtrow Education</strong><br>A Better Tomorrow</p>'
            f'<p>{visit.ADDRESS[m]}</p><a href="{home}contact/#visit">{t("Map &amp; bus directions →", "မြေပုံနဲ့ ဘတ်စ်ကား လမ်းညွှန် →")}</a></div>'
            f'<div><h3>{t("Destinations", "နိုင်ငံများ")}</h3>{dests}</div><div><h3>Abtrow</h3>{site}</div>'
            f'<div><h3>{t("Contact", "ဆက်သွယ်ရန်")}</h3><a href="tel:{PHONE}">{PHONE_LABEL}</a><a href="{MESSENGER}">Messenger</a>'
            f'<a href="{VIBER}">Viber</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{FACEBOOK}">Facebook</a></div></section>'
            f'<p class="legal">© {date.today().year} {CO_NAME}. {t("All rights reserved.", "မူပိုင်ခွင့် ရယူထားပါသည်။")} '
            f'{t("Established 2023", "၂၀၂၃ တွင် တည်ထောင်")}</p></footer>'
            f'<nav class="dock" aria-label="{t("Contact Abtrow", "Abtrow ကို ဆက်သွယ်ရန်")}"><a href="{MESSENGER}">Messenger</a><a href="{VIBER}">Viber</a>'
            f'<a class="call" href="tel:{PHONE}">{t("Call", "ဖုန်းဆက်ရန်")}</a></nav>')


def head(m, path, title, desc, css=()):
    t = make_t(m)
    other = path[3:] if m else '/my' + path
    links = ''.join(f'<link rel="stylesheet" href="{c}">' for c in ('/style.css',) + tuple(css))
    return (f'<!doctype html><html lang="{t("en", "my")}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)} | Abtrow Myanmar</title><meta name="description" content="{escape(desc, quote=True)}">'
            f'<link rel="canonical" href="{base}{path}"><link rel="alternate" hreflang="en" href="{base}{path if not m else other}">'
            f'<link rel="alternate" hreflang="my" href="{base}{other if not m else path}">{links}<link rel="icon" href="/logo.jpg"><body>')


def pagehead(h, p):
    return f'<div class="pagehead"><section><h1>{h}</h1><p>{p}</p></section></div>'


def lang_href_for(m, path):
    if m:
        return '/?lang=en' if path == '/my/' else path[3:]
    return '/my/' + path[1:]


def write(path, html):
    f = D / path.lstrip('/') / 'index.html'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html)


# ---------------------------------------------------------------- blocks reused on several pages
def country_grid(m, captions=False):
    t = make_t(m); home = t('/', '/my/')
    h = (f'<div class="filters"><button class="on" aria-pressed="true">{t("All", "အားလုံး")}</button>'
         f'<button aria-pressed="false" data-region="europe">{t("Europe", "ဥရောပ")}</button><button aria-pressed="false" data-region="asia">{t("Asia", "အာရှ")}</button>'
         f'<button aria-pressed="false" data-region="oceania">{t("Oceania", "သမုဒ္ဒရာဒေသ")}</button><button aria-pressed="false" data-region="americas">{t("North America", "မြောက်အမေရိက")}</button></div><div class="grid">')
    for j, (k, en, my, region) in enumerate(COUNTRIES):
        cap = ''
        if captions:
            cap = (f'<small>{t(f"{COUNT[k]} institutions", f"ကျောင်း {num(COUNT[k], 1)} ခု")}</small>' if COUNT[k]
                   else f'<small>{t("Country guide", "နိုင်ငံလမ်းညွှန်")}</small>')
        h += f'<a class="card" data-region="{region}" href="{home}study-in-{k}/"><img loading="lazy" alt="" src="/{j}.webp"><span>{t(en, my)}{cap}</span></a>'
    h += (f'</div><p class="credit">{t("Photos", "ဓာတ်ပုံ")}: New Zealand · Krzysztof Golik · Malaysia · Bruce Poon · Canada · Thomas Fuhrmann · '
          f'<a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener">CC BY-SA 4.0</a>, Wikimedia Commons</p>')
    return h


def services(m):
    t = make_t(m)
    rows = [(t('Choose', 'ရွေးချယ်ပါ'), t('Tell us your grades, subject and budget. We compare foundation, degree and transfer routes with you.',
                                           'အမှတ်၊ ဘာသာရပ်နဲ့ ဘတ်ဂျက်ကို ပြောပြပါ။ အကြိုသင်တန်း၊ ဘွဲ့နဲ့ ကျောင်းပြောင်းလမ်းကြောင်းတွေကို အတူနှိုင်းယှဉ်ပေးပါမယ်။')),
            (t('Apply', 'လျှောက်ထားပါ'), t('We check your documents, scholarship deadlines and the conditions in your offer.',
                                         'စာရွက်စာတမ်း၊ ပညာသင်ဆု နောက်ဆုံးရက်နဲ့ ဝင်ခွင့်သတ်မှတ်ချက်တွေကို စစ်ပေးပါတယ်။')),
            (t('Get ready', 'ခရီးအတွက် ပြင်ဆင်ပါ'), t('We help with visa paperwork, accommodation and a pre-departure checklist.',
                                                    'ဗီဇာစာရွက်စာတမ်း၊ နေထိုင်ရေးနဲ့ မထွက်ခွာမီ စစ်ဆေးစာရင်းအတွက် ကူညီပါတယ်။'))]
    return '<div class="steps3">' + ''.join(f'<div><span class="n">{num(i + 1, m)}</span><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(rows)) + '</div>'


# ---------------------------------------------------------------- company facts and admission results (results.json)
R = __import__('json').load(open('results.json', encoding='utf8'))
N_UNIS = sum(len(c['unis']) for c in R['countries'])
N_CTRY = len(R['countries'])
CO_NAME = 'ABTROW COMPANY LIMITED'


def track_record(m):
    """Headline numbers (home strip + About): years, universities, countries only."""
    t = make_t(m)
    items = [(t('3+ years', '၃ နှစ်ကျော်'), t('Helping students since 2023', '၂၀၂၃ ကတည်းက ကူညီပေးလာ')),
             (num(N_UNIS, m), t('Universities we have worked with', 'အတူလုပ်ဆောင်ခဲ့တဲ့ တက္ကသိုလ်')),
             (num(N_CTRY, m), t('Countries we have worked with', 'အတူလုပ်ဆောင်ခဲ့တဲ့ နိုင်ငံ')),
             (t('No fee to ask', 'မေးမြန်းခ မရှိ'), t('No payment at the enquiry stage', 'စုံစမ်းမေးမြန်းချိန်မှာ ငွေမပေးရပါ'))]
    return ''.join(f'<div><strong>{a}</strong><span>{b}</span></div>' for a, b in items)


def results_html(m):
    t = make_t(m)
    return '<div class="results">' + ''.join(
        f'<div class="rgroup"><h3>{t(c["en"], c["my"])} <span>{num(len(c["unis"]), m)}</span></h3><ul>'
        + ''.join(f'<li><strong>{escape(u)}</strong></li>' for u in c['unis']) + '</ul></div>'
        for c in R['countries']) + '</div>'


# ---------------------------------------------------------------- one institutions dataset (stage 1 database) + site search
LEVELS = [('Foundation', 'Foundation', 'ဖောင်ဒေးရှင်း'), ('Diploma', 'Diploma', 'ဒီပလိုမာ'), ('UG', 'Bachelor’s', 'ဘွဲ့ကြို'),
          ('Top-up', 'Top-up', 'Top-up'), ('PG', 'Master’s', 'ဘွဲ့လွန်'), ('PhD', 'PhD', 'ပါရဂူ')]
LEVEL_ALIAS = {'Pathway': 'Foundation', 'Associate': 'Diploma', 'PG Dip': 'PG'}
SUBJECTS = [('business', 'Business & finance', 'စီးပွားရေးနှင့် ဘဏ္ဍာရေး', 'business management financ account market commerce mba. econom bank logistic supply trade. entrepreneur hr. accountancy'),
            ('computing', 'Computing & IT', 'ကွန်ပျူတာနှင့် IT', 'comput software data cyber it. artificial games game. digital network informatics'),
            ('engineering', 'Engineering', 'အင်ဂျင်နီယာ', 'engineer mechan civil electric electron aviation aircraft architect construction robot automotive mechatronic'),
            ('health', 'Health & nursing', 'ကျန်းမာရေးနှင့် သူနာပြု', 'nurs health medic biomed pharm dental dentist psycholog care. midwif physio'),
            ('hospitality', 'Hospitality & tourism', 'ဟိုတယ်နှင့် ခရီးသွား', 'hospitality hotel touris culinary event'),
            ('arts', 'Art, design & media', 'အနုပညာ၊ ဒီဇိုင်းနှင့် မီဒီယာ', 'art. design media film music fashion jewel creative photograph animation journalis'),
            ('science', 'Science & environment', 'သိပ္ပံနှင့် ပတ်ဝန်းကျင်', 'science biolog chemi physic math environment agricult food sustainab meteorolog climate'),
            ('law', 'Law, education & social', 'ဥပဒေ၊ ပညာရေးနှင့် လူမှုရေး', 'law. laws. legal politic social sociolog education teach linguist diplomac relations')]
SUBJECT_TAGS = {'Business &amp; finance': 'business', 'Computing': 'computing', 'Engineering &amp; design': 'engineering',
                'Health &amp; nursing': 'health', 'Hospitality &amp; tourism': 'hospitality', 'Arts': 'arts', 'Agriculture &amp; environment': 'science'}


def strip_tags(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x)).strip()


def build_dataset():
    from html import unescape
    rows = []
    for k, en, my, region in COUNTRIES:
        page = D / f'study-in-{k}' / 'index.html'
        if not page.exists():
            continue
        for a in re.findall(r'<article class="uni".*?</article>', page.read_text(encoding='utf8'), re.S):
            link = re.search(r'<h3><a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', a)
            if not link or 'data-state="revoked"' in a:  # sponsor licence revoked: not an option for students
                continue
            place = re.search(r'<div class="place">(.*?)</div>', a)
            progs = re.search(r'</h3>(?:<span[^>]*>.*?</span>)?\s*<p>(.*?)</p>', a, re.S)
            tags = re.findall(r'<span>(.*?)</span>', (re.search(r'<div class="tags">(.*?)</div>', a) or re.match('', '')).group(1) or '')
            extra = re.search(r'<p class="extra">(.*?)</p>', a, re.S)
            note = re.search(r'data-note="([^"]*)"', a)
            levels = []
            for tg in tags:
                lv = LEVEL_ALIAS.get(tg, tg)
                if lv in [l for l, *_ in LEVELS] and lv not in levels:
                    levels.append(lv)
            programmes = [unescape(x).strip() for x in strip_tags(progs.group(1)).split(' · ')] if progs else []
            text = ' ' + re.sub(r'[^a-z]+', ' ', ' '.join(programmes).lower()) + ' '
            subjects = {SUBJECT_TAGS[tg] for tg in tags if tg in SUBJECT_TAGS}
            subjects |= set() if subjects else {key for key, _, _, words in SUBJECTS
                         if any((f' {w[:-1]} ' in text or f' {w[:-1]}s ' in text) if w.endswith('.') else f' {w}' in text for w in words.split())}
            path = link.group(1)
            rows.append({'id': f'{k}/{path.rstrip("/").split("/")[-1]}', 'name': unescape(strip_tags(link.group(2))), 'country': k,
                         'city': unescape(strip_tags(place.group(1)).split(' · ')[0]) if place else '',
                         'programmes': [x for x in programmes if x], 'levels': sorted(levels, key=[l for l, *_ in LEVELS].index),
                         'subjects': [key for key, *_ in SUBJECTS if key in subjects],
                         'note': unescape(note.group(1)) if note else (unescape(strip_tags(extra.group(1))) if extra else ''),
                         'profile': path.lstrip('/')})
    return rows


DATA = build_dataset()
(D / 'data').mkdir(exist_ok=True)
(D / 'data' / 'institutions.json').write_text(__import__('json').dumps({
    'updated': date.today().isoformat(),
    'countries': [{'key': k, 'en': en, 'my': my} for k, en, my, _ in COUNTRIES],
    'levels': [{'key': a, 'en': b, 'my': c} for a, b, c in LEVELS],
    'subjects': [{'key': a, 'en': b, 'my': c} for a, b, c, _ in SUBJECTS],
    'institutions': DATA}, ensure_ascii=False, separators=(',', ':')), encoding='utf8')


def search_html(m):
    t = make_t(m)
    sel = lambda name, label, opts: (f'<label><span>{label}</span><select name="{name}"><option value="">{t("All", "အားလုံး")}</option>'
                                     + ''.join(f'<option value="{v}">{x}</option>' for v, x in opts) + '</select></label>')
    return (f'<form class="usearch" role="search" onsubmit="return false"><div class="ubox"><input type="search" name="q" autocomplete="off" '
            f'placeholder="{t("Search a university, subject or city", "တက္ကသိုလ်၊ ဘာသာရပ် (သို့) မြို့ ရှာပါ")}" aria-label="{t("Search", "ရှာရန်")}"></div>'
            f'<div class="ufilters">'
            + sel('country', t('Country', 'နိုင်ငံ'), [(k, t(en, my)) for k, en, my, _ in COUNTRIES if COUNT[k]])
            + sel('level', t('Level', 'အဆင့်'), [(a, t(b, c)) for a, b, c in LEVELS])
            + sel('subject', t('Subject', 'ဘာသာရပ်'), [(a, t(b, c)) for a, b, c, _ in SUBJECTS])
            + f'<button type="reset" class="ureset">{t("Clear", "ရှင်းမယ်")}</button></div></form>'
            f'<p class="ucount" aria-live="polite"></p><div class="ulist" data-lang="{t("en", "my")}" '
            f'data-l-profile="{t("View profile →", "ကျောင်းအကြောင်း →")}" data-l-ask="{t("Ask about this", "ဒီကျောင်းကို မေးမယ်")}" '
            f'data-l-count="{t("{n} universities and colleges", "တက္ကသိုလ်နဲ့ ကောလိပ် {n} ခု")}" data-l-none="{t("No match. Try fewer filters, or ask us and we will check other options for you.", "ကိုက်ညီတာ မတွေ့ပါ။ စစ်ထုတ်မှု လျှော့ကြည့်ပါ (သို့) ကျွန်ုပ်တို့ကို မေးပါ။")}"></div>'
            f'<noscript><p>{t("Turn on JavaScript to search, or choose a country below.", "ရှာဖွေရန် JavaScript ဖွင့်ပါ (သို့) အောက်က နိုင်ငံကို ရွေးပါ။")}</p></noscript>')


def quick_search(m):
    """Home page search bar with popular subjects (links into the Universities search)."""
    t = make_t(m); home = t('/', '/my/')
    chips = [('business', t('Business', 'စီးပွားရေး')), ('computing', t('Computer Science', 'ကွန်ပျူတာ')),
             ('health', t('Nursing', 'သူနာပြု')), ('engineering', t('Engineering', 'အင်ဂျင်နီယာ')), ('hospitality', t('Hospitality', 'ဟိုတယ်'))]
    return (f'<section id="find-uni" class="quick"><h2>{t("Find the right programme", "သင့်တော်တဲ့ သင်တန်းကို ရှာပါ")}</h2>'
            f'<p>{t(f"Search {len(DATA)} universities and colleges in {sum(1 for k in COUNT if COUNT[k])} countries by subject, level and city.", f"နိုင်ငံ {num(sum(1 for k in COUNT if COUNT[k]), 1)} ခုမှ တက္ကသိုလ်နဲ့ ကောလိပ် {num(len(DATA), 1)} ခုကို ဘာသာရပ်၊ အဆင့်၊ မြို့အလိုက် ရှာပါ။")}</p>'
            f'<form class="ubox" action="universities/" method="get"><input type="search" name="q" placeholder="{t("Search a university, subject or city", "တက္ကသိုလ်၊ ဘာသာရပ် (သို့) မြို့ ရှာပါ")}" aria-label="{t("Search", "ရှာရန်")}">'
            f'<button class="btn" type="submit">{t("Search", "ရှာမယ်")}</button></form><div class="chips">'
            + ''.join(f'<a href="{home}universities/?subject={k}">{x}</a>' for k, x in chips) + '</div></section>')


# ---------------------------------------------------------------- read what we move off the old home pages
old = {m: (D / ('my/' if m else '') / 'index.html').read_text() for m in (0, 1)}
budget = {}
templates = {}
for m in (0, 1):
    s = old[m]
    a = s.index('<div class="light"><section id="budget">'); b = s.index('<section id="services">')
    budget[m] = s[a:b]
    templates[m] = ''.join(re.findall(r'<template id="visa-[^"]+">.*?</template>', s, re.S))

# ---------------------------------------------------------------- new pages
for m in (0, 1):
    t = make_t(m); home = t('/', '/my/')

    # Home
    title = t('Study abroad from Myanmar', 'မြန်မာနိုင်ငံမှ နိုင်ငံခြားပညာသင်ခရီး')
    desc = t('Compare universities in 9 countries, plan your budget and apply with Abtrow’s Yangon team.',
             'နိုင်ငံ ၉ ခုက တက္ကသိုလ်တွေကို နှိုင်းယှဉ်ပါ၊ ဘတ်ဂျက်တွက်ပါ၊ Abtrow ရန်ကုန်အဖွဲ့နဲ့ လျှောက်ပါ။')
    trust = [(t('9 countries', 'နိုင်ငံ ၉ ခု'), t('Europe, Asia, Oceania and North America', 'ဥရောပ၊ အာရှ၊ သမုဒ္ဒရာဒေသ၊ မြောက်အမေရိက')),
             (t(f'{TOTAL_ROUND}+ institutions', f'ကျောင်း {num(TOTAL_ROUND, 1)} ကျော်'), t('Each linked to its official pages', 'တရားဝင်လင့်ခ်တွေနဲ့')),
             (t('No fee to ask', 'မေးမြန်းခ မရှိ'), t('No payment at the enquiry stage', 'စုံစမ်းမေးမြန်းချိန်မှာ ငွေမပေးရပါ')),
             (t('Yangon office', 'ရန်ကုန်ရုံး'), t('Thaketa · Burmese and English', 'သာကေတ · မြန်မာ / အင်္ဂလိပ်'))]
    tools = [('universities/', t('Find a university', 'တက္ကသိုလ်ရှာမယ်'), t(f'Search {TOTAL_ROUND}+ institutions by subject, level and city.', f'ကျောင်း {num(TOTAL_ROUND, 1)} ကျော်ကို ဘာသာရပ်၊ အဆင့်၊ မြို့အလိုက် ရှာပါ။'), t('Search →', 'ရှာမယ် →')),
             ('costs/', t('Cost planner', 'စရိတ်တွက်ရန်'), t('Estimate your first-year budget, in kyat too.', 'ပထမနှစ် ဘတ်ဂျက်ကို ကျပ်ငွေနဲ့ပါ တွက်ကြည့်ပါ။'), t('Calculate →', 'တွက်မယ် →')),
             ('student-preparation/', t('Student stories', 'ပြင်ဆင်ပုံ ဇာတ်လမ်းများ'), t('Follow a student’s journey and tick off your documents.', 'ကျောင်းသားတစ်ဦးရဲ့ ခရီးကို လိုက်ကြည့်ပြီး စာရွက်စာတမ်း စစ်ပါ။'), t('Read →', 'ဖတ်မယ် →')),
             ('#ask', t('Ask Abtrow AI', 'Abtrow AI ကို မေးပါ'), t('Quick answers in Burmese or English, day or night.', 'မြန်မာ / အင်္ဂလိပ်လို အချိန်မရွေး မေးနိုင်ပါတယ်။'), t('Ask now →', 'မေးမယ် →'))]
    body = (f'<main class="home"><div class="hero"><img src="/student.webp" alt="" fetchpriority="high"><article><div class="tag">{t("Abtrow Education · Yangon", "Abtrow ပညာရေး · ရန်ကုန်")}</div>'
            f'<h1>{t("Study abroad<br>from <b>Myanmar</b>", "နိုင်ငံခြားမှာ<br><b>ပညာသင်ချင်လား</b>")}</h1>'
            f'<p>{t("Compare universities in 9 countries, plan your budget and apply with a Yangon team that explains every step in Burmese.", "နိုင်ငံ ၉ ခုက တက္ကသိုလ်တွေကို နှိုင်းယှဉ်ပါ၊ ဘတ်ဂျက်တွက်ပါ၊ အဆင့်တိုင်းကို မြန်မာလို ရှင်းပြပေးမယ့် ရန်ကုန်အဖွဲ့နဲ့ လျှောက်ပါ။")}</p>'
            f'<div class="actions"><a class="btn" href="{home}contact/#enquiry">{t("Free consultation", "အခမဲ့ ဆွေးနွေးမယ်")}</a>'
            f'<a class="btn outline" href="#countries">{t("Explore destinations", "နိုင်ငံရွေးမယ်")}</a></div></article></div>'
            f'<div class="trust"><section>{track_record(m)}<p class="trust-note"><a href="{home}about/#results">{t("See the universities →", "တက္ကသိုလ်များ ကြည့်ရန် →")}</a></p></section></div>'
            f'<div class="light">{quick_search(m)}</div>'
            f'<section id="countries"><div class="row"><h2>{t("Where would you like to study?", "ဘယ်နိုင်ငံမှာ ပညာသင်ချင်လဲ")}</h2></div>{country_grid(m)}</section>'
            f'<div class="light"><section id="services"><h2>{t("How we help", "ဘယ်လို ကူညီပေးလဲ")}</h2>{services(m)}'
            f'<p class="more"><a href="{home}about/">{t("More about Abtrow →", "Abtrow အကြောင်း ပိုသိရန် →")}</a></p></section></div>'
            f'<section id="tools"><h2>{t("Plan it yourself", "ကိုယ်တိုင် စီစဉ်ကြည့်ပါ")}</h2><div class="tools">'
            + ''.join(f'<a href="{s if s.startswith("#") else home + s}"{" data-open-talk" if s == "#ask" else ""}><strong>{h}</strong><span>{p}</span><em>{e}</em></a>' for s, h, p, e in tools)
            + '</div></section><span id="ask"></span></main>')
    write(home, head(m, home, title, desc) + header(m, home, lang_href_for(m, home)) + body + footer(m) + '<script src="/app.js"></script>')

    # Destinations
    path = home + 'destinations/'
    body = (pagehead(t('Destinations', 'ပညာသင်နိုင်ငံများ'), t('Nine countries, each with a guide to universities, costs and visa steps.', 'နိုင်ငံ ၉ ခု၊ တစ်ခုချင်းစီမှာ တက္ကသိုလ်၊ စရိတ်နဲ့ ဗီဇာအဆင့်တွေ ပါဝင်ပါတယ်။'))
            + f'<main><section id="countries">{country_grid(m, captions=True)}</section></main>')
    write(path, head(m, path, t('Study destinations', 'ပညာသင်နိုင်ငံများ'), t('Study in 9 countries from Myanmar: guides to universities, costs and visas.', 'မြန်မာနိုင်ငံမှ နိုင်ငံ ၉ ခုမှာ ပညာသင်ဖို့ တက္ကသိုလ်၊ စရိတ်နဲ့ ဗီဇာ လမ်းညွှန်။'))
          + header(m, path, lang_href_for(m, path)) + body + footer(m) + '<script src="/app.js"></script>')

    # Universities
    path = home + 'universities/'
    cards = ''
    for j, (k, en, my, _) in enumerate(COUNTRIES):
        info = (t(f'{COUNT[k]} institutions · by subject, level and city', f'ကျောင်း {num(COUNT[k], 1)} ခု · ဘာသာရပ်၊ အဆင့်၊ မြို့အလိုက်') if COUNT[k]
                else t('Country guide and visa links', 'နိုင်ငံလမ်းညွှန်နဲ့ ဗီဇာလင့်ခ်များ'))
        cards += f'<a href="{home}study-in-{k}/{finder_anchor(k)}"><img loading="lazy" alt="" src="/{j}.webp"><div><strong>{t(en, my)}</strong><span>{info}</span></div></a>'
    body = (pagehead(t('Find a university', 'တက္ကသိုလ်ရှာမယ်'), t(f'Search {len(DATA)} universities and colleges by name, subject, level and city, then open a profile or ask us about it.', f'တက္ကသိုလ်နဲ့ ကောလိပ် {num(len(DATA), 1)} ခုကို အမည်၊ ဘာသာရပ်၊ အဆင့်၊ မြို့အလိုက် ရှာပြီး အသေးစိတ်ကြည့်ပါ (သို့) ကျွန်ုပ်တို့ကို မေးပါ။'))
            + f'<main><section id="search">{search_html(m)}</section>'
            f'<div class="light"><section id="by-country"><h2>{t("Browse by country", "နိုင်ငံအလိုက် ကြည့်ရန်")}</h2><div class="unis">{cards}</div></section></div></main>')
    write(path, head(m, path, t('Find a university', 'တက္ကသိုလ်ရှာမယ်'), t(f'Search {TOTAL_ROUND}+ universities and colleges in 9 countries for Myanmar students.', f'မြန်မာကျောင်းသားများအတွက် နိုင်ငံ ၉ ခုမှ တက္ကသိုလ်နဲ့ ကောလိပ် {num(TOTAL_ROUND, 1)} ကျော်။'))
          + header(m, path, lang_href_for(m, path)) + body + footer(m) + '<script src="/search.js" defer></script>')

    # Costs (the planner moved off the home page)
    path = home + 'costs/'
    planner = re.sub(r'(<section id="budget">)<h2>.*?</h2>', r'\1', budget[m], count=1, flags=re.S)
    body = (pagehead(t('First-year cost planner', 'ပထမနှစ် ကုန်ကျစရိတ်တွက်မယ်'), t('Pick a country to load an example, then replace the figures with your own offer and quotes.', 'နိုင်ငံတစ်ခုရွေးပြီး ဥပမာကို ကြည့်ပါ၊ ပြီးရင် ကိုယ့်ကျောင်းရဲ့ ကြေးတွေနဲ့ အစားထိုးပါ။'))
            + f'<main>{planner}</main>')
    write(path, head(m, path, t('First-year cost planner', 'ပထမနှစ် ကုန်ကျစရိတ်တွက်မယ်'), t('Estimate tuition, living costs and visa fees for your first year abroad, in your currency and in kyat.', 'ပထမနှစ် ကျောင်းလခ၊ နေထိုင်စရိတ်နဲ့ ဗီဇာကြေးကို ကျပ်ငွေနဲ့ပါ တွက်ကြည့်ပါ။'), css=('/costs.css',))
          + header(m, path, lang_href_for(m, path)) + body + footer(m) + templates[m] + '<script src="/costs.js"></script>')

    # About
    path = home + 'about/'
    principles = [
        (t('Honest about every route', 'လမ်းကြောင်းတိုင်းကို ပွင့်ပွင့်လင်းလင်း'), t('If a route is closed or risky for Myanmar applicants, such as the current UK Student visa refusals, we tell you before you spend money.', 'မြန်မာလျှောက်ထားသူတွေအတွက် ပိတ်ထားတဲ့ (သို့) အန္တရာယ်များတဲ့ လမ်းကြောင်း (ဥပမာ လက်ရှိ ယူကေ ကျောင်းသားဗီဇာ ငြင်းပယ်မှု) ရှိရင် ငွေမကုန်ခင် ပြောပြပါတယ်။')),
        (t('Official sources', 'တရားဝင် ရင်းမြစ်များ'), t('Fees, deadlines and visa steps on this site link to the university or government page they come from.', 'ဒီဆိုက်ပေါ်က ကြေး၊ နောက်ဆုံးရက်နဲ့ ဗီဇာအဆင့်တွေကို တက္ကသိုလ် (သို့) အစိုးရ စာမျက်နှာနဲ့ ချိတ်ထားပါတယ်။')),
        (t('Costs in writing', 'ကုန်ကျစရိတ်ကို စာနဲ့'), t('There is no payment at the enquiry stage. Before you commit, we give you our service fee, deposits, university charges and refund terms in writing.', 'စုံစမ်းမေးမြန်းချိန်မှာ ငွေပေးစရာ မလိုပါ။ မဆုံးဖြတ်ခင် ဝန်ဆောင်ခ၊ စပေါ်ငွေ၊ တက္ကသိုလ်ကြေးနဲ့ ငွေပြန်အမ်းစည်းကမ်းတွေကို စာနဲ့ ပေးပါတယ်။')),
        (t('Your documents stay private', 'ကိုယ်ရေးအချက်အလက် လုံခြုံရေး'), t('Please don’t send passport or bank details through chat or this website. We will tell you when and how to share documents.', 'ပတ်စပို့နဲ့ ဘဏ်အချက်အလက်တွေကို chat (သို့) ဒီဝက်ဘ်ဆိုက်ကနေ မပို့ပါနဲ့။ စာရွက်စာတမ်း ဘယ်အချိန် ဘယ်လိုပို့ရမလဲ ပြောပြပေးပါမယ်။'))]
    body = (pagehead(t('About ABTROW', 'ABTROW အကြောင်း'), t('A Better Tomorrow: an international education consultancy in Yangon, established in 2023.', 'A Better Tomorrow · ၂၀၂၃ ခုနှစ်မှ စတင်ခဲ့တဲ့ ရန်ကုန်က နိုင်ငံတကာ ပညာရေး အတိုင်ပင်ခံလုပ်ငန်း။'))
            + f'<main><section class="lead"><p>{t("Established in 2023, ABTROW is an international education consultancy helping Myanmar students pursue higher education abroad. From university selection and applications to visa preparation and pre-departure support, we guide students towards a better tomorrow.", "၂၀၂၃ ခုနှစ်မှာ တည်ထောင်ခဲ့တဲ့ ABTROW ဟာ မြန်မာကျောင်းသားတွေ နိုင်ငံခြားမှာ အဆင့်မြင့်ပညာ ဆက်လက်သင်ယူနိုင်ဖို့ ကူညီပေးတဲ့ နိုင်ငံတကာ ပညာရေး အတိုင်ပင်ခံလုပ်ငန်း ဖြစ်ပါတယ်။ တက္ကသိုလ်ရွေးချယ်ခြင်း၊ လျှောက်ထားခြင်းကနေ ဗီဇာပြင်ဆင်ခြင်းနဲ့ ခရီးမထွက်မီ အကူအညီအထိ ပိုကောင်းတဲ့ မနက်ဖြန်ဆီ လမ်းပြပေးပါတယ်။")}</p></section>'
            f'<div class="trust"><section>{track_record(m)}</section></div>'
            f'<section id="results"><h2>{t("Universities we have worked with", "အတူလုပ်ဆောင်ခဲ့တဲ့ တက္ကသိုလ်များ")}</h2><p>{t(f"{N_UNIS} universities in {N_CTRY} countries where we have supported our students’ applications.", f"ကျောင်းသားတွေရဲ့ လျှောက်လွှာကို ကူညီပေးခဲ့တဲ့ နိုင်ငံ {num(N_CTRY, 1)} ခုက တက္ကသိုလ် {num(N_UNIS, 1)} ခု။")}</p>{results_html(m)}</section>'
            f'<div class="light"><section id="services"><h2>{t("What we do", "ကျွန်ုပ်တို့ ဘာလုပ်ပေးလဲ")}</h2>{services(m)}</section></div>'
            f'<section id="principles"><h2>{t("How we work", "ကျွန်ုပ်တို့ရဲ့ လုပ်ငန်းစဉ်")}</h2><div class="principles">'
            + ''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in principles)
            + f'</div></section>'
            f'<section id="office"><h2>{t("Our office", "ရုံးလိပ်စာ")}</h2><p class="visit-addr"><strong>{CO_NAME}</strong><br>{visit.ADDRESS[m]}</p>'
            f'<div class="actions"><a class="btn" href="{home}contact/#visit">{t("Map and directions", "မြေပုံနဲ့ လမ်းညွှန်")}</a><a href="{home}contact/">{t("All contact options →", "ဆက်သွယ်နိုင်တဲ့ နည်းလမ်းအားလုံး →")}</a></div></section></main>')
    write(path, head(m, path, t('About Abtrow', 'Abtrow အကြောင်း'), t('Abtrow Education is a study-abroad consultancy in Thaketa, Yangon, helping Myanmar students choose, apply and prepare.', 'Abtrow Education သည် ရန်ကုန်၊ သာကေတရှိ နိုင်ငံခြားပညာသင် အတိုင်ပင်ခံလုပ်ငန်းဖြစ်ပါတယ်။'))
          + header(m, path, lang_href_for(m, path)) + body + footer(m))

    # Contact
    path = home + 'contact/'
    channels = [(MESSENGER, 'Messenger', t('Chat with our Facebook page', 'Facebook စာမျက်နှာနဲ့ စကားပြောရန်')),
                (VIBER, 'Viber', PHONE_LABEL), (f'tel:{PHONE}', t('Phone', 'ဖုန်း'), PHONE_LABEL),
                (f'mailto:{EMAIL}', t('Email', 'အီးမေးလ်'), EMAIL), (FACEBOOK, 'Facebook', 'Abtrow Education')]
    dest_opts = f'<option value="">{t("Not sure yet", "မဆုံးဖြတ်ရသေး")}</option>' + ''.join(f'<option value="{k}">{t(en, my)}</option>' for k, en, my, _ in COUNTRIES)
    levels = [t('Foundation or diploma', 'ဖောင်ဒေးရှင်း (သို့) ဒီပလိုမာ'), t('Bachelor’s', 'ဘွဲ့ကြို'), t('Master’s', 'မဟာဘွဲ့'), t('PhD', 'ပါရဂူ')]
    level_opts = f'<option value="">{t("Not sure yet", "မသေချာသေး")}</option>' + ''.join(f'<option>{x}</option>' for x in levels)
    err = t(f'Sorry, it didn’t send. Please message us on <a href="{MESSENGER}">Messenger</a> or <a href="{VIBER}">Viber</a>, or call <a href="tel:{PHONE}">{PHONE_LABEL}</a>.',
            f'တောင်းပန်ပါတယ်၊ မပို့နိုင်ပါ။ <a href="{MESSENGER}">Messenger</a> (သို့) <a href="{VIBER}">Viber</a> ကနေ ပို့ပါ၊ (သို့) <a href="tel:{PHONE}">{PHONE_LABEL}</a> ကို ဖုန်းဆက်ပါ။')
    form = (f'<form class="enquiry" id="enquiry-form" novalidate data-sending="{t("Sending…", "ပို့နေပါတယ်…")}" '
            f'data-ok="{t("Thank you! Your enquiry has been sent. A counsellor will contact you soon.", "ကျေးဇူးတင်ပါတယ်။ စုံစမ်းမှု ပို့ပြီးပါပြီ။ အတိုင်ပင်ခံက မကြာခင် ဆက်သွယ်ပေးပါမယ်။")}" data-err="{escape(err, quote=True)}" data-mail="{t("Send these details by email", "ဒီအချက်အလက်တွေကို အီးမေးလ်နဲ့ ပို့မယ်")}">'
            f'<label>{t("Name", "အမည်")} *<input name="name" required maxlength="80" autocomplete="name"></label>'
            f'<label>{t("Phone or Viber number", "ဖုန်း (သို့) Viber နံပါတ်")} *<input name="contact" required maxlength="40" inputmode="tel" autocomplete="tel"></label>'
            f'<label>{t("Email (optional)", "အီးမေးလ် (မထည့်လည်းရ)")}<input name="email" type="email" maxlength="100" autocomplete="email"></label>'
            f'<label>{t("Destination", "သွားချင်တဲ့နိုင်ငံ")}<select name="destination">{dest_opts}</select></label>'
            f'<label>{t("Study level", "ပညာအဆင့်")}<select name="level">{level_opts}</select></label>'
            f'<label>{t("When do you want to start?", "ဘယ်အချိန် စတက်ချင်လဲ")}<input name="start" maxlength="40" placeholder="{t("e.g. September 2027", "ဥပမာ ၂၀၂၇ စက်တင်ဘာ")}"></label>'
            f'<label class="full">{t("Your question", "မေးချင်တာ")}<textarea name="message" maxlength="1500" placeholder="{t("Subject, latest grades, English test and budget", "ဘာသာရပ်၊ နောက်ဆုံးအမှတ်၊ အင်္ဂလိပ်စာ စာမေးပွဲရလဒ်နဲ့ ဘတ်ဂျက်")}"></textarea></label>'
            f'<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>'
            f'<label class="full check"><input type="checkbox" name="consent" required><span>{t("I agree that Abtrow may contact me about this enquiry.", "ဒီစုံစမ်းမှုနဲ့ပတ်သက်ပြီး Abtrow က ကျွန်ုပ်ကို ပြန်ဆက်သွယ်ခွင့်ပြုပါတယ်။")}</span></label>'
            f'<p class="full note">{t("Please don’t include passport or bank details.", "ပတ်စပို့နဲ့ ဘဏ်အချက်အလက် မထည့်ပါနဲ့။")}</p>'
            f'<div class="full"><button type="submit" class="btn">{t("Send enquiry", "ပို့မယ်")}</button><p id="enquiry-status" class="status" role="status" aria-live="polite"></p></div></form>')
    body = (pagehead(t('Contact us', 'ဆက်သွယ်ရန်'), t('Message us the way you like. We answer in Burmese or English.', 'အဆင်ပြေတဲ့နည်းနဲ့ ဆက်သွယ်ပါ။ မြန်မာ / အင်္ဂလိပ် နှစ်မျိုးလုံးနဲ့ ပြန်ဖြေပေးပါတယ်။'))
            + '<main><section><div class="channels">' + ''.join(f'<a href="{u}"><strong>{n}</strong><span>{d}</span></a>' for u, n, d in channels) + '</div></section>'
            + f'<div class="light"><section id="enquiry"><h2>{t("Send an enquiry", "စုံစမ်းမေးမြန်းရန်")}</h2><p>{t("Tell us a little about your plans and a counsellor will contact you.", "သင့်အစီအစဉ်ကို အတိုချုံး ပြောပြပါ။ အတိုင်ပင်ခံက ပြန်ဆက်သွယ်ပေးပါမယ်။")}</p>{form}</section></div>'
            + visit.visit_section(m).replace('<div class="light">', '<div>', 1) + '</main>')
    write(path, head(m, path, t('Contact Abtrow', 'Abtrow ကို ဆက်သွယ်ရန်'), t('Call, message on Messenger or Viber, send an enquiry or visit our office in Thaketa, Yangon.', 'ဖုန်း၊ Messenger၊ Viber နဲ့ ဆက်သွယ်ပါ၊ စုံစမ်းမှုပို့ပါ (သို့) သာကေတရုံးကို လာပါ။'))
          + header(m, path, lang_href_for(m, path)) + body + footer(m))

# ---------------------------------------------------------------- student portal and staff page (shells filled by JS)
import portal_pages
portal_pages.build(head, header, footer, write, lang_href_for, make_t, pagehead)

# ---------------------------------------------------------------- every page: new header/footer, links, country summaries
FOLD_WARN = []
for page in D.rglob('index.html'):
    rel = '/' + page.parent.relative_to(D).as_posix() + '/'
    rel = '/' if rel == '/./' else rel
    m = 1 if rel.startswith('/my/') else 0
    t = make_t(m); home = t('/', '/my/')
    s = page.read_text()
    if '<header class="top">' not in s:
        lang = re.search(r'<a class="lang" href="([^"]+)"', s)
        s = re.sub(r'<header>.*?</header>', lambda _: header(m, rel, lang[1] if lang else lang_href_for(m, rel)), s, count=1, flags=re.S)
        s = re.sub(r'<footer.*?</footer>', lambda _: footer(m), s, count=1, flags=re.S)
    # old links to the home-page sections and the Google Form
    s = s.replace(f'href="{FORM}" target="_blank" rel="noopener noreferrer"', f'href="{home}contact/#enquiry"')
    s = re.sub(r'href="(/my/|/)(\?country=[a-z-]+)?#budget"', r'href="\1costs/\2"', s)
    s = re.sub(r'href="(/my/|/)#visit"', r'href="\1contact/#visit"', s)
    s = re.sub(r'href="(/my/|/)#countries"', r'href="\1destinations/"', s)
    s = re.sub(r'href="(/my/|/)#services"', r'href="\1about/#services"', s)
    key = rel[len(home):].split('/')[0].removeprefix('study-in-')
    main_country = rel == f'{home}study-in-{key}/' and key in COUNT
    if main_country:
        s = re.sub(r'<a class="(visaquick|costjump)"[^>]*>.*?</a>', '', s)
        if '<form id="filters">' in s and key != 'hungary':
            i = s.index('<form id="filters">'); h = s.rindex('<h2', 0, i)
            tag_end = s.index('>', h)
            if 'id=' not in s[h:tag_end]:
                s = s[:h] + '<h2 id="find"' + s[h + 3:]
        if COUNT[key]:
            tiles = [(finder_anchor(key), t('Universities', 'တက္ကသိုလ်များ'), t(f'{COUNT[key]} to compare →', f'{num(COUNT[key], 1)} ခု နှိုင်းယှဉ်ရန် →')),
                     (f'{home}costs/?country={key}', t('Costs', 'စရိတ်'), t('Estimate your first year →', 'ပထမနှစ်စရိတ် တွက်ရန် →')),
                     ('#visa-links', t('Visa', 'ဗီဇာ'), t('Steps and official links →', 'အဆင့်နဲ့ တရားဝင်လင့်ခ်များ →'))]
            summary = ('<div class="summary"><section>' + ''.join(f'<a class="tile" href="{u}"><small>{a}</small><strong>{b}</strong></a>' for u, a, b in tiles)
                       + f'<a class="btn" href="{home}contact/?country={key}#enquiry">{t("Free consultation", "အခမဲ့ ဆွေးနွေးမယ်")}</a></section></div>')
            j = s.index('<div class="sky">'); k = s.index('</section>', j)
            k = s.index('</div>', k) + 6
            s = s[:k] + summary + s[k:]
            # fold the guide sections (h2 groups) that come before the finder
            if '<section id="directory">' in s:
                a = s.index('<section id="directory">') + len('<section id="directory">')
                end = s.index('</section><section id="courses">') if '<section id="courses">' in s else s.index('<h2 id="find"')
                region = s[a:end]
                starts = [x.start() for x in re.finditer(r'<h2[ >]', region)]
                if starts:
                    out = region[:starts[0]]
                    ok = True
                    for n, st in enumerate(starts):
                        grp = region[st:starts[n + 1] if n + 1 < len(starts) else len(region)]
                        e = grp.index('</h2>') + 5
                        rest = grp[e:]
                        if rest.count('<div') != rest.count('</div>') or rest.count('<section') != rest.count('</section>'):
                            ok = False; break
                        out += f'<details class="fold"><summary>{grp[:e]}</summary><div class="fold-body">{rest}</div></details>'
                    if ok:
                        s = s[:a] + out + s[end:]
                    else:
                        FOLD_WARN.append(rel)
    css = '<link rel="stylesheet" href="/site.css">'
    if css not in s:
        s = s.replace('<body>', css + '<body>', 1)
        s = s.replace('</body>', '<script src="/site.js" defer></script></body>') if '</body>' in s else s + '<script src="/site.js" defer></script>'
    theme = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;500;600;700&family=Noto+Sans+Myanmar:wght@400;500;600;700&display=swap">'
             '<link rel="stylesheet" href="/theme.css">')
    if '/theme.css' not in s:  # light theme loads last, after every page stylesheet
        s = s.replace('<body>', theme + '<body>', 1)
    scheme = '<meta name="color-scheme" content="only light">'
    if scheme not in s:  # stop phones in dark mode from auto-darkening the page (navy text vanished on black)
        s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + scheme, 1)
    page.write_text(s)

sm = D / 'sitemap.xml'
if sm.exists():
    extra = ''.join(f'<url><loc>{base}{h}{p}</loc></url>' for h in ('/', '/my/') for p in ('destinations/', 'universities/', 'costs/', 'about/', 'contact/'))
    sm.write_text(sm.read_text().replace('</urlset>', extra + '</urlset>'))
print('redesign:', TOTAL, 'institutions', COUNT, '| fold skipped:', FOLD_WARN)
