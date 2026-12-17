// POST /api/enquiry: the website's "Free consultation" form. Validates the fields and emails them to Abtrow
// through FormSubmit (formsubmit.co). The first message sends an "Activate form" email to the inbox: click it once.
// Optional Cloudflare variable ENQUIRY_TO overrides the address.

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
  const res = await Promise.race([relay, new Promise((r) => setTimeout(() => r({ pending: true }), 15000))]);
  if (res.pending) return json({ ok: true, pending: true });
  return res.ok ? json({ ok: true }) : json({ ok: false, error: 'relay', note: res.message }, 502);
}
