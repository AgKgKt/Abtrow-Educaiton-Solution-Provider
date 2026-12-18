// Student portal API.
//   GET  /api/portal/config          what the page needs to know (bot check key, whether the portal is set up)
//   POST /api/portal/register        create an account (with consent) and email a sign-in code
//   POST /api/portal/send-code       email a sign-in code to a registered address
//   POST /api/portal/verify          check the code, start a session, email a summary at most once a week
//   GET  /api/portal/me              status, next step, checklist, nearest intakes, timeline
//   POST /api/portal/profile         update phone, language, destination, level, start, SMS/marketing consent
//   POST /api/portal/question        send a question to the counsellor
//   POST /api/portal/logout
import {
  json, clean, cleanEmail, cleanPhone, sameOrigin, ready, audit, turnstileOk, issueCode, checkCode, startSession, endCookie,
  sessionEmail, endSession, loadStudent, emailSummary, studentView, newId, now, DESTINATIONS, SUMMARY_EVERY_DAYS, esc, mailFrame, sendEmail, siteUrl,
} from '../_portal.js';

async function body(request) {
  try { return await request.json(); } catch { return null; }
}

function langOf(v) { return v === 'en' ? 'en' : 'my'; }

async function timeline(env, id, email) {
  const ev = (await env.DB.prepare("SELECT id, kind, from_stage, to_stage, body, created_at FROM events WHERE student_id = ? AND kind IN ('stage','message','checklist','question','system') ORDER BY created_at DESC, id DESC LIMIT 50").bind(id).all()).results || [];
  const mail = (await env.DB.prepare("SELECT kind, subject, status, at FROM notifications WHERE student_id = ? AND channel = 'email' AND to_addr = ? AND kind != 'code' ORDER BY at DESC, id DESC LIMIT 30").bind(id, email).all()).results || [];
  return { events: ev, emails: mail };
}

export async function onRequest(context) {
  const { request, env, params, waitUntil } = context;
  const route = (params.route || []).join('/');
  const method = request.method;
  if (route === 'config' && method === 'GET') {
    return json({ ready: ready(env), turnstile: env.TURNSTILE_SITE_KEY || null, email: !!(env.RESEND_API_KEY && env.EMAIL_FROM) || env.PORTAL_DEV === '1' });
  }
  if (!ready(env)) return json({ ok: false, error: 'not_ready' }, 503);
  if (method === 'POST' && !sameOrigin(request)) return json({ ok: false, error: 'forbidden' }, 403);

  if (route === 'register' && method === 'POST') {
    const d = await body(request); if (!d) return json({ ok: false, error: 'bad_request' }, 400);
    if (clean(d.website, 100)) return json({ ok: true, sent: true }); // honeypot
    if (!(await turnstileOk(env, d.turnstile, request))) return json({ ok: false, error: 'bot_check' }, 400);
    const email = cleanEmail(d.email), name = clean(d.name, 80), phone = cleanPhone(d.phone), lang = langOf(d.lang);
    if (!email || !name) return json({ ok: false, error: 'missing' }, 400);
    if (d.phone && !phone) return json({ ok: false, error: 'phone' }, 400);
    if (d.consent !== true) return json({ ok: false, error: 'consent' }, 400);
    const dest = DESTINATIONS[clean(d.destination, 30)] ? clean(d.destination, 30) : '';
    const existing = await env.DB.prepare('SELECT id, name, lang FROM students WHERE email = ?').bind(email).first();
    if (!existing) {
      const id = newId(), t = now();
      await env.DB.prepare(`INSERT INTO students (id, email, name, phone, lang, destination, level, start_term, stage, stage_updated_at, email_ok, sms_ok, marketing_ok, consent_at, consent_source, source, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1, ?, 1, ?, ?, ?, 'portal_register', ?, ?)`)
        .bind(id, email, name, phone, lang, dest, clean(d.level, 40), clean(d.start, 40), t, d.sms === true && phone ? 1 : 0, d.marketing === true ? 1 : 0, t, clean(d.source, 40) || 'portal', t).run();
      await env.DB.prepare("INSERT INTO events (student_id, kind, to_stage, body, created_at) VALUES (?, 'system', 1, 'registered', ?)").bind(id, t).run();
      await audit(env, email, 'register', id, `sms=${d.sms === true} marketing=${d.marketing === true}`, request);
      const staffTo = env.ENQUIRY_TO || 'ab4trow@gmail.com';
      waitUntil(sendEmail(env, { to: staffTo, kind: 'staff_new', studentId: id,
        subject: `New student registered: ${name}${dest ? ` (${DESTINATIONS[dest].en})` : ''}`,
        html: mailFrame(`<p>A student registered on the website.</p><p><strong>${esc(name)}</strong><br>${esc(email)}<br>${esc(phone || '-')}<br>${esc(dest ? DESTINATIONS[dest].en : 'Destination not chosen')} · ${esc(clean(d.level, 40) || '-')} · ${esc(clean(d.start, 40) || '-')}</p><p><a href="${siteUrl(env)}/staff/#${id}">Open in the staff page</a></p>`, 'en', env, false),
        text: `New student: ${name}, ${email}, ${phone || '-'}, ${dest || '-'}\n${siteUrl(env)}/staff/#${id}` }));
    }
    const res = await issueCode(env, email, 'student', existing ? existing.lang : lang, request, existing ? existing.name : name);
    if (res === 'limited') return json({ ok: false, error: 'too_many' }, 429);
    if (res === 'mail_failed') return json({ ok: false, error: 'mail' }, 502);
    return json({ ok: true, sent: true, ...(env.PORTAL_DEV === '1' ? { dev_code: env.__lastCode } : {}) });
  }

  if (route === 'send-code' && method === 'POST') {
    const d = await body(request); if (!d) return json({ ok: false, error: 'bad_request' }, 400);
    if (!(await turnstileOk(env, d.turnstile, request))) return json({ ok: false, error: 'bot_check' }, 400);
    const email = cleanEmail(d.email); if (!email) return json({ ok: false, error: 'email' }, 400);
    const s = await env.DB.prepare('SELECT name, lang FROM students WHERE email = ?').bind(email).first();
    if (!s) return json({ ok: true, sent: true }); // same answer either way, so addresses cannot be tested
    const res = await issueCode(env, email, 'student', s.lang, request, s.name);
    if (res === 'limited') return json({ ok: false, error: 'too_many' }, 429);
    if (res === 'mail_failed') return json({ ok: false, error: 'mail' }, 502);
    return json({ ok: true, sent: true, ...(env.PORTAL_DEV === '1' ? { dev_code: env.__lastCode } : {}) });
  }

  if (route === 'verify' && method === 'POST') {
    const d = await body(request); if (!d) return json({ ok: false, error: 'bad_request' }, 400);
    const email = cleanEmail(d.email);
    if (!email || !/^\d{6}$/.test(clean(d.code, 6)) || !(await checkCode(env, email, 'student', d.code))) {
      await audit(env, email, 'login_failed', 'student', '', request);
      return json({ ok: false, error: 'code' }, 400);
    }
    const st = await loadStudent(env, 'email', email);
    if (!st) return json({ ok: false, error: 'code' }, 400);
    const cookie = await startSession(env, email, 'student');
    await env.DB.prepare('UPDATE students SET last_login_at = ? WHERE id = ?').bind(now(), st.s.id).run();
    await audit(env, email, 'login', 'student', '', request);
    // "whenever they sign in": email the summary, but not more than once a week
    const first = !st.s.last_summary_at;
    if (first || now() - st.s.last_summary_at > SUMMARY_EVERY_DAYS * 86400) waitUntil(emailSummary(env, st.s, st.rows, first ? 'welcome' : 'summary'));
    return json({ ok: true }, 200, { 'Set-Cookie': cookie });
  }

  const sess = await sessionEmail(env, request, 'student');
  if (!sess) return json({ ok: false, error: 'signed_out' }, 401);
  const st = await loadStudent(env, 'email', sess.email);
  if (!st) return json({ ok: false, error: 'signed_out' }, 401);

  if (route === 'me' && method === 'GET') {
    return json({ ok: true, ...studentView(st.s, st.rows), ...(await timeline(env, st.s.id, st.s.email)) });
  }

  if (route === 'profile' && method === 'POST') {
    const d = await body(request); if (!d) return json({ ok: false, error: 'bad_request' }, 400);
    const phone = d.phone === undefined ? st.s.phone : cleanPhone(d.phone);
    if (d.phone && !phone) return json({ ok: false, error: 'phone' }, 400);
    const dest = d.destination === undefined ? st.s.destination : (DESTINATIONS[clean(d.destination, 30)] ? clean(d.destination, 30) : '');
    const sms = d.sms === undefined ? st.s.sms_ok : (d.sms === true && phone ? 1 : 0);
    const mk = d.marketing === undefined ? st.s.marketing_ok : (d.marketing === true ? 1 : 0);
    await env.DB.prepare('UPDATE students SET phone = ?, lang = ?, destination = ?, level = ?, start_term = ?, sms_ok = ?, marketing_ok = ? WHERE id = ?')
      .bind(phone, d.lang === undefined ? st.s.lang : langOf(d.lang), dest, d.level === undefined ? st.s.level : clean(d.level, 40),
        d.start === undefined ? st.s.start_term : clean(d.start, 40), sms, mk, st.s.id).run();
    if (sms !== st.s.sms_ok || mk !== st.s.marketing_ok) await audit(env, sess.email, 'consent_change', st.s.id, `sms=${sms} marketing=${mk}`, request);
    const fresh = await loadStudent(env, 'id', st.s.id);
    return json({ ok: true, ...studentView(fresh.s, fresh.rows), ...(await timeline(env, st.s.id, st.s.email)) });
  }

  if (route === 'question' && method === 'POST') {
    const d = await body(request); const text = clean(d && d.text, 1500);
    if (!text) return json({ ok: false, error: 'missing' }, 400);
    const recent = await env.DB.prepare("SELECT COUNT(*) AS n FROM events WHERE student_id = ? AND kind = 'question' AND created_at > ?").bind(st.s.id, now() - 3600).first('n');
    if (recent >= 5) return json({ ok: false, error: 'too_many' }, 429);
    await env.DB.prepare("INSERT INTO events (student_id, kind, body, by_email, created_at) VALUES (?, 'question', ?, ?, ?)").bind(st.s.id, text, sess.email, now()).run();
    waitUntil(sendEmail(env, { to: env.ENQUIRY_TO || 'ab4trow@gmail.com', kind: 'staff_question', studentId: st.s.id,
      subject: `Question from ${st.s.name}`,
      html: mailFrame(`<p><strong>${esc(st.s.name)}</strong> (${esc(st.s.email)}) asked:</p><p style="white-space:pre-wrap">${esc(text)}</p><p><a href="${siteUrl(env)}/staff/#${st.s.id}">Answer in the staff page</a></p>`, 'en', env, false),
      text: `${st.s.name} (${st.s.email}) asked:\n${text}\n\n${siteUrl(env)}/staff/#${st.s.id}` }));
    return json({ ok: true, ...(await timeline(env, st.s.id, st.s.email)) });
  }

  if (route === 'logout' && method === 'POST') {
    await endSession(env, sess.id);
    return json({ ok: true }, 200, { 'Set-Cookie': endCookie('student') });
  }

  return json({ ok: false, error: 'not_found' }, 404);
}
