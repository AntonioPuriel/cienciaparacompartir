// Language toggle (ES/EN/FR). #es, #en or #fr in the URL picks the language; otherwise the last choice, then Spanish.
(function () {
  var root = document.documentElement;
  var buttons = document.querySelectorAll('.lang button');
  function setLang(l) {
    root.setAttribute('data-lang', l);
    root.lang = l;
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.set === l)); });
    try { localStorage.setItem('cpc-lang', l); } catch (e) {}
  }
  buttons.forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.set); }); });
  var langs = ['es', 'en', 'fr'];
  var start = location.hash.slice(1);
  if (langs.indexOf(start) < 0) { try { start = localStorage.getItem('cpc-lang') || 'es'; } catch (e) { start = 'es'; } }
  setLang(langs.indexOf(start) < 0 ? 'es' : start);
})();

// Modo nocturno / claro. El <head> de cada página ya pone data-theme antes de pintar; aquí va el botón sol/luna junto al idioma.
(function () {
  var root = document.documentElement;
  var lang = document.querySelector('.lang');
  if (!lang) return;
  var labels = {
    dark: { es: 'Cambiar a modo claro', en: 'Switch to light mode', fr: 'Passer en mode clair' },
    light: { es: 'Cambiar a modo nocturno', en: 'Switch to dark mode', fr: 'Passer en mode sombre' }
  };
  var btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'theme';
  btn.innerHTML = '<svg class="sun-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg>'
    + '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>';
  function current() { return root.getAttribute('data-theme') === 'light' ? 'light' : 'dark'; }
  function label() {
    var t = labels[current()][root.getAttribute('data-lang')] || labels[current()].es;
    btn.setAttribute('aria-label', t);
    btn.title = t;
  }
  btn.addEventListener('click', function () {
    var t = current() === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', t);
    try { localStorage.setItem('cpc-theme', t); } catch (e) {}
    label();
  });
  document.querySelectorAll('.lang button').forEach(function (b) { b.addEventListener('click', label); });
  var box = document.createElement('div');
  box.className = 'top-right';
  lang.parentNode.insertBefore(box, lang);
  box.appendChild(lang);
  box.appendChild(btn);
  label();
})();

// Botones para guardar la story o las fuentes (solo en páginas de tema).
(function () {
  if (!document.querySelector('img.preview')) return;
  var s = document.createElement('script');
  s.src = document.currentScript ? document.currentScript.src.replace(/lang\.js(\?.*)?$/, 'guardar.js$1') : '../../assets/guardar.js';
  document.body.appendChild(s);
})();
