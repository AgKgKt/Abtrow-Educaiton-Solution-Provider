// ABTROW staff page: student list, one student's record, change stage, tick documents, send a message.
(function () {
  const $ = (s, r = document) => r.querySelector(s);
  const DESTS = [['', 'Not chosen'], ['united-kingdom', 'United Kingdom'], ['germany', 'Germany'], ['hungary', 'Hungary'], ['thailand', 'Thailand'], ['singapore', 'Singapore'],
    ['vietnam', 'Vietnam'], ['new-zealand', 'New Zealand'], ['malaysia', 'Malaysia'], ['canada', 'Canada']];
  const STATUS = [['missing', 'Not yet'], ['received', 'Received'], ['verified', 'Checked'], ['fix', 'Needs fixing']];
  let staffEmail = '', me = {}, stages = [];

  function h(tag, attrs, ...kids) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v == null || v === false) continue;
      if (k === 'class') e.className = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v === true ? '' : v);
    }
    for (const c of kids.flat()) if (c != null && c !== false) e.append(c.nodeType ? c : document.createTextNode(String(c)));
    return e;
  }
  async function api(path, body) {
    const r = await fetch('/api/staff/' + path, { method: body ? 'POST' : 'GET', credentials: 'same-origin',
      headers: body ? { 'Content-Type': 'application/json' } : {}, body: body ? JSON.stringify(body) : undefined });
    let j = {}; try { j = await r.json(); } catch (e) { /* empty */ }
    j.status = r.status;
    if (r.status === 401) signin();
    return j;
  }
  const ERR = { code: 'Wrong or expired code.', too_many: 'Too many tries; wait an hour.', mail: 'Email could not be sent.', missing: 'Fill in the required fields.',
    consent: 'Tick that the student agreed to email updates.', exists: 'A student with this email already exists.', phone: 'Phone number is not valid.',
    same: 'Choose a different stage or add a note.', nothing: 'No document changes to save.', not_ready: 'The portal database is not set up yet.' };
  const errText = (j) => ERR[j.error] || 'Something went wrong. Try again.';
  const date = (s) => (s ? new Date(s * 1000).toLocaleString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }) : '-');
  const sel = (name, opts, val) => h('select', { name }, opts.map(([v, t]) => { const o = h('option', { value: v }, t); if (String(v) === String(val)) o.selected = true; return o; }));

  function show(which) {
    $('#s-loading').hidden = true; $('#s-signin').hidden = which !== 'signin'; $('#s-app').hidden = which !== 'app';
  }
  function signin() { show('signin'); }

  $('#s-email').addEventListener('submit', async (e) => {
    e.preventDefault(); staffEmail = e.target.email.value.trim();
    const j = await api('send-code', { email: staffEmail });
    const st = $('#s-signin .pstatus');
    if (j.ok) { $('#s-email').hidden = true; $('#s-code').hidden = false; st.textContent = 'If this address is on the staff list, a code is on its way.'; if (j.dev_code) $('#s-code input').value = j.dev_code; }
    else st.textContent = errText(j);
  });
  $('#s-code').addEventListener('submit', async (e) => {
    e.preventDefault();
    const j = await api('verify', { email: staffEmail, code: e.target.code.value.trim() });
    if (j.ok) start(); else $('#s-signin .pstatus').textContent = errText(j);
  });

  // ---------------------------------------------------------------- list
  async function list() {
    const app = $('#s-app'); app.textContent = '';
    const q = h('input', { name: 'q', placeholder: 'Name, email or phone' });
    const stageSel = sel('stage', [['0', 'All stages'], ...stages.map((s) => [s.n, `${s.n}. ${s.title}`])], '0');
    const tbody = h('tbody');
    async function load() {
      const j = await api(`students?q=${encodeURIComponent(q.value)}&stage=${stageSel.value}`);
      if (!j.ok) return;
      tbody.textContent = '';
      if (!j.students.length) tbody.append(h('tr', {}, h('td', { colspan: '5' }, 'No students found.')));
      for (const s of j.students) {
        tbody.append(h('tr', { onclick: () => { location.hash = s.id; } },
          h('td', {}, h('strong', {}, s.name), h('br'), h('small', {}, s.email)),
          h('td', {}, `${s.stage}. ${s.stage_title}`, s.questions ? h('div', { class: 'warn' }, `${s.questions} question(s)`) : null),
          h('td', { class: 'hide-s' }, s.dest || '-'), h('td', { class: 'hide-s' }, s.phone || '-'), h('td', { class: 'hide-s' }, date(s.stage_updated_at || s.created_at))));
      }
    }
    q.addEventListener('input', () => { clearTimeout(q.t); q.t = setTimeout(load, 250); });
    stageSel.addEventListener('change', load);
    app.append(h('div', { class: 'phello' }, h('h2', {}, 'Students'), h('span', {}, `${me.email} · `, h('button', { class: 'linkish', type: 'button', onclick: async () => { await api('logout', {}); signin(); } }, 'Sign out'))));
    if (!me.email_ready) app.append(h('p', { class: 'warn' }, 'Email sending is not set up yet: changes are saved but students are not emailed.'));
    app.append(h('div', { class: 'sbar pform' }, h('label', {}, 'Search', q), h('label', {}, 'Stage', stageSel),
      h('button', { class: 'btn', type: 'button', onclick: addForm }, 'Add a student')));
    app.append(h('div', { class: 'pcard', style: 'padding:0;overflow:auto' }, h('table', { class: 'stable' },
      h('thead', {}, h('tr', {}, h('th', {}, 'Student'), h('th', {}, 'Stage'), h('th', { class: 'hide-s' }, 'Destination'), h('th', { class: 'hide-s' }, 'Phone'), h('th', { class: 'hide-s' }, 'Last change'))), tbody)));
    await load();
  }

  function addForm() {
    const app = $('#s-app'); app.textContent = '';
    const out = h('p', { class: 'pstatus', role: 'status' });
    const f = h('form', { class: 'pform grid', onsubmit: async (e) => {
      e.preventDefault();
      const j = await api('students', { name: f.name.value, email: f.email.value.trim(), phone: f.phone.value, lang: f.lang.value, destination: f.destination.value,
        level: f.level.value, start: f.start.value, consent: f.consent.checked, sms: f.sms.checked, notify: f.notify.checked });
      if (j.ok) location.hash = j.id; else { out.textContent = errText(j); out.classList.add('bad'); }
    } },
    h('label', {}, 'Full name', h('input', { name: 'name', required: true, maxlength: '80' })),
    h('label', {}, 'Email', h('input', { name: 'email', type: 'email', required: true })),
    h('label', {}, 'Phone / Viber', h('input', { name: 'phone', type: 'tel' })),
    h('label', {}, 'Language', sel('lang', [['my', 'Myanmar'], ['en', 'English']], 'my')),
    h('label', {}, 'Destination', sel('destination', DESTS, '')),
    h('label', {}, 'Level', h('input', { name: 'level', maxlength: '40' })),
    h('label', {}, 'Start', h('input', { name: 'start', maxlength: '40' })),
    h('label', { class: 'full check' }, h('input', { type: 'checkbox', name: 'consent' }), h('span', {}, 'The student agreed that ABTROW keeps their details and emails them updates about their application.')),
    h('label', { class: 'full check' }, h('input', { type: 'checkbox', name: 'sms' }), h('span', {}, 'The student agreed to SMS alerts.')),
    h('label', { class: 'full check' }, h('input', { type: 'checkbox', name: 'notify', checked: true }), h('span', {}, 'Email them a welcome with their next step.')),
    h('div', { class: 'full' }, h('button', { class: 'btn', type: 'submit' }, 'Add student'), ' ', h('button', { class: 'linkish', type: 'button', onclick: () => { location.hash = ''; list(); } }, 'Back'), out));
    app.append(h('section', { class: 'pcard' }, h('h2', {}, 'Add a student'), f));
  }

  // ---------------------------------------------------------------- one student
  async function student(id) {
    const j = await api('students/' + encodeURIComponent(id));
    if (!j.ok) { location.hash = ''; return list(); }
    render(j);
  }

  function render(j) {
    const app = $('#s-app'); app.textContent = '';
    const s = j.student, p = s.profile;
    const status = (el, r) => { el.textContent = r.ok ? 'Saved' + (me.email_ready ? ' and emailed to the student.' : ' (email not set up).') : errText(r); el.classList.toggle('bad', !r.ok); };
    const after = async (r, el) => { if (r.ok) { render(r); const x = $('#s-app .pstatus.flash'); if (x) status(x, r); } else status(el, r); };
    app.append(h('p', {}, h('button', { class: 'linkish', type: 'button', onclick: () => { location.hash = ''; list(); } }, '← All students')));
    app.append(h('div', { class: 'phello' }, h('h2', {}, p.name), h('span', { class: 'muted' }, `${s.stage}. ${s.now.en.title}`)));
    app.append(h('p', { class: 'pstatus flash', role: 'status' }));

    // stage
    const stOut = h('p', { class: 'pstatus', role: 'status' });
    const stForm = h('form', { class: 'pform', onsubmit: async (e) => {
      e.preventDefault();
      after(await api(`students/${s.id}/stage`, { stage: stForm.stage.value, note: stForm.note.value, notify: stForm.notify.checked, sms: stForm.sms.checked }), stOut);
    } },
    h('label', {}, 'Stage', sel('stage', j.catalogue.stages.map((x) => [x.n, `${x.n}. ${x.title}`]), s.stage)),
    h('label', {}, 'Note to the student (optional, goes in the email)', h('textarea', { name: 'note', rows: '3', maxlength: '2000' })),
    h('label', { class: 'check' }, h('input', { type: 'checkbox', name: 'notify', checked: true }), h('span', {}, 'Email the student')),
    h('label', { class: 'check' }, h('input', { type: 'checkbox', name: 'sms', disabled: !p.sms_ok || null }), h('span', {}, p.sms_ok ? 'Also SMS alert (recorded; sending starts in phase 2)' : 'SMS: student has not agreed')),
    h('button', { class: 'btn', type: 'submit' }, 'Save stage'), stOut);

    // message
    const msgOut = h('p', { class: 'pstatus', role: 'status' });
    const msgForm = h('form', { class: 'pform', onsubmit: async (e) => {
      e.preventDefault(); if (!msgForm.text.value.trim()) return;
      after(await api(`students/${s.id}/message`, { text: msgForm.text.value, sms: msgForm.sms.checked }), msgOut);
    } },
    h('label', {}, 'Message to the student', h('textarea', { name: 'text', rows: '4', maxlength: '3000', placeholder: 'Type in Myanmar or English. It is emailed with their status and next step.' })),
    h('label', { class: 'check' }, h('input', { type: 'checkbox', name: 'sms', disabled: !p.sms_ok || null }), h('span', {}, p.sms_ok ? 'Also SMS alert (recorded; sending starts in phase 2)' : 'SMS: student has not agreed')),
    h('button', { class: 'btn', type: 'submit' }, 'Send message'), msgOut);

    // checklist
    const ckOut = h('p', { class: 'pstatus', role: 'status' });
    const rows = s.checklist.map((i) => h('div', { class: 'srow', 'data-code': i.code },
      h('span', {}, i.en, i.needed ? '' : h('small', { class: 'muted' }, ' (later)')),
      sel('st', STATUS, i.status), h('input', { name: 'note', value: i.note || '', placeholder: 'Note', maxlength: '300', style: 'max-width:160px' })));
    const ckForm = h('form', { class: 'pform', onsubmit: async (e) => {
      e.preventDefault();
      const items = [...ckForm.querySelectorAll('.srow')].map((r) => ({ code: r.dataset.code, status: r.querySelector('select').value, note: r.querySelector('input').value }))
        .filter((it) => { const o = s.checklist.find((x) => x.code === it.code); return o.status !== it.status || (o.note || '') !== it.note; });
      after(await api(`students/${s.id}/checklist`, { items, message: ckForm.message.value, notify: ckForm.notify.checked }), ckOut);
    } }, rows,
    h('label', {}, 'Message with this update (optional)', h('textarea', { name: 'message', rows: '2', maxlength: '2000' })),
    h('label', { class: 'check' }, h('input', { type: 'checkbox', name: 'notify', checked: true }), h('span', {}, 'Email the student')),
    h('button', { class: 'btn', type: 'submit' }, 'Save documents'), ckOut);

    // details
    const dOut = h('p', { class: 'pstatus', role: 'status' });
    const dForm = h('form', { class: 'pform', onsubmit: async (e) => {
      e.preventDefault();
      const r = await api(`students/${s.id}/details`, { counsellor: dForm.counsellor.value, notes_internal: dForm.notes.value, phone: dForm.phone.value,
        destination: dForm.destination.value, level: dForm.level.value, start: dForm.start.value, lang: dForm.lang.value });
      if (r.ok) { render(r); } else { dOut.textContent = errText(r); dOut.classList.add('bad'); }
    } },
    h('div', { class: 'kv' }, h('b', {}, 'Email'), h('span', {}, p.email), h('b', {}, 'Registered'), h('span', {}, `${date(s.created_at)} (${s.consent_source || s.source})`),
      h('b', {}, 'Last sign-in'), h('span', {}, date(s.last_login_at)), h('b', {}, 'SMS consent'), h('span', {}, p.sms_ok ? 'Yes' : 'No'),
      h('b', {}, 'News consent'), h('span', {}, p.marketing_ok ? 'Yes' : 'No')),
    h('label', {}, 'Counsellor', h('input', { name: 'counsellor', value: p.counsellor || '' })),
    h('label', {}, 'Phone / Viber', h('input', { name: 'phone', value: p.phone || '' })),
    h('label', {}, 'Destination', sel('destination', DESTS, p.destination || '')),
    h('label', {}, 'Level', h('input', { name: 'level', value: p.level || '' })),
    h('label', {}, 'Start', h('input', { name: 'start', value: p.start_term || '' })),
    h('label', {}, 'Email language', sel('lang', [['my', 'Myanmar'], ['en', 'English']], p.lang)),
    h('label', {}, 'Staff notes (never shown to the student)', h('textarea', { name: 'notes', rows: '3' }, s.notes_internal || '')),
    h('button', { class: 'btn', type: 'submit' }, 'Save details'), dOut);

    // timeline + email log
    const tl = h('ul', { class: 'timeline' }, j.events.map((e) => h('li', { class: 'ev ev-' + e.kind },
      h('small', {}, `${date(e.created_at)} · ${e.kind}${e.by_email ? ' · ' + e.by_email : ''}`),
      h('p', {}, e.kind === 'stage' ? `Stage ${e.from_stage || '-'} → ${e.to_stage}${e.body ? '\n' + e.body : ''}` : e.body))));
    const nl = h('ul', { class: 'mails' }, j.notifications.map((n) => h('li', {}, h('small', {}, date(n.at)), ` ${n.channel} · ${n.kind} · ${n.subject || n.to_addr} `,
      h('em', {}, `(${n.status}${n.error ? ': ' + n.error : ''})`))));
    const nextInfo = h('section', { class: 'pcard next' }, h('h2', {}, 'What the student sees now'),
      h('p', { class: 'big' }, s.now.en.title), h('p', {}, s.now.en.meaning), h('p', {}, h('strong', {}, 'Next: '), s.now.en.next),
      h('p', {}, `Documents ready: ${s.count.ready} of ${s.count.total}`),
      s.intakes[0] ? h('p', {}, h('strong', {}, 'Nearest intake: '), `${s.intakes[0].dest_en} ${s.intakes[0].en} — ${s.intakes[0].paused ? 'paused for Myanmar nationals (reported)' : `${s.intakes[0].deadline} (${s.intakes[0].days} days)`}`) : null);
    app.append(h('div', { class: 'scols' },
      h('div', {}, nextInfo, h('section', { class: 'pcard' }, h('h2', {}, 'Change stage'), stForm), h('section', { class: 'pcard' }, h('h2', {}, 'Send a message'), msgForm),
        h('section', { class: 'pcard' }, h('h2', {}, 'Details'), dForm)),
      h('div', {}, h('section', { class: 'pcard' }, h('h2', {}, `Documents (${s.count.ready} of ${s.count.total} ready)`), ckForm),
        h('section', { class: 'pcard' }, h('h2', {}, 'Timeline'), j.events.length ? tl : h('p', { class: 'muted' }, 'Nothing yet.')),
        h('section', { class: 'pcard' }, h('h2', {}, 'Emails and SMS'), j.notifications.length ? nl : h('p', { class: 'muted' }, 'Nothing sent yet.')))));
    window.scrollTo(0, 0);
  }

  function route() {
    const id = location.hash.slice(1);
    if (/^st_[a-f0-9]{18}$/.test(id)) student(id); else list();
  }

  async function start() {
    const j = await api('me');
    if (j.status === 503) { show('signin'); $('#s-signin .pstatus').textContent = ERR.not_ready; return; }
    if (!j.ok) return signin();
    me = j; show('app');
    const l = await api('students?q=&stage=0'); stages = l.stages || [];
    route();
  }
  window.addEventListener('hashchange', () => { if (!$('#s-app').hidden) route(); });
  start();
})();
