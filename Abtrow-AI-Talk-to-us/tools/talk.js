/* Abtrow "Talk to us" widget: 1) Abtrow AI for general questions, 2) a human counsellor. */
(function () {
  'use strict';

  /* ---- Edit these. Leave a value empty ('') to hide that button. ---- */
  var CONTACT = {
    phone: '+959891118887',
    phoneLabel: '+95 9 891 118 887',
    email: 'ab4trow@gmail.com',
    form: 'https://docs.google.com/forms/d/e/1FAIpQLSe1FFn11pQPsbmjucH_OSfwyMfJFQ-RCqFuWWo3_b0xaGpAJw/viewform',
    facebook: 'https://www.facebook.com/profile.php?id=100057232518522',
    messenger: '',   // e.g. 'https://m.me/YourPageUsername'
    viber: '',       // e.g. 'viber://chat?number=%2B959891118887'
    telegram: ''     // e.g. 'https://t.me/YourUsername'
  };
  var API = '/api/chat';
  var MAX_TURNS = 12;
  /* ------------------------------------------------------------------- */

  if (window.__abtrowTalk) return;
  window.__abtrowTalk = true;

  var mm = (document.documentElement.lang || '').toLowerCase().indexOf('my') === 0;
  function t(en, my) { return mm ? my : en; }

  var L = {
    open: t('Talk to us', 'ဆက်သွယ်ရန်'),
    title: t('How can we help?', 'ဘာကူညီပေးရမလဲ'),
    aiTab: t('Ask Abtrow AI', 'Abtrow AI ကိုမေးရန်'),
    aiSub: t('Quick answers about courses, costs and preparation', 'သင်တန်း၊ စရိတ်နဲ့ ပြင်ဆင်မှုအကြောင်း အမြန်ဖြေပေးမယ်'),
    humanTab: t('Talk to a counsellor', 'အတိုင်ပင်ခံနဲ့ စကားပြောရန်'),
    humanSub: t('Personal advice from our Yangon team', 'ရန်ကုန်အဖွဲ့ထံမှ ကိုယ်ပိုင်အကြံဉာဏ်'),
    hello: t('Hi! I’m Abtrow AI. Ask me about universities, courses, first-year costs, visas or preparing to study abroad.',
             'မင်္ဂလာပါ။ Abtrow AI ပါ။ တက္ကသိုလ်၊ သင်တန်း၊ ပထမနှစ်စရိတ်၊ ဗီဇာနဲ့ ပြင်ဆင်မှုအကြောင်း မေးနိုင်ပါတယ်။'),
    placeholder: t('Type your question…', 'မေးခွန်းရေးပါ…'),
    send: t('Send', 'ပို့ရန်'),
    note: t('AI answers can be wrong. Please confirm with a counsellor. Don’t share passport, bank or personal documents.',
            'AI အဖြေ မှားနိုင်ပါတယ်။ အတိုင်ပင်ခံနဲ့ ပြန်စစ်ပါ။ ပတ်စ်ပို့၊ ဘဏ်နဲ့ ကိုယ်ရေးစာရွက်စာတမ်း မမျှဝေပါနဲ့။'),
    thinking: t('Thinking…', 'စဉ်းစားနေတယ်…'),
    error: t('Sorry, Abtrow AI is unavailable right now. Please contact our team directly.',
             'တောင်းပန်ပါတယ်။ Abtrow AI ကို ယခု မသုံးနိုင်ပါ။ အဖွဲ့ကို တိုက်ရိုက်ဆက်သွယ်ပါ။'),
    limit: t('That’s a lot of questions! For more detail, please talk to a counsellor.',
             'မေးခွန်းများလာပါပြီ။ အသေးစိတ်အတွက် အတိုင်ပင်ခံနဲ့ ဆက်သွယ်ပါ။'),
    handoff: t('Talk to a counsellor →', 'အတိုင်ပင်ခံနဲ့ ဆက်သွယ်ရန် →'),
    sources: t('Sources', 'ကိုးကားချက်'),
    back: t('Back', 'နောက်သို့'),
    close: t('Close', 'ပိတ်ရန်'),
    restart: t('New chat', 'အသစ်စရန်'),
    humanIntro: t('Share your subject, qualification, budget and preferred intake. Please leave out passport and bank details.',
                  'သင်ယူလိုသည့်ဘာသာ၊ အရည်အချင်း၊ ဘတ်ဂျက်နဲ့ ဝင်ခွင့်ကာလ ပြောပြပါ။ ပတ်စ်ပို့နဲ့ ဘဏ်အချက်အလက် မထည့်ပါနဲ့။'),
    call: t('Call', 'ဖုန်းဆက်ရန်'),
    formLabel: t('Enquiry form', 'စုံစမ်းမေးမြန်းရန်ဖောင်'),
    emailLabel: t('Email', 'အီးမေးလ်')
  };

  /* ---------- DOM helpers ---------- */
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === 'text') n.textContent = attrs[k];
      else if (k === 'class') n.className = attrs[k];
      else if (k.slice(0, 2) === 'on') n.addEventListener(k.slice(2), attrs[k]);
      else n.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }
  function store(k, v) {
    try {
      if (v === undefined) return JSON.parse(sessionStorage.getItem(k) || 'null');
      sessionStorage.setItem(k, JSON.stringify(v));
    } catch (e) { return null; }
  }

  /* ---------- state ---------- */
  var history = store('abtrow-ai-chat') || [];
  var apiOk = null;
  var busy = false;

  /* ---------- build UI ---------- */
  var launcher = el('button', { type: 'button', class: 'ab-talk-launch', 'aria-haspopup': 'dialog', 'aria-expanded': 'false' },
    [el('span', { class: 'ab-talk-dot', 'aria-hidden': 'true' }), el('span', { text: L.open })]);
  var panel = el('div', { class: 'ab-talk-panel', role: 'dialog', 'aria-modal': 'false', 'aria-label': L.open, hidden: '' });
  var root = el('div', { class: 'ab-talk', lang: mm ? 'my' : 'en' }, [panel, launcher]);
  document.body.appendChild(root);

  function header(titleText, showBack) {
    return el('div', { class: 'ab-talk-head' }, [
      showBack ? el('button', { type: 'button', class: 'ab-talk-icon', 'aria-label': L.back, onclick: showMenu, text: '‹' }) : null,
      el('strong', { text: titleText }),
      showBack === 'chat' ? el('button', { type: 'button', class: 'ab-talk-link', onclick: restart, text: L.restart }) : null,
      el('button', { type: 'button', class: 'ab-talk-icon', 'aria-label': L.close, onclick: close, text: '×' })
    ]);
  }

  function showMenu() {
    panel.innerHTML = '';
    panel.classList.remove('chat');
    var aiBtn = el('button', { type: 'button', class: 'ab-talk-choice', onclick: showChat }, [
      el('span', { class: 'ab-talk-num', text: '1' }),
      el('span', null, [el('b', { text: L.aiTab }), el('small', { text: L.aiSub })])
    ]);
    if (apiOk === false) aiBtn.disabled = true;
    panel.appendChild(header(L.title));
    panel.appendChild(el('div', { class: 'ab-talk-body' }, [
      aiBtn,
      el('button', { type: 'button', class: 'ab-talk-choice', onclick: showHuman }, [
        el('span', { class: 'ab-talk-num', text: '2' }),
        el('span', null, [el('b', { text: L.humanTab }), el('small', { text: L.humanSub })])
      ])
    ]));
  }

  function contactLinks() {
    var items = [];
    function add(href, label, primary, external) {
      if (!href) return;
      var a = el('a', { class: 'ab-talk-contact' + (primary ? ' primary' : ''), href: href, text: label });
      if (external) { a.target = '_blank'; a.rel = 'noopener noreferrer'; }
      items.push(a);
    }
    add(CONTACT.phone && 'tel:' + CONTACT.phone, L.call + ' · ' + CONTACT.phoneLabel, true);
    add(CONTACT.messenger, 'Messenger', false, true);
    add(CONTACT.viber, 'Viber', false, true);
    add(CONTACT.telegram, 'Telegram', false, true);
    add(CONTACT.form, L.formLabel, false, true);
    add(CONTACT.email && 'mailto:' + CONTACT.email + '?subject=' + encodeURIComponent('Abtrow website enquiry'), L.emailLabel + ' · ' + CONTACT.email);
    add(CONTACT.facebook, 'Facebook', false, true);
    return el('div', { class: 'ab-talk-contacts' }, items);
  }

  function showHuman() {
    panel.innerHTML = '';
    panel.classList.remove('chat');
    panel.appendChild(header(L.humanTab, true));
    panel.appendChild(el('div', { class: 'ab-talk-body' }, [el('p', { class: 'ab-talk-intro', text: L.humanIntro }), contactLinks()]));
  }

  var log, input, sendBtn;
  function showChat() {
    panel.innerHTML = '';
    panel.classList.add('chat');
    panel.appendChild(header(L.aiTab, 'chat'));
    log = el('div', { class: 'ab-talk-log', 'aria-live': 'polite' });
    input = el('textarea', { rows: '2', maxlength: '800', placeholder: L.placeholder, 'aria-label': L.placeholder });
    sendBtn = el('button', { type: 'submit', class: 'ab-talk-send', text: L.send });
    var form = el('form', { class: 'ab-talk-form', onsubmit: function (e) { e.preventDefault(); send(); } }, [input, sendBtn]);
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); send(); }
    });
    panel.appendChild(log);
    panel.appendChild(form);
    panel.appendChild(el('p', { class: 'ab-talk-note', text: L.note }));
    bubble('assistant', L.hello);
    history.forEach(function (m) { bubble(m.role, m.content, m.sources, m.handoff); });
    input.focus();
  }

  function bubble(role, text, sources, handoff) {
    var b = el('div', { class: 'ab-talk-msg ' + (role === 'user' ? 'me' : 'bot') });
    String(text).split(/\n{2,}/).forEach(function (para) {
      var p = el('p');
      para.split('\n').forEach(function (line, i) {
        if (i) p.appendChild(el('br'));
        p.appendChild(document.createTextNode(line));
      });
      b.appendChild(p);
    });
    if (sources && sources.length) {
      var s = el('div', { class: 'ab-talk-src' }, [el('span', { text: L.sources + ': ' })]);
      sources.forEach(function (src, i) {
        if (i) s.appendChild(document.createTextNode(' · '));
        s.appendChild(el('a', { href: src.url, text: src.title }));
      });
      b.appendChild(s);
    }
    if (handoff) b.appendChild(el('button', { type: 'button', class: 'ab-talk-link', onclick: showHuman, text: L.handoff }));
    log.appendChild(b);
    log.scrollTop = log.scrollHeight;
    return b;
  }

  function restart() {
    history = [];
    store('abtrow-ai-chat', history);
    showChat();
  }

  function send() {
    var q = (input.value || '').trim();
    if (!q || busy) return;
    var turns = history.filter(function (m) { return m.role === 'user'; }).length;
    if (turns >= MAX_TURNS) { bubble('assistant', L.limit, null, true); return; }
    input.value = '';
    history.push({ role: 'user', content: q });
    bubble('user', q);
    var wait = bubble('assistant', L.thinking);
    wait.classList.add('wait');
    busy = true; sendBtn.disabled = true;

    fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        lang: mm ? 'my' : 'en',
        page: location.pathname,
        messages: history.slice(-10).map(function (m) { return { role: m.role, content: m.content }; })
      })
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (d) {
        if (!r.ok || !d.reply) throw new Error(d.error || 'HTTP ' + r.status);
        return d;
      });
    }).then(function (d) {
      wait.remove();
      var m = { role: 'assistant', content: d.reply, sources: d.sources || [], handoff: !!d.handoff };
      history.push(m);
      store('abtrow-ai-chat', history);
      bubble(m.role, m.content, m.sources, m.handoff);
    }).catch(function () {
      wait.remove();
      history.pop();
      bubble('assistant', L.error, null, true);
    }).then(function () {
      busy = false; sendBtn.disabled = false; input.focus();
    });
  }

  /* ---------- open / close ---------- */
  function open() {
    panel.hidden = false;
    launcher.setAttribute('aria-expanded', 'true');
    root.classList.add('open');
    showMenu();
    if (apiOk === null) {
      fetch(API, { method: 'GET' }).then(function (r) { return r.ok ? r.json() : null; })
        .then(function (d) { apiOk = !!(d && d.ok); }).catch(function () { apiOk = false; })
        .then(function () { if (apiOk === false && !panel.hidden && panel.querySelector('.ab-talk-choice')) showMenu(); });
    }
  }
  function close() {
    panel.hidden = true;
    launcher.setAttribute('aria-expanded', 'false');
    root.classList.remove('open');
    launcher.focus();
  }
  launcher.addEventListener('click', function () { panel.hidden ? open() : close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) close(); });

  /* "Talk to a counsellor" links on the page can open the panel instead: add data-talk to any link. */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-talk]');
    if (!a) return;
    e.preventDefault();
    open();
    if (a.getAttribute('data-talk') === 'ai' && apiOk !== false) showChat();
    if (a.getAttribute('data-talk') === 'human') showHuman();
  });
})();
