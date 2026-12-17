// abtrow.pages.dev/ → Myanmar home first (/my/), unless the visitor last browsed in English.
// /?lang=en or /?lang=my switches and remembers the choice. assets/site.js keeps the "lang" cookie up to date.
export async function onRequestGet({ request, next }) {
  const url = new URL(request.url);
  const q = url.searchParams.get('lang');
  if (q === 'en' || q === 'my') {
    return new Response(null, {
      status: 302,
      headers: {
        Location: q === 'en' ? '/' : '/my/',
        'Set-Cookie': `lang=${q}; Path=/; Max-Age=31536000; SameSite=Lax`,
        'Cache-Control': 'no-store',
      },
    });
  }
  const cookie = request.headers.get('Cookie') || '';
  const m = cookie.match(/(?:^|;\s*)lang=(en|my)\b/);
  if (m && m[1] === 'en') return next();
  return new Response(null, {
    status: 302,
    headers: { Location: '/my/' + url.search, 'Cache-Control': 'no-store', Vary: 'Cookie' },
  });
}
