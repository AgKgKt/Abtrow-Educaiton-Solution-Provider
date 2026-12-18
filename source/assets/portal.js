// ABTROW student page: sign up, sign in with an emailed code, then status, next step, checklist, intakes and messages.
(function () {
  const MY = document.documentElement.lang === 'my';
  const L = MY ? 'my' : 'en';
  const T = MY ? {
    sent: 'ကုဒ်ကို အီးမေးလ်ဖြင့် ပို့ပြီးပါပြီ။ Inbox (သို့) Spam ကို စစ်ကြည့်ပါ။', wrong: 'ကုဒ် မှားနေပါတယ် (သို့) သက်တမ်းကုန်သွားပါပြီ။',
    many: 'ကြိုးစားမှု များလွန်းပါတယ်။ တစ်နာရီခန့် စောင့်ပြီး ထပ်ကြိုးစားပါ။', mail: 'အီးမေးလ် မပို့နိုင်ပါ။ ခဏနေ ထပ်ကြိုးစားပါ (သို့) ကျွန်ုပ်တို့ကို ဆက်သွယ်ပါ။',
    missing: 'လိုအပ်သော အကွက်များကို ဖြည့်ပါ။', consent: 'ဆက်လုပ်ရန် သဘောတူကြောင်း အမှန်ခြစ်ပါ။', phone: 'ဖုန်းနံပါတ် မှန်ကန်စွာ ထည့်ပါ (ဥပမာ +959...)။',
    net: 'ချိတ်ဆက်မှု ပြဿနာ ရှိပါတယ်။ ထပ်ကြိုးစားပါ။', bot: 'လုံခြုံရေး စစ်ဆေးမှု မအောင်မြင်ပါ။ စာမျက်နှာကို ပြန်ဖွင့်ပါ။',
    hello: (n) => `မင်္ဂလာပါ ${n}`, signout: 'ထွက်မယ်', journey: 'သင့် ပညာသင်ခရီး', step: (a, b) => `အဆင့် ${a} / ${b}`,
    now: 'လက်ရှိ အဆင့်', next: 'နောက်တစ်ဆင့်', intake: 'အနီးဆုံး ပိတ်မည့် ကျောင်းဝင်ချိန်', more: 'နောက်ထပ် ကျောင်းဝင်ချိန်များ',
    days: (d) => (d === 0 ? 'ယနေ့ ပိတ်မည်' : `${d} ရက် ကျန်`), paused: 'မြန်မာနိုင်ငံသားများအတွက် ရပ်ဆိုင်းထား (သတင်း)',
    docs: 'စာရွက်စာတမ်း စစ်ဆေးစာရင်း', ready: (a, b) => `အဆင်သင့် ${b} ခုအနက် ${a} ခု`, later: 'နောက်ပိုင်းတွင် လိုအပ်မည်',
    howsend: 'စာရွက်စာတမ်းများကို အတိုင်ပင်ခံထံ ပေးပို့ပါ (သို့) သာကေတရုံးသို့ ယူလာပါ။ မူရင်းများ ပြသရန် လိုနိုင်ပါတယ်။',
    updates: 'စာများနဲ့ အပ်ဒိတ်များ', emails: 'ပို့ထားသော အီးမေးလ်များ', noemails: 'အီးမေးလ် မရှိသေးပါ။', noupdates: 'အပ်ဒိတ် မရှိသေးပါ။',
    ask: 'အတိုင်ပင်ခံကို မေးရန်', askph: 'သင့် မေးခွန်းကို ရေးပါ…', send: 'ပို့မယ်', asked: 'မေးခွန်း ပို့ပြီးပါပြီ။ အတိုင်ပင်ခံက ပြန်ဖြေပါမယ်။',
    you: 'သင် မေးခဲ့သည်', counsellor: 'အတိုင်ပင်ခံ', stagechg: (s) => `အခြေအနေ ပြောင်းလဲ: ${s}`, registered: 'ကျောင်းသား စာမျက်နှာ ဖွင့်ခဲ့သည်',
    settings: 'ကိုယ်ရေးအချက်အလက်နဲ့ အသိပေးချက်များ', save: 'သိမ်းမယ်', saved: 'သိမ်းပြီးပါပြီ။',
    f_phone: 'ဖုန်း / Viber', f_lang: 'ဘာသာ', f_dest: 'ပညာသင်လိုသည့် နိုင်ငံ', f_level: 'ပညာအဆင့်', f_start: 'စတက်လိုသည့် အချိန်',
    f_sms: 'အခြေအနေ ပြောင်းလဲတိုင်း SMS အတိုလည်း ပို့ပေးပါ', f_mk: 'ပညာသင်ဆုနဲ့ ကျောင်းဝင်ချိန်အသစ် သတင်းများ ပို့ပေးပါ',
    smsnote: 'SMS သတိပေးချက်များ မကြာမီ စတင်ပါမယ်။', notsure: 'မသေချာသေးပါ', status: 'အခြေအနေ',
    sent_ok: 'ပို့ပြီး', sent_fail: 'မပို့နိုင်ခဲ့', sent_skip: 'မပို့ရသေး',
  } : {
    sent: 'We emailed you a code. Check your inbox and spam folder.', wrong: 'That code is wrong or has expired.',
    many: 'Too many tries. Please wait about an hour and try again.', mail: 'We could not send the email. Try again soon or contact us.',
    missing: 'Please fill in the required fields.', consent: 'Please tick the agreement box to continue.', phone: 'Please enter a valid phone number (e.g. +959...).',
    net: 'Connection problem. Please try again.', bot: 'The security check failed. Please reload the page.',
    hello: (n) => `Hello ${n}`, signout: 'Sign out', journey: 'Your study journey', step: (a, b) => `Step ${a} of ${b}`,
    now: 'Where you are now', next: 'Your next step', intake: 'Nearest intake closing', more: 'Other upcoming intakes',
    days: (d) => (d === 0 ? 'closes today' : d === 1 ? '1 day left' : `${d} days left`), paused: 'Paused for Myanmar nationals (reported)',
    docs: 'Document checklist', ready: (a, b) => `${a} of ${b} ready`, later: 'Needed later',
    howsend: 'Send documents to your counsellor or bring them to our Thaketa office. You may need to show the originals.',
    updates: 'Messages and updates', emails: 'Emails we sent you', noemails: 'No emails yet.', noupdates: 'No updates yet.',
    ask: 'Ask your counsellor', askph: 'Write your question…', send: 'Send', asked: 'Question sent. Your counsellor will reply.',
    you: 'You asked', counsellor: 'Counsellor', stagechg: (s) => `Status changed: ${s}`, registered: 'You created your student page',
    settings: 'Your details and notifications', save: 'Save', saved: 'Saved.',
    f_phone: 'Phone / Viber', f_lang: 'Language', f_dest: 'Destination', f_level: 'Study level', f_start: 'Start date',
    f_sms: 'Also send a short SMS alert when my status changes', f_mk: 'Send me news about scholarships and new intakes',
    smsnote: 'SMS alerts are starting soon.', notsure: 'Not sure yet', status: 'Status',
    sent_ok: 'sent', sent_fail: 'not delivered', sent_skip: 'not sent yet',
  };
  const DESTS = [['united-kingdom', 'United Kingdom', 'ယူကေ'], ['germany', 'Germany', 'ဂျာမနီ'], ['hungary', 'Hungary', 'ဟန်ဂေရီ'], ['thailand', 'Thailand', 'ထိုင်း'],
    ['singapore', 'Singapore', 'စင်ကာပူ'], ['vietnam', 'Vietnam', 'ဗီယက်နမ်'], ['new-zealand', 'New Zealand', 'နယူးဇီလန်'], ['malaysia', 'Malaysia', 'မလေးရှား'], ['canada', 'Canada', 'ကနေဒါ']];
  const MYD = (s) => (MY ? String(s).replace(/[0-9]/g, (d) => '၀၁၂၃၄၅၆၇၈၉'[d]) : String(s));
  const $ = (s, r = document) => r.querySelector(s);
  let email = '', turnstileKey = null, data = null;

  function h(tag, attrs, ...kids) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v == null || v === false) continue;
      if (k === 'class') e.className = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v === true ? '' : v);
    }
    for (const c of kids.flat()) if (c != null && c !== false) e.append(c.nodeType ? c : document.createTextNode(String(c)));
    return e;
  }

  async function api(path, opts = {}) {
    const r = await fetch('/api/portal/' + path, { method: opts.body ? 'POST' : 'GET', credentials: 'same-origin',
      headers: opts.body ? { 'Content-Type': 'application/json' } : {}, body: opts.body ? JSON.stringify(opts.body) : undefined });
    let j = {}; try { j = await r.json(); } catch (e) { /* empty */ }
    j.status = r.status; return j;
  }

  function show(id) {
    for (const x of ['p-loading', 'p-signin', 'p-register', 'p-closed', 'p-dash']) { const el = document.getElementById(x); if (el) el.hidden = x !== id; }
    window.scrollTo(0, 0);
  }

  function say(section, text, bad) {
    const p = $('.pstatus', section); p.textContent = text || ''; p.classList.toggle('bad', !!bad);
  }

  function errText(j) {
    return ({ code: T.wrong, too_many: T.many, mail: T.mail, missing: T.missing, consent: T.consent, phone: T.phone, bot_check: T.bot, email: T.missing })[j.error] || T.net;
  }

  function addTurnstile(section) {
    const box = $('.ts', section);
    if (!turnstileKey || !box || box.dataset.done) return;
    box.dataset.done = '1';
    box.append(h('div', { class: 'cf-turnstile', 'data-sitekey': turnstileKey }));
    if (!document.getElementById('ts-js')) document.head.append(h('script', { id: 'ts-js', src: 'https://challenges.cloudflare.com/turnstile/v0/api.js', async: true, defer: true }));
  }

  function tsToken(form) {
    const i = form.querySelector('[name="cf-turnstile-response"]'); return i ? i.value : undefined;
  }

  // ---------------------------------------------------------------- sign in / register
  function codeStep(section) {
    $('#f-email').hidden = true; $('#f-code').hidden = false; $('#f-code input').focus();
    say(section, T.sent);
  }

  $('#f-email').addEventListener('submit', async (e) => {
    e.preventDefault(); const sec = $('#p-signin');
    email = e.target.email.value.trim();
    const j = await api('send-code', { body: { email, turnstile: tsToken(e.target) } }).catch(() => ({ error: 'net' }));
    if (j.ok) { codeStep(sec); if (j.dev_code) $('#f-code input').value = j.dev_code; } else say(sec, errText(j), true);
  });

  $('#f-code').addEventListener('submit', async (e) => {
    e.preventDefault(); const sec = $('#p-signin');
    const j = await api('verify', { body: { email, code: e.target.code.value.trim() } }).catch(() => ({ error: 'net' }));
    if (j.ok) { e.target.reset(); await loadDash(); } else say(sec, errText(j), true);
  });

  $('#b-back').addEventListener('click', () => { $('#f-email').hidden = false; $('#f-code').hidden = true; say($('#p-signin'), ''); });
  $('#b-to-register').addEventListener('click', () => { show('p-register'); addTurnstile($('#p-register')); });
  $('#b-to-signin').addEventListener('click', () => { show('p-signin'); addTurnstile($('#p-signin')); });

  $('#f-register').addEventListener('submit', async (e) => {
    e.preventDefault(); const f = e.target, sec = $('#p-register');
    if (!f.consent.checked) { say(sec, T.consent, true); return; }
    const body = { name: f.name.value, email: f.email.value.trim(), phone: f.phone.value, lang: f.lang.value, destination: f.destination.value,
      level: f.level.value, start: f.start.value, consent: true, sms: f.sms.checked, marketing: f.marketing.checked, website: f.website.value,
      turnstile: tsToken(f), source: new URLSearchParams(location.search).get('from') || 'portal' };
    const j = await api('register', { body }).catch(() => ({ error: 'net' }));
    if (!j.ok) { say(sec, errText(j), true); return; }
    email = body.email; show('p-signin'); codeStep($('#p-signin'));
    if (j.dev_code) $('#f-code input').value = j.dev_code;
  });

  // ---------------------------------------------------------------- dashboard
  function card(title, ...kids) { return h('section', { class: 'pcard' }, h('h2', {}, title), ...kids); }

  function fmtDate(sec) {
    const d = new Date(sec * 1000);
    return MYD(d.toLocaleDateString(MY ? 'en-GB' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric' }));
  }

  function stageTitle(n) { const s = data.stages.find((x) => x.n === n); return s ? s[L] : ''; }

  function render() {
    const d = data, root = $('#p-dash'); root.textContent = '';
    const p = d.profile;
    root.append(h('div', { class: 'phello' }, h('h2', {}, T.hello(p.name)),
      h('button', { class: 'linkish', type: 'button', onclick: async () => { await api('logout', { body: {} }); show('p-signin'); } }, T.signout)));

    // journey bar
    const steps = h('ol', { class: 'steps' }, d.stages.map((s) => h('li', { class: s.n < d.stage ? 'done' : s.n === d.stage ? 'cur' : '', 'aria-current': s.n === d.stage ? 'step' : null },
      h('span', { class: 'dot' }, MYD(s.n)), h('span', { class: 'lbl' }, s[L]))));
    root.append(card(T.journey, h('p', { class: 'muted' }, T.step(MYD(d.stage), MYD(d.stages.length))), steps));

    // now / next / intake
    const intake = d.intakes[0];
    const row = h('div', { class: 'pgrid' },
      h('section', { class: 'pcard now' }, h('h2', {}, T.now), h('p', { class: 'big' }, d.now[L].title), h('p', {}, d.now[L].meaning)),
      h('section', { class: 'pcard next' }, h('h2', {}, T.next), h('p', { class: 'big' }, d.now[L].next)),
      intake ? h('section', { class: 'pcard intake' }, h('h2', {}, T.intake),
        h('p', { class: 'big' }, `${intake['dest_' + L]}: ${intake[L]}`),
        intake.paused ? h('p', { class: 'warn' }, T.paused) : h('p', {}, `${intake['kind_' + L]}: `, h('strong', {}, MYD(intake.deadline)), ` (${MYD(T.days(intake.days))})`),
        h('p', { class: 'muted' }, intake['note_' + L]),
        d.intakes.length > 1 ? h('details', {}, h('summary', {}, T.more), h('ul', {}, d.intakes.slice(1).map((i) =>
          h('li', {}, `${i['dest_' + L]}: ${i[L]} — ${i.paused ? T.paused : `${i['kind_' + L]} ${MYD(i.deadline)} (${MYD(T.days(i.days))})`}`)))) : null) : null);
    root.append(row);

    // checklist
    const now = d.checklist.filter((i) => i.needed), later = d.checklist.filter((i) => !i.needed);
    const pct = d.count.total ? Math.round(100 * d.count.ready / d.count.total) : 0;
    const item = (i) => h('li', { class: 'st-' + i.status }, h('span', { class: 'badge' }, i['status_' + L]), h('span', {}, i[L]), i.note ? h('small', {}, i.note) : null);
    root.append(card(T.docs, h('p', { class: 'big' }, MYD(T.ready(d.count.ready, d.count.total))),
      h('div', { class: 'bar', role: 'progressbar', 'aria-valuemin': '0', 'aria-valuemax': '100', 'aria-valuenow': String(pct) }, h('span', { style: `width:${pct}%` })),
      h('ul', { class: 'check' }, now.map(item)),
      later.length ? h('details', {}, h('summary', {}, T.later), h('ul', { class: 'check later' }, later.map(item))) : null,
      h('p', { class: 'muted' }, T.howsend)));

    // timeline
    const evs = d.events.map((e) => {
      let who = '', text = e.body;
      if (e.kind === 'stage') { who = T.counsellor; text = T.stagechg(stageTitle(e.to_stage)) + (e.body ? `\n${e.body}` : ''); }
      else if (e.kind === 'message') who = T.counsellor;
      else if (e.kind === 'question') who = T.you;
      else if (e.kind === 'checklist') who = T.counsellor;
      else if (e.kind === 'system') { text = e.body === 'registered' ? T.registered : e.body; }
      return h('li', { class: 'ev ev-' + e.kind }, h('small', {}, fmtDate(e.created_at) + (who ? ' · ' + who : '')), h('p', {}, text));
    });
    const ask = h('form', { class: 'pform ask', onsubmit: async (ev) => {
      ev.preventDefault(); const ta = ev.target.text; if (!ta.value.trim()) return;
      const j = await api('question', { body: { text: ta.value } }).catch(() => ({ error: 'net' }));
      const st = ev.target.querySelector('.pstatus');
      if (j.ok) { ta.value = ''; st.textContent = T.asked; data.events = j.events; data.emails = j.emails; setTimeout(render, 900); } else st.textContent = errText(j);
    } }, h('label', {}, T.ask, h('textarea', { name: 'text', rows: '3', maxlength: '1500', placeholder: T.askph })), h('button', { class: 'btn', type: 'submit' }, T.send), h('p', { class: 'pstatus', role: 'status' }));
    root.append(card(T.updates, ask, evs.length ? h('ul', { class: 'timeline' }, evs) : h('p', { class: 'muted' }, T.noupdates)));

    // email record
    const st = { sent: T.sent_ok, failed: T.sent_fail, skipped: T.sent_skip };
    root.append(card(T.emails, d.emails.length ? h('ul', { class: 'mails' }, d.emails.map((m) => h('li', {}, h('small', {}, fmtDate(m.at)), ' ', m.subject, ' ', h('em', {}, `(${st[m.status] || m.status})`))))
      : h('p', { class: 'muted' }, T.noemails)));

    // settings
    const sel = (name, opts, val) => h('select', { name }, opts.map(([v, en, my]) => { const o = h('option', { value: v }, MY ? my : en); if (v === val) o.selected = true; return o; }));
    const form = h('form', { class: 'pform grid', onsubmit: async (ev) => {
      ev.preventDefault(); const f = ev.target, out = f.querySelector('.pstatus');
      const j = await api('profile', { body: { phone: f.phone.value, lang: f.lang.value, destination: f.destination.value, level: f.level.value, start: f.start.value, sms: f.sms.checked, marketing: f.marketing.checked } }).catch(() => ({ error: 'net' }));
      if (j.ok) { const reload = j.profile.lang !== L; Object.assign(data, j); out.textContent = T.saved;
        if (reload) location.href = j.profile.lang === 'my' ? '/my/portal/' : '/portal/'; else setTimeout(render, 700); } else out.textContent = errText(j);
    } },
    h('label', {}, T.f_phone, h('input', { name: 'phone', type: 'tel', value: p.phone || '' })),
    h('label', {}, T.f_lang, sel('lang', [['my', 'မြန်မာ', 'မြန်မာ'], ['en', 'English', 'English']], p.lang)),
    h('label', {}, T.f_dest, sel('destination', [['', T.notsure, T.notsure], ...DESTS], p.destination || '')),
    h('label', {}, T.f_level, h('input', { name: 'level', value: p.level || '', maxlength: '40' })),
    h('label', {}, T.f_start, h('input', { name: 'start', value: p.start_term || '', maxlength: '40' })),
    h('label', { class: 'full check' }, h('input', { type: 'checkbox', name: 'sms', checked: p.sms_ok }), h('span', {}, T.f_sms, h('small', {}, ' ' + T.smsnote))),
    h('label', { class: 'full check' }, h('input', { type: 'checkbox', name: 'marketing', checked: p.marketing_ok }), h('span', {}, T.f_mk)),
    h('div', { class: 'full' }, h('button', { class: 'btn', type: 'submit' }, T.save), h('p', { class: 'pstatus', role: 'status' })));
    root.append(h('details', { class: 'pcard settings' }, h('summary', {}, T.settings), form));
  }

  async function loadDash() {
    const j = await api('me').catch(() => ({ status: 0 }));
    if (j.ok) { data = j; render(); show('p-dash'); return; }
    show('p-signin'); addTurnstile($('#p-signin'));
  }

  (async function start() {
    const c = await api('config').catch(() => ({}));
    if (!c.ready) { show('p-closed'); return; }
    turnstileKey = c.turnstile;
    if (location.hash === '#register') { show('p-register'); addTurnstile($('#p-register')); return; }
    await loadDash();
  })();
})();
