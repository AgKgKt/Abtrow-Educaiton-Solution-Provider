// Shared code for the student portal (/api/portal/*) and the staff page (/api/staff/*). No route is created from this file.
//
// Cloudflare settings (Pages project → Settings):
//   DB              D1 database binding (tables: tools/portal_schema.sql)
//   PORTAL_SECRET   Secret, long random text, used to hash sign-in codes and sessions
//   RESEND_API_KEY  Secret, from resend.com (emails to students)
//   EMAIL_FROM      Text, e.g.  ABTROW <portal@mail.abtrow.com>  (a domain verified in Resend)
//   STAFF_EMAILS    Text, comma list of staff email addresses allowed on /staff/
//   ENQUIRY_TO      Text, optional, inbox told about new registrations (default ab4trow@gmail.com)
//   SITE_URL        Text, optional, e.g. https://abtrow.pages.dev (links in emails)
//   TURNSTILE_SECRET / TURNSTILE_SITE_KEY  optional bot check on sign-up and sign-in
//   SMS_PROVIDER    not used yet (phase 2): SMS alerts are recorded but not sent

import { STAGES, CHECKLIST, ITEM_STATUS, INTAKES, KIND_LABEL, DESTINATIONS, WORDS } from './_portal_content.js';

export { STAGES, CHECKLIST, ITEM_STATUS, INTAKES, KIND_LABEL, DESTINATIONS, WORDS };

export const STUDENT_DAYS = 30, STAFF_HOURS = 12, CODE_MINUTES = 10, SUMMARY_EVERY_DAYS = 7;

export function json(body, status = 200, headers = {}) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...headers } });
}

export function clean(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, '').trim().slice(0, max);
}

export function cleanEmail(v) {
  const e = clean(v, 120).toLowerCase();
  return /^[^\s@<>",;]+@[^\s@<>",;]+\.[a-z]{2,}$/.test(e) ? e : '';
}

export function cleanPhone(v) {
  const p = clean(v, 30).replace(/[^\d+]/g, '');
  return /^\+?\d{7,15}$/.test(p) ? p : '';
}

export const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export const now = () => Math.floor(Date.now() / 1000);

export function sameOrigin(request) {
  const o = request.headers.get('Origin');
  if (!o) return false;
  try { return new URL(o).host === new URL(request.url).host; } catch { return false; }
}

export function clientIp(request) {
  return request.headers.get('CF-Connecting-IP') || '0.0.0.0';
}

function hex(buf) { return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join(''); }

export async function sha(text) {
  return hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)));
}

export function randomToken(bytes = 32) {
  const a = new Uint8Array(bytes); crypto.getRandomValues(a); return hex(a);
}

export function randomCode() {
  const a = new Uint32Array(1); crypto.getRandomValues(a); return String(a[0] % 1000000).padStart(6, '0');
}

export function ready(env) {
  return !!(env.DB && env.PORTAL_SECRET);
}

export async function audit(env, actor, action, target, detail, request) {
  try {
    await env.DB.prepare('INSERT INTO audit_log (actor, action, target, detail, ip, at) VALUES (?, ?, ?, ?, ?, ?)')
      .bind(actor || '', action, target || '', clean(detail, 500), request ? clientIp(request) : '', now()).run();
  } catch (e) { console.error('audit', e && e.message); }
}

export async function turnstileOk(env, token, request) {
  if (!env.TURNSTILE_SECRET) return true;
  if (!token) return false;
  try {
    const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ secret: env.TURNSTILE_SECRET, response: String(token).slice(0, 2048), remoteip: clientIp(request) }),
    });
    return !!(await r.json()).success;
  } catch { return false; }
}

// ---------------------------------------------------------------- sign-in codes
// Returns 'sent', 'limited' or 'mail_failed'. At most 5 codes per address per hour and 20 per IP per hour.
export async function issueCode(env, email, role, lang, request, name) {
  const t = now();
  const ipCount = await env.DB.prepare("SELECT COUNT(*) AS n FROM audit_log WHERE action = 'code_sent' AND ip = ? AND at > ?").bind(clientIp(request), t - 3600).first('n');
  if (ipCount >= 20) return 'limited';
  const row = await env.DB.prepare('SELECT sent_count, window_start FROM otp_codes WHERE email = ? AND role = ?').bind(email, role).first();
  let count = 1, windowStart = t;
  if (row && t - row.window_start < 3600) { count = row.sent_count + 1; windowStart = row.window_start; }
  if (count > 5) return 'limited';
  const code = randomCode();
  const hash = await sha(`${env.PORTAL_SECRET}|code|${role}|${email}|${code}`);
  await env.DB.prepare(`INSERT INTO otp_codes (email, role, code_hash, expires, attempts, sent_count, window_start) VALUES (?, ?, ?, ?, 0, ?, ?)
    ON CONFLICT(email, role) DO UPDATE SET code_hash = excluded.code_hash, expires = excluded.expires, attempts = 0, sent_count = excluded.sent_count, window_start = excluded.window_start`)
    .bind(email, role, hash, t + CODE_MINUTES * 60, count, windowStart).run();
  await audit(env, email, 'code_sent', role, '', request);
  const w = WORDS[lang === 'en' ? 'en' : 'my'];
  const html = mailFrame(`<p>${esc(w.hello(name || ''))}</p><p>${esc(w.code_body(code))}</p><p style="font-size:30px;font-weight:700;letter-spacing:6px;color:#02194b;margin:18px 0">${code}</p>`, lang, env, false);
  const sent = await sendEmail(env, { to: email, subject: w.code_subject, html, text: w.code_body(code), kind: 'code' });
  if (env.PORTAL_DEV === '1') env.__lastCode = code; // local tests only
  return sent ? 'sent' : 'mail_failed';
}

// Returns true when the code is right. Five wrong tries cancel the code.
export async function checkCode(env, email, role, code) {
  const row = await env.DB.prepare('SELECT code_hash, expires, attempts FROM otp_codes WHERE email = ? AND role = ?').bind(email, role).first();
  if (!row || row.expires < now() || row.attempts >= 5) return false;
  const hash = await sha(`${env.PORTAL_SECRET}|code|${role}|${email}|${clean(code, 6)}`);
  if (hash !== row.code_hash) {
    await env.DB.prepare('UPDATE otp_codes SET attempts = attempts + 1 WHERE email = ? AND role = ?').bind(email, role).run();
    return false;
  }
  await env.DB.prepare('UPDATE otp_codes SET expires = 0 WHERE email = ? AND role = ?').bind(email, role).run();
  return true;
}

// ---------------------------------------------------------------- sessions
const COOKIE = { student: 'abt_s', staff: 'abt_staff' };

export async function startSession(env, email, role) {
  const token = randomToken();
  const life = role === 'staff' ? STAFF_HOURS * 3600 : STUDENT_DAYS * 86400;
  await env.DB.prepare('INSERT INTO sessions (id, email, role, expires, created_at) VALUES (?, ?, ?, ?, ?)')
    .bind(await sha(`${env.PORTAL_SECRET}|session|${token}`), email, role, now() + life, now()).run();
  const path = role === 'staff' ? '/api/staff' : '/api/portal';
  return `${COOKIE[role]}=${token}; Path=${path}; Max-Age=${life}; HttpOnly; Secure; SameSite=Lax`;
}

export function endCookie(role) {
  return `${COOKIE[role]}=; Path=${role === 'staff' ? '/api/staff' : '/api/portal'}; Max-Age=0; HttpOnly; Secure; SameSite=Lax`;
}

export async function sessionEmail(env, request, role) {
  const m = (request.headers.get('Cookie') || '').match(new RegExp(`(?:^|;\\s*)${COOKIE[role]}=([a-f0-9]{64})`));
  if (!m) return null;
  const id = await sha(`${env.PORTAL_SECRET}|session|${m[1]}`);
  const row = await env.DB.prepare('SELECT email, expires FROM sessions WHERE id = ? AND role = ?').bind(id, role).first();
  if (!row || row.expires < now()) return null;
  return { email: row.email, id };
}

export async function endSession(env, sid) {
  await env.DB.prepare('DELETE FROM sessions WHERE id = ?').bind(sid).run();
}

export function staffList(env) {
  return (env.STAFF_EMAILS || '').split(',').map((s) => s.trim().toLowerCase()).filter(Boolean);
}

// ---------------------------------------------------------------- the student's picture: stage, checklist, intake
export function stageInfo(n) {
  return STAGES.find((s) => s.n === n) || STAGES[0];
}

export function checklistFor(student, rows) {
  const status = Object.fromEntries((rows || []).map((r) => [r.code, r]));
  const dest = student.destination || '';
  return CHECKLIST.filter((c) => !c.only || c.only.includes(dest)).map((c) => ({
    code: c.code, en: c.en, my: c.my, from: c.from,
    needed: c.from <= Math.max(student.stage, 1),
    status: (status[c.code] && status[c.code].status) || 'missing',
    note: (status[c.code] && status[c.code].note) || '',
  }));
}

export function preparedCount(list) {
  const needed = list.filter((i) => i.needed);
  return { ready: needed.filter((i) => i.status === 'received' || i.status === 'verified').length, total: needed.length };
}

function daysUntil(dateStr, today) {
  const d = Date.UTC(+dateStr.slice(0, 4), +dateStr.slice(5, 7) - 1, +dateStr.slice(8, 10));
  return Math.round((d - today) / 86400000);
}

// Upcoming intakes: the student's destination first (paused ones listed but never counted down), then others.
export function nearestIntakes(dest, limit = 3, todayMs) {
  const t = new Date(todayMs || Date.now());
  const today = Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate());
  const up = INTAKES.map((i) => ({ ...i, days: daysUntil(i.deadline, today) })).filter((i) => i.days >= 0).sort((a, b) => a.days - b.days);
  if (dest && DESTINATIONS[dest]) {
    const mine = up.filter((i) => i.dest === dest);
    if (mine.length) return mine.slice(0, limit);
  }
  return up.filter((i) => !i.paused).slice(0, limit);
}

export function summary(student, rows, lang) {
  const L = lang === 'en' ? 'en' : 'my';
  const st = stageInfo(student.stage);
  const list = checklistFor(student, rows);
  const count = preparedCount(list);
  const missing = list.filter((i) => i.needed && (i.status === 'missing' || i.status === 'fix'));
  return { stage: student.stage, title: st[L].title, meaning: st[L].meaning, next: st[L].next, list, count, missing,
    intakes: nearestIntakes(student.destination, 3) };
}

// ---------------------------------------------------------------- email
export function siteUrl(env) {
  return (env.SITE_URL || 'https://abtrow.pages.dev').replace(/\/+$/, '');
}

export function mailFrame(inner, lang, env, withFooter = true) {
  const w = WORDS[lang === 'en' ? 'en' : 'my'];
  return `<!doctype html><html><body style="margin:0;background:#f4f7fc;font-family:'Noto Sans','Noto Sans Myanmar',Arial,sans-serif;color:#0b1b33">`
    + `<div style="max-width:560px;margin:0 auto;padding:20px"><div style="background:#02194b;color:#fff;padding:16px 20px;border-radius:10px 10px 0 0;font-weight:700;font-size:18px">ABTROW <span style="font-weight:400;font-size:13px;color:#c8d6f0">A Better Tomorrow</span></div>`
    + `<div style="background:#fff;padding:20px;border-radius:0 0 10px 10px;line-height:1.6;font-size:15px">${inner}</div>`
    + (withFooter ? `<p style="font-size:12px;color:#4a5a72;margin:14px 4px">${esc(w.footer)}</p>` : '')
    + `</div></body></html>`;
}

// The block that tells the student where they are, what is next, what to prepare and the nearest intake.
export function summaryHtml(s, lang, env) {
  const L = lang === 'en' ? 'en' : 'my'; const w = WORDS[L];
  const portal = `${siteUrl(env)}${L === 'my' ? '/my' : ''}/portal/`;
  const miss = s.missing.slice(0, 6).map((i) => `<li>${esc(i[L])}${i.status === 'fix' ? ` (${esc(ITEM_STATUS.fix[L])})` : ''}</li>`).join('');
  const intake = s.intakes[0];
  const intakeHtml = intake
    ? `<p style="margin:14px 0 4px;font-weight:700">${esc(w.intake)}</p><p style="margin:0">${esc(DESTINATIONS[intake.dest][L])}: ${esc(intake[L])}<br>`
      + (intake.paused ? `<strong>${esc(w.paused)}</strong>` : `${esc(KIND_LABEL[intake.kind][L])}: <strong>${intake.deadline}</strong> (${esc(w.days(intake.days))})`)
      + `<br><span style="color:#4a5a72;font-size:13px">${esc(intake['note_' + L] || '')}</span></p>` : '';
  return `<p style="margin:14px 0 4px;font-weight:700">${esc(w.now)}: ${esc(s.title)}</p><p style="margin:0">${esc(s.meaning)}</p>`
    + `<p style="margin:14px 0 4px;font-weight:700">${esc(w.next)}</p><p style="margin:0">${esc(s.next)}</p>`
    + `<p style="margin:14px 0 4px;font-weight:700">${esc(w.prepared(s.count.ready, s.count.total))}</p>`
    + (miss ? `<p style="margin:0">${esc(w.to_prepare)}:</p><ul style="margin:4px 0 0 18px;padding:0">${miss}</ul>` : `<p style="margin:0">${esc(w.none)}</p>`)
    + intakeHtml
    + `<p style="margin:20px 0 0"><a href="${portal}" style="background:#02194b;color:#fff;padding:10px 18px;border-radius:8px;text-decoration:none;display:inline-block">${esc(w.open)}</a></p>`;
}

export function summaryText(s, lang, env) {
  const L = lang === 'en' ? 'en' : 'my'; const w = WORDS[L];
  const intake = s.intakes[0];
  return [`${w.now}: ${s.title}`, s.meaning, '', `${w.next}: ${s.next}`, '', w.prepared(s.count.ready, s.count.total),
    ...s.missing.slice(0, 6).map((i) => `- ${i[L]}`),
    intake ? `\n${w.intake}: ${DESTINATIONS[intake.dest][L]} ${intake[L]} - ${intake.paused ? w.paused : `${intake.deadline} (${w.days(intake.days)})`}` : '',
    '', `${w.open}: ${siteUrl(env)}${L === 'my' ? '/my' : ''}/portal/`].join('\n');
}

// Sends one email through Resend and records it in notifications. Returns true when accepted.
export async function sendEmail(env, { to, subject, html, text, kind, studentId = null, eventId = null }) {
  let status = 'skipped', providerId = '', error = '';
  if (env.RESEND_API_KEY && env.EMAIL_FROM) {
    try {
      const r = await fetch('https://api.resend.com/emails', {
        method: 'POST', headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({ from: env.EMAIL_FROM, to: [to], subject, html, text, reply_to: env.ENQUIRY_TO || 'ab4trow@gmail.com' }),
      });
      const j = await r.json().catch(() => ({}));
      if (r.ok && j.id) { status = 'sent'; providerId = String(j.id); } else { status = 'failed'; error = clean(JSON.stringify(j), 300); }
    } catch (e) { status = 'failed'; error = clean(e && e.message, 300); }
  } else {
    error = 'email not set up';
  }
  try {
    await env.DB.prepare('INSERT INTO notifications (student_id, event_id, channel, to_addr, kind, subject, status, provider_id, error, at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)')
      .bind(studentId, eventId, 'email', to, kind, clean(subject, 200), status, providerId, error, now()).run();
  } catch (e) { console.error('notif log', e && e.message); }
  if (status !== 'sent') console.log('email', kind, status, error);
  return status === 'sent' || (status === 'skipped' && env.PORTAL_DEV === '1');
}

// SMS alert (phase 2). Records the alert so staff can see it was requested; sends nothing until a provider is set.
export async function smsAlert(env, student, text, eventId) {
  if (!student.phone || !student.sms_ok) return 'no_consent';
  const status = env.SMS_PROVIDER ? 'not_implemented' : 'not_set_up';
  await env.DB.prepare('INSERT INTO notifications (student_id, event_id, channel, to_addr, kind, subject, status, provider_id, error, at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)')
    .bind(student.id, eventId, 'sms', student.phone, 'alert', clean(text, 160), status, '', '', now()).run();
  return status;
}

export async function loadStudent(env, where, value) {
  const s = await env.DB.prepare(`SELECT * FROM students WHERE ${where === 'id' ? 'id' : 'email'} = ?`).bind(value).first();
  if (!s) return null;
  const rows = (await env.DB.prepare('SELECT code, status, note, updated_at FROM checklist WHERE student_id = ?').bind(s.id).all()).results || [];
  return { s, rows };
}

// Email the student their current picture (welcome, sign-in summary, or after a staff update).
export async function emailSummary(env, s, rows, kind, extraHtml = '', extraText = '', eventId = null, subjectOverride = '') {
  const L = s.lang === 'en' ? 'en' : 'my'; const w = WORDS[L];
  const sum = summary(s, rows, L);
  const subject = subjectOverride || (kind === 'welcome' ? w.welcome_subject : w.summary_subject);
  const html = mailFrame(`<p>${esc(w.hello(s.name))}</p>${extraHtml}${summaryHtml(sum, L, env)}`, L, env);
  const text = `${w.hello(s.name)}\n\n${extraText ? extraText + '\n\n' : ''}${summaryText(sum, L, env)}\n\n${w.footer}`;
  const ok = await sendEmail(env, { to: s.email, subject, html, text, kind, studentId: s.id, eventId });
  if (ok && (kind === 'welcome' || kind === 'summary')) await env.DB.prepare('UPDATE students SET last_summary_at = ? WHERE id = ?').bind(now(), s.id).run();
  return ok;
}

export function studentView(s, rows) {
  const L = s.lang === 'en' ? 'en' : 'my';
  const sum = summary(s, rows, L);
  return {
    profile: { name: s.name, email: s.email, phone: s.phone, lang: L, destination: s.destination, level: s.level, start_term: s.start_term,
      sms_ok: !!s.sms_ok, marketing_ok: !!s.marketing_ok, counsellor: s.counsellor || '' },
    stage: s.stage,
    stages: STAGES.map((x) => ({ n: x.n, en: x.en.title, my: x.my.title })),
    now: { en: stageInfo(s.stage).en, my: stageInfo(s.stage).my },
    checklist: sum.list.map((i) => ({ ...i, status_en: ITEM_STATUS[i.status].en, status_my: ITEM_STATUS[i.status].my })),
    count: sum.count,
    intakes: sum.intakes.map((i) => ({ dest: i.dest, dest_en: DESTINATIONS[i.dest].en, dest_my: DESTINATIONS[i.dest].my, en: i.en, my: i.my,
      deadline: i.deadline, days: i.days, kind: i.kind, kind_en: KIND_LABEL[i.kind].en, kind_my: KIND_LABEL[i.kind].my,
      paused: !!i.paused, note_en: i.note_en, note_my: i.note_my })),
  };
}

export function newId() {
  return 'st_' + randomToken(9);
}
