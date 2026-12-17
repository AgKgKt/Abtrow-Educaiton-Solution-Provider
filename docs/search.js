/* Universities search: filters /data/institutions.json by text, country, level and subject. */
(function () {
  var list = document.querySelector('.ulist'), form = document.querySelector('.usearch');
  if (!list || !form) return;
  var my = list.dataset.lang === 'my', home = my ? '/my/' : '/';
  var count = document.querySelector('.ucount');
  var MYD = '၀၁၂၃၄၅၆၇၈၉';
  function n(x) { return my ? String(x).replace(/\d/g, function (d) { return MYD[d]; }) : String(x); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function norm(s) { return String(s).toLowerCase().normalize('NFKD').replace(/[̀-ͯ]/g, ''); }

  fetch('/data/institutions.json').then(function (r) { return r.json(); }).then(function (data) {
    var label = function (arr) { var o = {}; arr.forEach(function (x) { o[x.key] = my ? x.my : x.en; }); return o; };
    var C = label(data.countries), L = label(data.levels), S = label(data.subjects);
    var both = {}; data.countries.concat(data.levels, data.subjects).forEach(function (x) { both[x.key] = x.en + ' ' + x.my; });
    var rows = data.institutions.map(function (u) {
      u.hay = norm([u.name, u.city, u.programmes.join(' '), both[u.country]].concat(u.levels.map(function (k) { return both[k]; }),
        u.subjects.map(function (k) { return both[k]; })).join(' '));
      return u;
    });

    var params = new URLSearchParams(location.search);
    ['q', 'country', 'level', 'subject'].forEach(function (k) { if (params.get(k) && form.elements[k]) form.elements[k].value = params.get(k); });

    function card(u) {
      var progs = u.programmes.slice(0, 4).map(esc).join(' · ') + (u.programmes.length > 4 ? ' · +' + n(u.programmes.length - 4) : '');
      return '<article><div class="place">' + esc(C[u.country]) + (u.city ? ' · ' + esc(u.city) : '') + '</div>'
        + '<h3><a href="' + home + esc(u.profile) + '">' + esc(u.name) + '</a></h3>'
        + (progs ? '<p>' + progs + '</p>' : '')
        + '<div class="tags">' + u.levels.map(function (k) { return '<span>' + esc(L[k]) + '</span>'; }).join('')
        + u.subjects.map(function (k) { return '<span class="s">' + esc(S[k]) + '</span>'; }).join('') + '</div>'
        + '<div class="links"><a href="' + home + esc(u.profile) + '">' + esc(list.dataset.lProfile) + '</a>'
        + '<a href="' + home + 'contact/?country=' + encodeURIComponent(u.country) + '#enquiry">' + esc(list.dataset.lAsk) + '</a></div></article>';
    }

    function run() {
      var q = norm(form.elements.q.value.trim()), f = {};
      ['country', 'level', 'subject'].forEach(function (k) { f[k] = form.elements[k].value; });
      var words = q ? q.split(/\s+/) : [];
      var hits = rows.filter(function (u) {
        return (!f.country || u.country === f.country) && (!f.level || u.levels.indexOf(f.level) > -1)
          && (!f.subject || u.subjects.indexOf(f.subject) > -1)
          && words.every(function (w) { return u.hay.indexOf(w) > -1; });
      });
      count.textContent = list.dataset.lCount.replace('{n}', n(hits.length));
      list.innerHTML = hits.length ? hits.map(card).join('') : '<p class="none">' + esc(list.dataset.lNone) + '</p>';
      var p = new URLSearchParams();
      if (form.elements.q.value.trim()) p.set('q', form.elements.q.value.trim());
      Object.keys(f).forEach(function (k) { if (f[k]) p.set(k, f[k]); });
      history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : '') + location.hash);
    }
    form.addEventListener('input', run);
    form.addEventListener('change', run);
    form.addEventListener('reset', function () { setTimeout(run, 0); });
    run();
  }).catch(function () { count.textContent = ''; });
})();
