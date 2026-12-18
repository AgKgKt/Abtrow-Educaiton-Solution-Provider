// Staff API for the student portal. Only addresses in STAFF_EMAILS can sign in (emailed 6-digit code, 12-hour session).
//   POST /api/staff/send-code, /api/staff/verify, /api/staff/logout
//   GET  /api/staff/me
//   GET  /api/staff/students?q=&stage=
//   POST /api/staff/students                  add a student by hand (walk-in, phone enquiry)
//   GET  /api/staff/students/:id
//   POST /api/staff/students/:id/stage        { stage, note, notify, sms }
//   POST /api/staff/students/:id/checklist    { items: [{code, status, note}], message, notify }
//   POST /api/staff/students/:id/message      { text, sms }
//   POST /api/staff/students/:id/details      { counsellor, notes_internal, phone, destination, level, start, lang }
// Every change is written to events (the student's timeline) and audit_log, and emails the student unless notify is false.
import {
  json, clean, cleanEmail, cleanPhone, sameOrigin, ready, audit, issueCode, checkCode, startSession, endCookie, sessionEmail, endSession,
  staffList, loadStudent, emailSummary, studentView, smsAlert, newId, now, esc, STAGES, CHECKLIST, ITEM_STATUS, DESTINATIONS, WORDS, stageInfo,
} from '../_portal.js';

async function body(request) {
  try { return await request.json(); } catch { return null; }
}

async function detail(env, id) {
  const st = await loadStudent(env, 'id', id);
  if (!st) return null;
  const events = (await env.DB.prepare('SELECT id, kind, from_stage, to_stage, body, by_email, created_at FROM events WHERE student_id = ? ORDER BY created_at DESC, id DESC LIMIT 100').bind(id).all()).results || [];
  const notes = (await env.DB.prepare('SELECT channel, to_addr, kind, subject, status, error, at FROM notifications WHERE student_id = ? ORDER BY at DESC, id DESC LIMIT 60').bind(id).all()).results || [];
  const s = st.s;
  return { ok: true, id: s.id, student: { ...studentView(s, st.rows), id: s.id, created_at: s.created_at, last_login_at: s.last_login_at,
    notes_internal: s.notes_internal || '', consent_at: s.consent_at, consent_source: s.consent_source, source: s.source },
  events, notifications: notes, catalogue: { stages: STAGES.map((x) => ({ n: x.n, title: x.en.title })), statuses: Object.keys(ITEM_STATUS) } };
}

export async function onRequest(context) {
  const { request, env, params, waitUntil } = context;
  const parts = params.route || [];
  const route = parts.join('/');
  const method = request.method;
  if (!ready(env)) return json({ ok: false, error: 'not_ready' }, 503);
  if (method === 'POST' && !sameOrigin(request)) return json({ ok: false, error: 'forbidden' }, 403);

  if (route === 'send-code' && method === 'POST') {
    const d = await body(request); const email = cleanEmail(d && d.email);
    if (!email) return json({ ok: false, error: 'email' }, 400);
    if (!staffList(env).includes(email)) { await audit(env, email, 'staff_denied', '', '', request); return json({ ok: true, sent: true }); }
    const res = await issueCode(env, email, 'staff', 'en', request, 'ABTROW staff');
    if (res === 'limited') return json({ ok: false, error: 'too_many' }, 429);
    if (res === 'mail_failed') return json({ ok: false, error: 'mail' }, 502);
    return json({ ok: true, sent: true, ...(env.PORTAL_DEV === '1' ? { dev_code: env.__lastCode } : {}) });
  }
  if (route === 'verify' && method === 'POST') {
    const d = await body(request); const email = cleanEmail(d && d.email);
    if (!email || !staffList(env).includes(email) || !(await checkCode(env, email, 'staff', d.code))) {
      await audit(env, email, 'staff_login_failed', '', '', request); return json({ ok: false, error: 'code' }, 400);
    }
    const cookie = await startSession(env, email, 'staff');
    await audit(env, email, 'staff_login', '', '', request);
    return json({ ok: true }, 200, { 'Set-Cookie': cookie });
  }

  const sess = await sessionEmail(env, request, 'staff');
  // a staff member removed from STAFF_EMAILS loses access at once, even with a live session
  if (!sess || !staffList(env).includes(sess.email)) return json({ ok: false, error: 'signed_out' }, 401);
  const me = sess.email;

  if (route === 'me' && method === 'GET') return json({ ok: true, email: me, email_ready: !!(env.RESEND_API_KEY && env.EMAIL_FROM), sms_ready: !!env.SMS_PROVIDER });
  if (route === 'logout' && method === 'POST') { await endSession(env, sess.id); return json({ ok: true }, 200, { 'Set-Cookie': endCookie('staff') }); }

  if (route === 'students' && method === 'GET') {
    const u = new URL(request.url);
    const q = clean(u.searchParams.get('q'), 80).toLowerCase(), stage = parseInt(u.searchParams.get('stage') || '0', 10);
    let sql = 'SELECT id, name, email, phone, destination, stage, stage_updated_at, counsellor, created_at, last_login_at FROM students';
    const where = [], args = [];
    if (q) { where.push('(lower(name) LIKE ? OR lower(email) LIKE ? OR phone LIKE ?)'); args.push(`%${q}%`, `%${q}%`, `%${q.replace(/[^\d+]/g, '') || q}%`); }
    if (stage >= 1 && stage <= STAGES.length) { where.push('stage = ?'); args.push(stage); }
    if (where.length) sql += ' WHERE ' + where.join(' AND ');
    sql += ' ORDER BY COALESCE(stage_updated_at, created_at) DESC LIMIT 300';
    const rows = (await env.DB.prepare(sql).bind(...args).all()).results || [];
    const open = (await env.DB.prepare("SELECT student_id, COUNT(*) AS n FROM events WHERE kind = 'question' AND created_at > ? GROUP BY student_id").bind(now() - 14 * 86400).all()).results || [];
    const qn = Object.fromEntries(open.map((r) => [r.student_id, r.n]));
    return json({ ok: true, students: rows.map((r) => ({ ...r, stage_title: stageInfo(r.stage).en.title, dest: r.destination ? DESTINATIONS[r.destination].en : '', questions: qn[r.id] || 0 })),
      stages: STAGES.map((x) => ({ n: x.n, title: x.en.title })) });
  }

  if (route === 'students' && method === 'POST') {
    const d = await body(request); if (!d) return json({ ok: false, error: 'bad_request' }, 400);
    const email = cleanEmail(d.email), name = clean(d.name, 80), phone = cleanPhone(d.phone);
    if (!email || !name) return json({ ok: false, error: 'missing' }, 400);
    if (d.consent !== true) return json({ ok: false, error: 'consent' }, 400);
    if (await env.DB.prepare('SELECT id FROM students WHERE email = ?').bind(email).first()) return json({ ok: false, error: 'exists' }, 409);
    const id = newId(), t = now(), dest = DESTINATIONS[clean(d.destination, 30)] ? clean(d.destination, 30) : '';
    await env.DB.prepare(`INSERT INTO students (id, email, name, phone, lang, destination, level, start_term, stage, stage_updated_at, counsellor, email_ok, sms_ok, marketing_ok, consent_at, consent_source, source, created_at)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?, 1, ?, 0, ?, 'staff_entry', ?, ?)`)
      .bind(id, email, name, phone, d.lang === 'en' ? 'en' : 'my', dest, clean(d.level, 40), clean(d.start, 40), t, me, d.sms === true && phone ? 1 : 0, t, clean(d.source, 40) || 'office', t).run();
    await env.DB.prepare("INSERT INTO events (student_id, kind, to_stage, body, by_email, created_at) VALUES (?, 'system', 1, 'registered', ?, ?)").bind(id, me, t).run();
    await audit(env, me, 'student_add', id, `consent recorded by staff; sms=${d.sms === true}`, request);
    const st = await loadStudent(env, 'id', id);
    if (d.notify !== false) waitUntil(emailSummary(env, st.s, st.rows, 'welcome'));
    return json(await detail(env, id));
  }

  const m = route.match(/^students\/(st_[a-f0-9]{18})(?:\/(stage|checklist|message|details))?$/);
  if (!m) return json({ ok: false, error: 'not_found' }, 404);
  const id = m[1], action = m[2];
  if (!action && method === 'GET') {
    const out = await detail(env, id); return out ? json(out) : json({ ok: false, error: 'not_found' }, 404);
  }
  if (method !== 'POST') return json({ ok: false, error: 'not_found' }, 404);
  const st = await loadStudent(env, 'id', id);
  if (!st) return json({ ok: false, error: 'not_found' }, 404);
  const d = await body(request); if (!d) return json({ ok: false, error: 'bad_request' }, 400);
  const s = st.s, L = s.lang === 'en' ? 'en' : 'my', w = WORDS[L], t = now();

  if (action === 'stage') {
    const to = parseInt(d.stage, 10), note = clean(d.note, 2000);
    if (!(to >= 1 && to <= STAGES.length)) return json({ ok: false, error: 'stage' }, 400);
    if (to === s.stage && !note) return json({ ok: false, error: 'same' }, 400);
    await env.DB.prepare('UPDATE students SET stage = ?, stage_updated_at = ? WHERE id = ?').bind(to, t, id).run();
    const ev = await env.DB.prepare("INSERT INTO events (student_id, kind, from_stage, to_stage, body, by_email, created_at) VALUES (?, 'stage', ?, ?, ?, ?, ?)").bind(id, s.stage, to, note, me, t).run();
    const eventId = ev.meta && ev.meta.last_row_id;
    await audit(env, me, 'stage', id, `${s.stage}->${to}`, request);
    const fresh = await loadStudent(env, 'id', id);
    const title = stageInfo(to)[L].title;
    if (d.notify !== false) {
      const extra = note ? `<p style="margin:0 0 4px;font-weight:700">${esc(w.counsellor_says)}</p><p style="white-space:pre-wrap;margin:0 0 6px;padding:10px 12px;background:#eef3fb;border-radius:8px">${esc(note)}</p>` : '';
      waitUntil(emailSummary(env, fresh.s, fresh.rows, 'stage', extra, note ? `${w.counsellor_says}\n${note}` : '', eventId, w.stage_subject(title)));
    }
    if (d.sms === true) await smsAlert(env, fresh.s, `ABTROW: ${title}. ${L === 'my' ? 'အသေးစိတ်ကို အီးမေးလ်တွင် ကြည့်ပါ။' : 'Details in your email.'}`, eventId);
    return json(await detail(env, id));
  }

  if (action === 'checklist') {
    const items = Array.isArray(d.items) ? d.items.slice(0, 40) : [];
    const known = new Set(CHECKLIST.map((c) => c.code));
    const changed = [];
    for (const it of items) {
      const code = clean(it.code, 40), status = clean(it.status, 20), note = clean(it.note, 300);
      if (!known.has(code) || !ITEM_STATUS[status]) continue;
      await env.DB.prepare(`INSERT INTO checklist (student_id, code, status, note, updated_at, updated_by) VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(student_id, code) DO UPDATE SET status = excluded.status, note = excluded.note, updated_at = excluded.updated_at, updated_by = excluded.updated_by`)
        .bind(id, code, status, note, t, me).run();
      const c = CHECKLIST.find((x) => x.code === code);
      changed.push(`${c[L]}: ${ITEM_STATUS[status][L]}${note ? ` (${note})` : ''}`);
    }
    if (!changed.length) return json({ ok: false, error: 'nothing' }, 400);
    const msg = clean(d.message, 2000);
    const ev = await env.DB.prepare("INSERT INTO events (student_id, kind, body, by_email, created_at) VALUES (?, 'checklist', ?, ?, ?)").bind(id, changed.join('\n') + (msg ? `\n\n${msg}` : ''), me, t).run();
    await audit(env, me, 'checklist', id, changed.join('; '), request);
    if (d.notify !== false) {
      const fresh = await loadStudent(env, 'id', id);
      const extra = `<ul style="margin:0 0 6px 18px;padding:0">${changed.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>`
        + (msg ? `<p style="white-space:pre-wrap;margin:6px 0;padding:10px 12px;background:#eef3fb;border-radius:8px">${esc(msg)}</p>` : '');
      waitUntil(emailSummary(env, fresh.s, fresh.rows, 'checklist', extra, changed.join('\n') + (msg ? `\n\n${msg}` : ''), ev.meta && ev.meta.last_row_id, w.checklist_subject));
    }
    return json(await detail(env, id));
  }

  if (action === 'message') {
    const text = clean(d.text, 3000);
    if (!text) return json({ ok: false, error: 'missing' }, 400);
    const ev = await env.DB.prepare("INSERT INTO events (student_id, kind, body, by_email, created_at) VALUES (?, 'message', ?, ?, ?)").bind(id, text, me, t).run();
    const eventId = ev.meta && ev.meta.last_row_id;
    await audit(env, me, 'message', id, text.slice(0, 120), request);
    const extra = `<p style="margin:0 0 4px;font-weight:700">${esc(w.counsellor_says)}</p><p style="white-space:pre-wrap;margin:0 0 6px;padding:10px 12px;background:#eef3fb;border-radius:8px">${esc(text)}</p>`;
    waitUntil(emailSummary(env, s, st.rows, 'message', extra, `${w.counsellor_says}\n${text}`, eventId, w.message_subject));
    if (d.sms === true) await smsAlert(env, s, L === 'my' ? 'ABTROW: အတိုင်ပင်ခံထံမှ စာအသစ် ရှိပါတယ်။ အီးမေးလ်ကို စစ်ပါ။' : 'ABTROW: you have a new message from your counsellor. Please check your email.', eventId);
    return json(await detail(env, id));
  }

  if (action === 'details') {
    const phone = d.phone === undefined ? s.phone : cleanPhone(d.phone);
    if (d.phone && !phone) return json({ ok: false, error: 'phone' }, 400);
    const dest = d.destination === undefined ? s.destination : (DESTINATIONS[clean(d.destination, 30)] ? clean(d.destination, 30) : '');
    await env.DB.prepare('UPDATE students SET counsellor = ?, notes_internal = ?, phone = ?, destination = ?, level = ?, start_term = ?, lang = ?, sms_ok = ? WHERE id = ?')
      .bind(d.counsellor === undefined ? s.counsellor : clean(d.counsellor, 80), d.notes_internal === undefined ? s.notes_internal : clean(d.notes_internal, 4000),
        phone, dest, d.level === undefined ? s.level : clean(d.level, 40), d.start === undefined ? s.start_term : clean(d.start, 40),
        d.lang === undefined ? s.lang : (d.lang === 'en' ? 'en' : 'my'), phone ? s.sms_ok : 0, id).run();
    await audit(env, me, 'details', id, '', request);
    return json(await detail(env, id));
  }
  return json({ ok: false, error: 'not_found' }, 404);
}
