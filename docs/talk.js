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
    popular: t('Popular questions', 'လူမေးများတဲ့မေးခွန်းများ'),
    more: t('You might also ask', 'ဒါတွေလည်း မေးနိုင်ပါတယ်'),
    plan: t('Your plan', 'သင့်အစီအစဉ်'),
    planCta: t('Get free advice', 'အခမဲ့အကြံဉာဏ်ယူရန်'),
    planIntro: t('Here is what you told Abtrow AI. Copy it and send it with the enquiry form or by phone, so our counsellors can start right away.',
                 'Abtrow AI ကို ပြောပြထားတာတွေပါ။ ကူးယူပြီး စုံစမ်းဖောင် ဒါမှမဟုတ် ဖုန်းနဲ့ ပို့ပေးရင် အတိုင်ပင်ခံတွေ ချက်ချင်း စကူညီနိုင်ပါတယ်။'),
    copy: t('Copy my details', 'အချက်အလက်ကူးယူရန်'),
    copied: t('Copied ✓', 'ကူးယူပြီးပါပြီ ✓'),
    teaserHi: t('Hi! Planning to study abroad?', 'မင်္ဂလာပါ။ နိုင်ငံခြားမှာ ပညာသင်ဖို့ စဉ်းစားနေလား။'),
    teaserAsk: t('Ask me:', 'မေးကြည့်ပါ -'),
    dismiss: t('Dismiss', 'ပိတ်ရန်'),
    fields: {
      destination: t('Destination', 'နိုင်ငံ'), level: t('Level', 'အဆင့်'), subject: t('Subject', 'ဘာသာရပ်'),
      qualification: t('Qualification', 'ပညာအရည်အချင်း'), budget: t('Budget', 'ဘတ်ဂျက်'),
      intake: t('Intake', 'ကျောင်းဝင်ချိန်'), english: t('English', 'အင်္ဂလိပ်စာ')
    },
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
  var profile = store('abtrow-ai-profile') || {};   // what the student has told the bot (this browser tab only)
  var seen = store('abtrow-ai-seen') || [];         // approved questions already shown or asked
  var starters = [];
  var apiOk = null;
  var PROFILE_ORDER = ['destination', 'level', 'subject', 'qualification', 'budget', 'intake', 'english'];
  var busy = false;
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Abtrow robot face (static markup, no user text) ---------- */
  function robot(cls) {
    var wrap = el('span', { class: 'ab-bot ' + (cls || ''), 'aria-hidden': 'true' });
    wrap.innerHTML =
      '<svg viewBox="0 0 64 64" focusable="false">' +
        '<line class="ab-bot-stem" x1="32" y1="5" x2="32" y2="13"/>' +
        '<circle class="ab-bot-light" cx="32" cy="5" r="3.2"/>' +
        '<rect class="ab-bot-ear" x="3" y="27" width="6" height="13" rx="3"/>' +
        '<rect class="ab-bot-ear" x="55" y="27" width="6" height="13" rx="3"/>' +
        '<rect class="ab-bot-head" x="8" y="12" width="48" height="44" rx="15"/>' +
        '<rect class="ab-bot-screen" x="14" y="19" width="36" height="29" rx="11"/>' +
        '<g class="ab-bot-eyes">' +
          '<circle class="ab-bot-eye" cx="24.5" cy="30" r="5.6"/>' +
          '<circle class="ab-bot-eye" cx="39.5" cy="30" r="5.6"/>' +
          '<g class="ab-bot-pupils">' +
            '<circle class="ab-bot-pupil" cx="24.5" cy="30" r="2.9"/>' +
            '<circle class="ab-bot-pupil" cx="39.5" cy="30" r="2.9"/>' +
            '<circle class="ab-bot-glint" cx="25.6" cy="28.8" r=".9"/>' +
            '<circle class="ab-bot-glint" cx="40.6" cy="28.8" r=".9"/>' +
          '</g>' +
        '</g>' +
        '<circle class="ab-bot-cheek" cx="19" cy="40" r="2.6"/>' +
        '<circle class="ab-bot-cheek" cx="45" cy="40" r="2.6"/>' +
        '<path class="ab-bot-mouth" d="M25 39.5 Q32 45.5 39 39.5"/>' +
        '<path class="ab-bot-grin" d="M23.5 38.5 Q32 48.5 40.5 38.5 Z"/>' +
      '</svg>';
    return wrap;
  }

  /* ---------- build UI ---------- */
  var launchBot = robot('ab-bot-launch');
  var launcher = el('button', { type: 'button', class: 'ab-talk-launch', 'aria-haspopup': 'dialog', 'aria-expanded': 'false' },
    [launchBot, el('span', { class: 'ab-talk-label', text: L.open })]);
  var panel = el('div', { class: 'ab-talk-panel', role: 'dialog', 'aria-modal': 'false', 'aria-label': L.open, hidden: '' });
  var root = el('div', { class: 'ab-talk', lang: mm ? 'my' : 'en' }, [panel, launcher]);
  document.body.appendChild(root);

  /* The launcher robot's eyes follow the mouse or the visitor's finger anywhere on the page. */
  (function followEyes() {
    var pupils = launchBot.querySelector('.ab-bot-pupils');
    var tx = 0, ty = 0, cx = 0, cy = 0, raf = 0, idle = 0;
    function aim(x, y) {
      var r = launchBot.getBoundingClientRect();
      var dx = x - (r.left + r.width / 2), dy = y - (r.top + r.height * 0.47);
      var d = Math.sqrt(dx * dx + dy * dy) || 1;
      var reach = Math.min(1, d / 160) * 2.6;
      tx = dx / d * reach; ty = dy / d * reach * 0.85;
      launchBot.classList.add('watching');
      clearTimeout(idle);
      idle = setTimeout(function () { tx = 0; ty = 0; launchBot.classList.remove('watching'); kick(); }, 3500);
      kick();
    }
    function kick() { if (!raf) raf = requestAnimationFrame(step); }
    function step() {
      raf = 0;
      var k = calm ? 1 : 0.25;
      cx += (tx - cx) * k; cy += (ty - cy) * k;
      pupils.setAttribute('transform', 'translate(' + cx.toFixed(2) + ' ' + cy.toFixed(2) + ')');
      if (Math.abs(tx - cx) > 0.02 || Math.abs(ty - cy) > 0.02) kick();
    }
    function onPoint(e) { if (!root.classList.contains('open')) aim(e.clientX, e.clientY); }
    window.addEventListener('pointermove', onPoint, { passive: true });
    window.addEventListener('pointerdown', onPoint, { passive: true });
    window.addEventListener('touchmove', function (e) {
      var p = e.touches && e.touches[0];
      if (p) onPoint(p);
    }, { passive: true });
  })();

  function personIcon() {
    var s = el('span', { class: 'ab-talk-num', 'aria-hidden': 'true' });
    s.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" focusable="false"><circle cx="12" cy="8" r="4" fill="currentColor"/>' +
      '<path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7" fill="currentColor"/></svg>';
    return s;
  }

  var headBot = null;
  function botMood(mood) {
    if (!headBot) return;
    headBot.classList.remove('thinking', 'happy');
    if (mood) headBot.classList.add(mood);
    if (mood === 'happy') setTimeout(function () { headBot && headBot.classList.remove('happy'); }, 1800);
  }

  function header(titleText, showBack) {
    headBot = showBack === 'chat' ? robot('ab-bot-head-icon') : null;
    return el('div', { class: 'ab-talk-head' }, [
      showBack ? el('button', { type: 'button', class: 'ab-talk-icon', 'aria-label': L.back, onclick: showMenu, text: '‹' }) : null,
      headBot,
      el('strong', { text: titleText }),
      showBack === 'chat' ? el('button', { type: 'button', class: 'ab-talk-link', onclick: restart, text: L.restart }) : null,
      el('button', { type: 'button', class: 'ab-talk-icon', 'aria-label': L.close, onclick: close, text: '×' })
    ]);
  }

  function showMenu() {
    panel.innerHTML = '';
    panel.classList.remove('chat');
    var aiBtn = el('button', { type: 'button', class: 'ab-talk-choice', onclick: showChat }, [
      robot('ab-bot-choice'),
      el('span', null, [el('b', { text: L.aiTab }), el('small', { text: L.aiSub })])
    ]);
    if (apiOk === false) aiBtn.disabled = true;
    panel.appendChild(header(L.title));
    panel.appendChild(el('div', { class: 'ab-talk-body' }, [
      aiBtn,
      el('button', { type: 'button', class: 'ab-talk-choice', onclick: showHuman }, [
        personIcon(),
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

  /* ---------- the student's plan (collected by the AI from their own messages) ---------- */
  function planItems() {
    return PROFILE_ORDER.filter(function (k) { return profile[k]; });
  }
  function planText() {
    return planItems().map(function (k) { return L.fields[k] + ': ' + profile[k]; }).join('\n');
  }

  function planCard() {
    if (!planItems().length) return null;
    var copyBtn = el('button', { type: 'button', class: 'ab-talk-contact', text: L.copy });
    copyBtn.addEventListener('click', function () {
      var done = function () { copyBtn.textContent = L.copied; };
      if (navigator.clipboard) navigator.clipboard.writeText(planText()).then(done, function () {});
    });
    return el('div', { class: 'ab-talk-plan-card' }, [
      el('b', { text: L.plan }),
      el('p', { class: 'ab-talk-intro', text: L.planIntro }),
      el('pre', { text: planText() }),
      copyBtn
    ]);
  }

  function showHuman() {
    panel.innerHTML = '';
    panel.classList.remove('chat');
    panel.appendChild(header(L.humanTab, true));
    panel.appendChild(el('div', { class: 'ab-talk-body' }, [planCard(), el('p', { class: 'ab-talk-intro', text: L.humanIntro }), contactLinks()]));
  }

  var log, input, sendBtn, planBar;
  function renderPlanBar() {
    if (!planBar) return;
    var items = planItems();
    planBar.hidden = items.length < 2;
    planBar.textContent = '';
    if (planBar.hidden) return;
    planBar.appendChild(el('span', { class: 'ab-talk-plan-text', text: '📋 ' + L.plan + ': ' + items.map(function (k) { return profile[k]; }).join(' · ') }));
    planBar.appendChild(el('button', { type: 'button', class: 'ab-talk-plan-cta', onclick: showHuman, text: L.planCta }));
  }

  /* Tappable question chips. Clicking one asks it. */
  function chips(list, title) {
    clearChips();
    list = (list || []).filter(function (s) { return s && s.q; });
    if (!list.length) return;
    var box = el('div', { class: 'ab-talk-chips' }, [el('small', { text: title })]);
    list.forEach(function (s) {
      box.appendChild(el('button', { type: 'button', class: 'ab-talk-chip', text: s.q, onclick: function () { ask(s.q, s.id); } }));
    });
    log.appendChild(box);
    follow(box);
  }
  function clearChips() {
    if (!log) return;
    Array.prototype.forEach.call(log.querySelectorAll('.ab-talk-chips'), function (n) { n.remove(); });
  }
  function markSeen(id) {
    if (!id || seen.indexOf(id) !== -1) return;
    seen.push(id);
    store('abtrow-ai-seen', seen.slice(-60));
  }

  function showChat() {
    panel.innerHTML = '';
    panel.classList.add('chat');
    panel.appendChild(header(L.aiTab, 'chat'));
    log = el('div', { class: 'ab-talk-log', 'aria-live': 'polite' });
    input = el('textarea', { rows: '2', maxlength: '800', placeholder: L.placeholder, 'aria-label': L.placeholder });
    sendBtn = el('button', { type: 'submit', class: 'ab-talk-send', text: L.send });
    planBar = el('div', { class: 'ab-talk-plan', hidden: '' });
    var form = el('form', { class: 'ab-talk-form', onsubmit: function (e) { e.preventDefault(); send(); } }, [input, sendBtn]);
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); send(); }
    });
    panel.appendChild(log);
    panel.appendChild(planBar);
    panel.appendChild(form);
    panel.appendChild(el('p', { class: 'ab-talk-note', text: L.note }));
    bubble('assistant', L.hello);
    history.forEach(function (m) { bubble(m.role, m.content, m.sources, m.handoff); });
    renderPlanBar();
    var last = history[history.length - 1];
    if (!history.length) chips(starters, L.popular);
    else if (last && last.suggestions) chips(last.suggestions, L.more);
    input.focus();
  }

  function ask(q, id) {
    if (busy) return;
    markSeen(id);
    input.value = q;
    send();
  }

  /* ---------- message formatting: paragraphs, "- " lists, **bold**, links (DOM only, no innerHTML) ---------- */
  function inline(parent, text) {
    var re = /(\*\*[^*]+\*\*|https?:\/\/[^\s)<>]+)/g, last = 0, m;
    while ((m = re.exec(text))) {
      if (m.index > last) parent.appendChild(document.createTextNode(text.slice(last, m.index)));
      var tok = m[0];
      if (tok.slice(0, 2) === '**') parent.appendChild(el('b', { text: tok.slice(2, -2) }));
      else {
        var url = tok.replace(/[.,;:!?]+$/, '');
        parent.appendChild(el('a', { href: url, target: '_blank', rel: 'noopener noreferrer', text: url }));
        if (url.length < tok.length) parent.appendChild(document.createTextNode(tok.slice(url.length)));
      }
      last = m.index + tok.length;
    }
    if (last < text.length) parent.appendChild(document.createTextNode(text.slice(last)));
  }

  function format(box, text) {
    box.textContent = '';
    String(text).split(/\n{2,}/).forEach(function (block) {
      var list = null, p = null;
      block.split('\n').forEach(function (line) {
        var item = line.match(/^\s*(?:[-•*]|\d+[.)])\s+(.*)$/);
        if (item) {
          p = null;
          if (!list) { list = el(/^\s*\d/.test(line) ? 'ol' : 'ul'); box.appendChild(list); }
          var li = el('li'); inline(li, item[1]); list.appendChild(li);
        } else if (line.trim()) {
          list = null;
          if (p) p.appendChild(el('br')); else { p = el('p'); box.appendChild(p); }
          inline(p, line.trim());
        }
      });
    });
  }

  /* Keep the start of a new reply in view: follow it while it grows, never scroll past its top. */
  function follow(b) {
    var target = Math.min(b.offsetTop - 10, log.scrollHeight - log.clientHeight);
    if (target > log.scrollTop) log.scrollTop = target;
  }

  function extras(b, sources, handoff) {
    if (sources && sources.length) {
      var s = el('div', { class: 'ab-talk-src' }, [el('span', { text: L.sources + ': ' })]);
      sources.forEach(function (src, i) {
        if (i) s.appendChild(document.createTextNode(' · '));
        s.appendChild(el('a', { href: src.url, text: src.title }));
      });
      b.appendChild(s);
    }
    if (handoff) b.appendChild(el('button', { type: 'button', class: 'ab-talk-link', onclick: showHuman, text: L.handoff }));
  }

  function bubble(role, text, sources, handoff, animate) {
    var b = el('div', { class: 'ab-talk-msg ' + (role === 'user' ? 'me' : 'bot') });
    var box = el('div', { class: 'ab-talk-text' });
    b.appendChild(box);
    log.appendChild(b);
    if (!animate || calm) {
      format(box, text);
      extras(b, sources, handoff);
      if (role === 'user' || !animate) log.scrollTop = log.scrollHeight; else follow(b);
      return Promise.resolve(b);
    }
    /* Reveal the reply word by word (about 1–1.5 s in total) so it reads like a conversation. */
    var words = String(text).split(/(\s+)/), shown = 0;
    var perTick = Math.max(2, Math.ceil(words.length / 55));
    b.classList.add('typing');
    return new Promise(function (done) {
      (function tick() {
        shown = Math.min(words.length, shown + perTick);
        format(box, words.slice(0, shown).join(''));
        follow(b);
        if (shown < words.length) return setTimeout(tick, 24);
        b.classList.remove('typing');
        extras(b, sources, handoff);
        follow(b);
        done(b);
      })();
    });
  }

  function typingDots() {
    var b = el('div', { class: 'ab-talk-msg bot wait', role: 'status' }, [
      el('span', { class: 'ab-talk-dots', 'aria-hidden': 'true' }, [el('i'), el('i'), el('i')]),
      el('span', { class: 'ab-talk-sr', text: L.thinking })
    ]);
    log.appendChild(b);
    log.scrollTop = log.scrollHeight;
    return b;
  }

  function restart() {
    history = []; profile = {}; seen = [];
    store('abtrow-ai-chat', history);
    store('abtrow-ai-profile', profile);
    store('abtrow-ai-seen', seen);
    showChat();
  }

  function setProfile(p) {
    if (!p || typeof p !== 'object') return;
    PROFILE_ORDER.forEach(function (k) {
      if (typeof p[k] === 'string' && p[k].trim()) profile[k] = p[k].trim().slice(0, 60);
    });
    store('abtrow-ai-profile', profile);
    renderPlanBar();
  }

  function send() {
    var q = (input.value || '').trim();
    if (!q || busy) return;
    var turns = history.filter(function (m) { return m.role === 'user'; }).length;
    if (turns >= MAX_TURNS) { bubble('assistant', L.limit, null, true); return; }
    input.value = '';
    clearChips();
    history.push({ role: 'user', content: q });
    bubble('user', q);
    var wait = typingDots();
    botMood('thinking');
    busy = true; sendBtn.disabled = true;

    fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        lang: mm ? 'my' : 'en',
        page: location.pathname,
        profile: profile,
        seen: seen.slice(-60),
        messages: history.slice(-10).map(function (m) { return { role: m.role, content: m.content }; })
      })
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (d) {
        if (!r.ok || !d.reply) throw new Error(d.error || 'HTTP ' + r.status);
        return d;
      });
    }).then(function (d) {
      wait.remove();
      var m = { role: 'assistant', content: d.reply, sources: d.sources || [], handoff: !!d.handoff,
                suggestions: (d.suggestions || []).slice(0, 3) };
      history.push(m);
      store('abtrow-ai-chat', history);
      markSeen(d.matched);
      botMood('happy');
      return bubble(m.role, m.content, m.sources, m.handoff, true).then(function () {
        setProfile(d.profile);
        m.suggestions.forEach(function (s) { markSeen(s.id); });
        chips(m.suggestions, L.more);
      });
    }, function () {
      wait.remove();
      history.pop();
      botMood('');
      return bubble('assistant', L.error, null, true, true);
    }).then(function () {
      busy = false; sendBtn.disabled = false; input.focus();
    });
  }

  /* ---------- open / close ---------- */
  function open() {
    panel.hidden = false;
    launcher.setAttribute('aria-expanded', 'true');
    root.classList.add('open');
    hideTeaser(false);
    showMenu();
    checkApi().then(function () {
      if (apiOk === false && !panel.hidden && panel.querySelector('.ab-talk-choice')) showMenu();
    });
  }

  var apiCheck = null;
  function checkApi() {
    if (!apiCheck) {
      apiCheck = fetch(API + '?lang=' + (mm ? 'my' : 'en'), { method: 'GET' })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (d) { apiOk = !!(d && d.ok); starters = (d && d.starters) || []; })
        .catch(function () { apiOk = false; });
    }
    return apiCheck;
  }

  /* ---------- teaser: after a short while the robot offers a popular question (once per visit) ---------- */
  var teaser = null;
  function showTeaser() {
    if (store('abtrow-ai-teased') || !panel.hidden || history.length || !apiOk || !starters.length) return;
    var pick = starters[Math.floor(Math.random() * Math.min(3, starters.length))];
    var x = el('button', { type: 'button', class: 'ab-talk-teaser-x', 'aria-label': L.dismiss, text: '×',
      onclick: function (e) { e.stopPropagation(); hideTeaser(true); } });
    teaser = el('div', { class: 'ab-talk-teaser', role: 'status' }, [
      x,
      el('b', { text: L.teaserHi }),
      el('span', { text: L.teaserAsk }),
      el('button', { type: 'button', class: 'ab-talk-chip', text: pick.q, onclick: function () {
        open(); showChat(); ask(pick.q, pick.id);
      } })
    ]);
    root.insertBefore(teaser, launcher);
    launchBot.classList.add('happy');
    store('abtrow-ai-teased', true);
  }
  function hideTeaser(byUser) {
    if (!teaser) return;
    teaser.remove();
    teaser = null;
    launchBot.classList.remove('happy');
    if (byUser) launcher.focus();
  }
  setTimeout(function () { checkApi().then(function () { setTimeout(showTeaser, 4000); }); }, 3000);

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
