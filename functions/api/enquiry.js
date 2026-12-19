// POST /api/enquiry: the website's "Free consultation" form. Validates the fields and emails them to Abtrow
// through FormSubmit (formsubmit.co). The first message sends an "Activate form" email to the inbox: click it once.
// Optional Cloudflare variable ENQUIRY_TO overrides the address.
// With the service binding STAFF (→ Worker abtrow-staff), each enquiry also lands in the staff app's Enquiries inbox.
// When the student portal is set up (D1 binding DB), an enquiry with an email also opens the student's portal
// record at stage 1 and emails them a welcome with their next step and the nearest intake.
import { ready, cleanEmail, cleanPhone, newId, now, audit, loadStudent, emailSummary } from './_portal.js';

const DEST = {
  'united-kingdom': 'United Kingdom', germany: 'Germany', hungary: 'Hungary', thailand: 'Thailand', singapore: 'Singapore',
  vietnam: 'Vietnam', 'new-zealand': 'New Zealand', malaysia: 'Malaysia', canada: 'Canada',
};

function json(body, status = 200) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
}

function clean(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, '').trim().slice(0, max);
}

export async function onRequestPost({ request, env, waitUntil }) {
  let d;
  try { d = await request.json(); } catch { return json({ ok: false, error: 'bad_request' }, 400); }
  if (clean(d.website, 100)) return json({ ok: true }); // honeypot: bots fill the hidden field

  const name = clean(d.name, 80), contact = clean(d.contact, 40);
  if (!name || !contact || !d.consent) return json({ ok: false, error: 'missing' }, 400);
  if (!/[0-9]{6,}/.test(contact.replace(/[\s()+\-.]/g, ''))) return json({ ok: false, error: 'contact' }, 400);
  const email = clean(d.email, 100);
  const dest = DEST[clean(d.destination, 30)] || 'Not sure yet';

  const to = env.ENQUIRY_TO || 'ab4trow@gmail.com';
  const fields = {
    _subject: `Website enquiry: ${name} (${dest})`,
    _template: 'table',
    _captcha: 'false',
    Name: name,
    'Phone / Viber': contact,
    Email: email || '-',
    Destination: dest,
    'Study level': clean(d.level, 60) || '-',
    Start: clean(d.start, 40) || '-',
    Message: clean(d.message, 1500) || '-',
    'Website language': d.lang === 'my' ? 'Myanmar' : 'English',
    Page: clean(d.page, 200),
  };
  if (email && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) fields._replyto = email;

  // FormSubmit can take a long time to answer. Wait up to 15 s for its verdict; if it is still busy, let it
  // finish in the background (waitUntil) and tell the visitor it was sent.
  const relay = fetch(`https://formsubmit.co/ajax/${encodeURIComponent(to)}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json', Accept: 'application/json',
      Origin: 'https://abtrow.pages.dev', Referer: 'https://abtrow.pages.dev/contact/',
    },
    body: JSON.stringify(fields),
  }).then(async (r) => {
    const j = await r.json().catch(() => ({}));
    const ok = r.ok && String(j.success) === 'true';
    if (!ok) console.log('enquiry relay', r.status, JSON.stringify(j).slice(0, 300));
    return { ok, message: String(j.message || '').slice(0, 200) };
  }).catch((e) => { console.log('enquiry relay error', String(e)); return { ok: false, message: 'network' }; });
  waitUntil(relay);
  // Staff app (abtrow-staff Worker): add the enquiry to its Enquiries inbox. STAFF is a Cloudflare service binding,
  // so this call never leaves Cloudflare and needs no password. Without the binding, nothing happens.
  if (env.STAFF) waitUntil(Promise.resolve().then(() => env.STAFF.addEnquiry({ name, phone: contact, email, destination: dest === 'Not sure yet' ? '' : dest,
    level: fields['Study level'] === '-' ? '' : fields['Study level'], start: fields.Start === '-' ? '' : fields.Start,
    message: fields.Message === '-' ? '' : fields.Message, lang: d.lang === 'my' ? 'Myanmar' : 'English', page: fields.Page, source: 'Website' }))
    .then((r) => { if (!r || !r.ok) console.log('staff app enquiry', JSON.stringify(r)); })
    .catch((e) => console.log('staff app enquiry error', String(e))));
  const portalEmail = cleanEmail(email);
  if (ready(env) && portalEmail) waitUntil(openPortalRecord(env, request, { name, email: portalEmail, phone: cleanPhone(contact), lang: d.lang === 'my' ? 'my' : 'en',
    destination: DEST[clean(d.destination, 30)] ? clean(d.destination, 30) : '', level: clean(d.level, 40), start: clean(d.start, 40) }));
  const res = await Promise.race([relay, new Promise((r) => setTimeout(() => r({ pending: true }), 15000))]);
  if (res.pending) return json({ ok: true, pending: true });
  return res.ok ? json({ ok: true }) : json({ ok: false, error: 'relay', note: res.message }, 502);
}

async function openPortalRecord(env, request, p) {
  try {
    if (await env.DB.prepare('SELECT id FROM students WHERE email = ?').bind(p.email).first()) return;
    const id = newId(), t = now();
    await env.DB.prepare(`INSERT INTO students (id, email, name, phone, lang, destination, level, start_term, stage, stage_updated_at, email_ok, sms_ok, marketing_ok, consent_at, consent_source, source, created_at)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1, ?, 1, 0, 0, ?, 'enquiry_form', 'enquiry', ?)`)
      .bind(id, p.email, p.name, p.phone, p.lang, p.destination, p.level, p.start, t, t, t).run();
    await env.DB.prepare("INSERT INTO events (student_id, kind, to_stage, body, created_at) VALUES (?, 'system', 1, 'registered', ?)").bind(id, t).run();
    await audit(env, p.email, 'register', id, 'from enquiry form', request);
    const st = await loadStudent(env, 'id', id);
    await emailSummary(env, st.s, st.rows, 'welcome');
  } catch (e) { console.log('portal record', String(e)); }
}
