/* Redesign Dec 2026: menu, language memory, folded sections, Ask AI shortcut, enquiry form. */
(function () {
  'use strict';
  var lang = (document.documentElement.lang || 'en').indexOf('my') === 0 ? 'my' : 'en';
  // remember the language, so abtrow.pages.dev/ opens the one the visitor last used (see functions/index.js)
  document.cookie = 'lang=' + lang + ';path=/;max-age=31536000;samesite=lax';

  var top = document.querySelector('header.top'), burger = top && top.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = top.classList.toggle('open');
    burger.setAttribute('aria-expanded', String(open));
  });

  // open a folded section when a link points into it
  function reveal(hash) {
    if (!hash || hash.length < 2) return;
    var el = document.getElementById(decodeURIComponent(hash.slice(1)));
    if (!el) return;
    for (var d = el; d; d = d.parentElement) if (d.tagName === 'DETAILS') d.open = true;
    if (el.tagName === 'DETAILS') el.open = true;
    setTimeout(function () { el.scrollIntoView(); }, 0);
  }
  reveal(location.hash);
  addEventListener('hashchange', function () { reveal(location.hash); });
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (a && a.getAttribute('href').length > 1) reveal(a.getAttribute('href'));
    var ask = e.target.closest && e.target.closest('[data-open-talk]');
    if (ask) {
      var launch = document.querySelector('.ab-talk-launch');
      if (launch) { e.preventDefault(); launch.click(); }
    }
  });

  // enquiry form → /api/enquiry (Cloudflare Pages Function emails it to Abtrow)
  var f = document.getElementById('enquiry-form');
  if (!f) return;
  var q = new URLSearchParams(location.search).get('country');
  if (q && f.destination) for (var i = 0; i < f.destination.options.length; i++) if (f.destination.options[i].value === q) f.destination.selectedIndex = i;
  var st = document.getElementById('enquiry-status'), btn = f.querySelector('button[type=submit]');
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    f.classList.add('tried');
    if (!f.reportValidity()) return;
    var data = {};
    new FormData(f).forEach(function (v, k) { data[k] = v; });
    data.page = location.pathname; data.lang = lang;
    btn.disabled = true; st.className = 'status'; st.textContent = f.dataset.sending;
    fetch('/api/enquiry', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j.ok) throw new Error(j.error || 'failed');
        f.reset(); st.className = 'status ok'; st.textContent = f.dataset.ok;
      })
      .catch(function () { st.className = 'status err'; st.innerHTML = f.dataset.err; })
      .then(function () { btn.disabled = false; });
  });
})();
