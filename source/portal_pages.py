"""Student portal pages (/portal/, /my/portal/) and the staff page (/staff/). Called from redesign.py.
The pages are shells: assets/portal.js and assets/staff.js fill them from /api/portal/* and /api/staff/*."""

DESTS = [('united-kingdom', 'United Kingdom', 'ယူကေ'), ('germany', 'Germany', 'ဂျာမနီ'), ('hungary', 'Hungary', 'ဟန်ဂေရီ'),
         ('thailand', 'Thailand', 'ထိုင်း'), ('singapore', 'Singapore', 'စင်ကာပူ'), ('vietnam', 'Vietnam', 'ဗီယက်နမ်'),
         ('new-zealand', 'New Zealand', 'နယူးဇီလန်'), ('malaysia', 'Malaysia', 'မလေးရှား'), ('canada', 'Canada', 'ကနေဒါ')]
LEVELS = [('Foundation', 'Foundation', 'ဖောင်ဒေးရှင်း'), ('Diploma', 'Diploma', 'ဒီပလိုမာ'), ('Bachelor', 'Bachelor’s', 'ဘွဲ့ကြို'),
          ('Master', 'Master’s', 'မဟာဘွဲ့'), ('PhD', 'PhD', 'ပါရဂူ'), ('Not sure', 'Not sure yet', 'မသေချာသေးပါ')]
NOINDEX = '<meta name="robots" content="noindex">'


def options(items, m, blank):
    return f'<option value="">{blank}</option>' + ''.join(f'<option value="{v}">{my if m else en}</option>' for v, en, my in items)


def build(head, header, footer, write, lang_href_for, make_t, pagehead):
    for m in (0, 1):
        t = make_t(m)
        path = t('/portal/', '/my/portal/')
        dest = options(DESTS, m, t('Not sure yet', 'မသေချာသေးပါ'))
        level = options(LEVELS, m, t('Choose', 'ရွေးပါ'))
        signin = (f'<section id="p-signin" class="pcard" hidden><h2>{t("Sign in", "အကောင့်ဝင်ရန်")}</h2>'
                  f'<p>{t("We email you a 6-digit code. No password needed.", "ဂဏန်း ၆ လုံးပါ ကုဒ်ကို အီးမေးလ်ဖြင့် ပို့ပေးပါမယ်။ စကားဝှက် မလိုပါ။")}</p>'
                  f'<form id="f-email" class="pform"><label>{t("Email", "အီးမေးလ်")}<input type="email" name="email" autocomplete="email" required></label>'
                  f'<div class="ts"></div><button class="btn" type="submit">{t("Email me a code", "ကုဒ် ပို့ပေးပါ")}</button></form>'
                  f'<form id="f-code" class="pform" hidden><label>{t("6-digit code", "ဂဏန်း ၆ လုံး ကုဒ်")}<input name="code" inputmode="numeric" autocomplete="one-time-code" pattern="[0-9]{{6}}" maxlength="6" required></label>'
                  f'<button class="btn" type="submit">{t("Sign in", "ဝင်မယ်")}</button> <button class="linkish" type="button" id="b-back">{t("Use another email", "အခြား အီးမေးလ် သုံးမယ်")}</button></form>'
                  f'<p class="pstatus" role="status" aria-live="polite"></p>'
                  f'<p>{t("New here?", "ပထမဆုံး အကြိမ်လား။")} <button class="linkish" type="button" id="b-to-register">{t("Create your student page", "ကျောင်းသား စာမျက်နှာ ဖွင့်မယ်")}</button></p></section>')
        register = (f'<section id="p-register" class="pcard" hidden><h2>{t("Create your student page", "ကျောင်းသား စာမျက်နှာ ဖွင့်ရန်")}</h2>'
                    f'<p>{t("See your application status, your next step and what to prepare, and get every update by email.", "လျှောက်လွှာ အခြေအနေ၊ နောက်တစ်ဆင့်နဲ့ ပြင်ဆင်ရမယ့်အရာတွေကို ကြည့်နိုင်ပြီး အပ်ဒိတ်တိုင်းကို အီးမေးလ်ဖြင့် ရရှိပါမယ်။")}</p>'
                    f'<form id="f-register" class="pform grid">'
                    f'<label>{t("Full name", "အမည်အပြည့်အစုံ")}<input name="name" autocomplete="name" maxlength="80" required></label>'
                    f'<label>{t("Email", "အီးမေးလ်")}<input type="email" name="email" autocomplete="email" required></label>'
                    f'<label>{t("Phone / Viber", "ဖုန်း / Viber")}<input type="tel" name="phone" autocomplete="tel" placeholder="+95 9 …"></label>'
                    f'<label>{t("Preferred language", "အသုံးပြုလိုသည့် ဘာသာ")}<select name="lang"><option value="my"{"" if not m else " selected"}>မြန်မာ</option><option value="en"{" selected" if not m else ""}>English</option></select></label>'
                    f'<label>{t("Where do you want to study?", "ဘယ်နိုင်ငံမှာ ပညာသင်ချင်လဲ")}<select name="destination">{dest}</select></label>'
                    f'<label>{t("Study level", "ပညာအဆင့်")}<select name="level">{level}</select></label>'
                    f'<label>{t("When do you want to start?", "ဘယ်အချိန် စတက်ချင်လဲ")}<input name="start" maxlength="40" placeholder="{t("e.g. September 2027", "ဥပမာ ၂၀၂၇ စက်တင်ဘာ")}"></label>'
                    f'<input name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
                    f'<label class="full check"><input type="checkbox" name="consent" required><span>{t("I agree that ABTROW keeps my details to advise me and emails me updates about my own application.", "ကျွန်ုပ်ကို အကြံပေးရန် ABTROW က ကျွန်ုပ်၏ အချက်အလက်များ သိမ်းဆည်းခြင်းနှင့် ကျွန်ုပ်၏ လျှောက်လွှာ အပ်ဒိတ်များကို အီးမေးလ်ဖြင့် ပို့ခြင်းကို သဘောတူပါသည်။")}</span></label>'
                    f'<label class="full check"><input type="checkbox" name="sms"><span>{t("Also send a short SMS alert to my phone when my status changes (optional).", "အခြေအနေ ပြောင်းလဲတိုင်း ဖုန်းသို့ SMS အတိုလည်း ပို့ပေးပါ (မဖြစ်မနေ မဟုတ်ပါ)။")}</span></label>'
                    f'<label class="full check"><input type="checkbox" name="marketing"><span>{t("Send me news about scholarships and new intakes (optional).", "ပညာသင်ဆုနဲ့ ကျောင်းဝင်ချိန်အသစ် သတင်းများ ပို့ပေးပါ (မဖြစ်မနေ မဟုတ်ပါ)။")}</span></label>'
                    f'<p class="full note">{t("Please don’t send passport or bank details here. Your counsellor will tell you how to share documents safely.", "ပတ်စပို့နဲ့ ဘဏ်အချက်အလက်ကို ဒီမှာ မပို့ပါနဲ့။ စာရွက်စာတမ်းများကို လုံခြုံစွာ ပေးပို့နည်းကို အတိုင်ပင်ခံက ပြောပြပါမယ်။")}</p>'
                    f'<div class="full ts"></div><div class="full"><button class="btn" type="submit">{t("Create and email me a code", "ဖွင့်ပြီး ကုဒ် ပို့ပေးပါ")}</button> '
                    f'<button class="linkish" type="button" id="b-to-signin">{t("I already have one: sign in", "အကောင့် ရှိပြီးသား: ဝင်မယ်")}</button></div></form>'
                    f'<p class="pstatus" role="status" aria-live="polite"></p></section>')
        dash = '<div id="p-dash" hidden></div>'
        closed = (f'<section id="p-closed" class="pcard" hidden><h2>{t("Opening soon", "မကြာမီ ဖွင့်ပါမယ်")}</h2>'
                  f'<p>{t("The student page is not open yet. Please contact us for your application status.", "ကျောင်းသား စာမျက်နှာ မဖွင့်ရသေးပါ။ လျှောက်လွှာ အခြေအနေအတွက် ကျွန်ုပ်တို့ကို ဆက်သွယ်ပါ။")}</p>'
                  f'<p><a class="btn" href="{t("/", "/my/")}contact/">{t("Contact us", "ဆက်သွယ်ရန်")}</a></p></section>')
        body = (pagehead(t('Your student page', 'ကျောင်းသား စာမျက်နှာ'), t('Your status, your next step and what to prepare, in one place.', 'လျှောက်လွှာ အခြေအနေ၊ နောက်တစ်ဆင့်နဲ့ ပြင်ဆင်ရမယ့်အရာများ တစ်နေရာတည်းမှာ။'))
                + f'<main id="portal"><section class="pwrap"><noscript>{t("Please turn on JavaScript to use this page.", "ဤစာမျက်နှာကို သုံးရန် JavaScript ဖွင့်ပါ။")}</noscript>'
                + f'<p id="p-loading">{t("Loading…", "ဖွင့်နေပါသည်…")}</p>{signin}{register}{closed}{dash}</section></main>')
        html = head(m, path, t('Student page', 'ကျောင်းသား စာမျက်နှာ'), t('Sign in to see your ABTROW application status and next steps.', 'ABTROW လျှောက်လွှာ အခြေအနေနဲ့ နောက်တစ်ဆင့်ကို ကြည့်ရန် ဝင်ပါ။'), css=('/portal.css',))
        html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + NOINDEX, 1)
        write(path, html + header(m, path, lang_href_for(m, path)) + body + footer(m) + '<script src="/portal.js" defer></script>')

    # staff page: English only
    t = make_t(0)
    path = '/staff/'
    body = (pagehead('Staff: student portal', 'Update a student’s stage, tick documents and send messages. Every change emails the student.')
            + '<main id="staff"><section class="pwrap"><p id="s-loading">Loading…</p>'
            + '<section id="s-signin" class="pcard" hidden><h2>Staff sign-in</h2><p>Only addresses on the staff list can sign in. We email you a 6-digit code.</p>'
            + '<form id="s-email" class="pform"><label>Staff email<input type="email" name="email" autocomplete="email" required></label><button class="btn" type="submit">Email me a code</button></form>'
            + '<form id="s-code" class="pform" hidden><label>6-digit code<input name="code" inputmode="numeric" autocomplete="one-time-code" maxlength="6" required></label><button class="btn" type="submit">Sign in</button></form>'
            + '<p class="pstatus" role="status" aria-live="polite"></p></section>'
            + '<div id="s-app" hidden></div></section></main>')
    html = head(0, path, 'Staff', 'ABTROW staff page.', css=('/portal.css',)).replace('<meta charset="utf-8">', '<meta charset="utf-8">' + NOINDEX, 1)
    html = html.replace('<link rel="alternate" hreflang="my" href="https://pages.invalid/my/staff/">', '')
    write(path, html + header(0, path, '/my/') + body + footer(0) + '<script src="/staff.js" defer></script>')
