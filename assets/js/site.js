/* Habitar Propiedad Raíz · v2: panel de inmueble, filtros, plano (Leaflet), menú, barra móvil, contadores, paralaje y entradas */
(function () {
  'use strict';
  var D = document, W = window;
  var SCRIPT_BASE = (function () { var s = D.currentScript || D.querySelector('script[src*="site.js"]'); return s ? s.getAttribute('src').replace(/assets\/js\/site\.js.*$/, '') : ''; })();
  var data = W.INMUEBLES || [];
  var byCode = {};
  data.forEach(function (r) { byCode[r.code] = r; });
  var reduced = W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var isPhone = function () { return W.matchMedia('(max-width: 767px)').matches; };
  var WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 1.8a8.2 8.2 0 1 1-4.2 15.3l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 0 1 12 3.8Zm-3.3 4.4c-.2 0-.5 0-.7.3-.3.3-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.2 5 4.3 2.5 1 3 .8 3.5.7.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3l-2-1c-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.6.1a6.7 6.7 0 0 1-3.4-3c-.2-.3 0-.5.2-.7l.5-.6.3-.5v-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6Z"/></svg>';
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------- menú móvil ---------- */
  var menuBtn = D.querySelector('.menu-btn'), links = D.getElementById('links');
  if (menuBtn && links) {
    menuBtn.addEventListener('click', function () {
      var open = links.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', String(open));
      menuBtn.textContent = open ? 'Cerrar' : 'Menú';
      D.body.style.overflow = open ? 'hidden' : '';
    });
    links.addEventListener('click', function (ev) { if (ev.target.tagName === 'A' && links.classList.contains('is-open')) menuBtn.click(); });
  }

  /* ---------- barra móvil ---------- */
  var bar = D.getElementById('wa-bar'), heroEl = D.querySelector('.hero');
  if (bar && heroEl && 'IntersectionObserver' in W) {
    new IntersectionObserver(function (en) {
      var on = !en[0].isIntersecting && isPhone();
      bar.classList.toggle('is-on', on); D.body.classList.toggle('has-bar', on);
    }, { threshold: 0.02 }).observe(heroEl);
  }

  /* ---------- entradas (una sola vez) ---------- */
  var enters = D.querySelectorAll('.rise, .reveal, .card, .hero h1, .hero-photo, .pie .wordmark');
  if ('IntersectionObserver' in W && !reduced) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
    enters.forEach(function (el) { io.observe(el); });
    setTimeout(function () { enters.forEach(function (el) { el.classList.add('in'); }); }, 3000);
  } else {
    enters.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- contadores ---------- */
  function countUp(el) {
    var target = parseInt(String(el.getAttribute('data-count')).replace(/\./g, ''), 10);
    if (!target || reduced) return;
    var small = el.querySelector('small'), suffix = small ? small.outerHTML : '';
    var start = null, dur = 1400;
    function fmt(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min(1, (ts - start) / dur); p = 1 - Math.pow(1 - p, 3);
      el.innerHTML = fmt(Math.round(target * p)) + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in W) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { countUp(en.target); cio.unobserve(en.target); } });
    }, { threshold: 0.4 });
    D.querySelectorAll('[data-count]').forEach(function (el) { cio.observe(el); });
  }

  /* ---------- video del hero: solo en escritorio, sin datos limitados ni movimiento reducido ---------- */
  var heroVideo = D.getElementById('hero-video');
  if (heroVideo && !reduced && !(navigator.connection && navigator.connection.saveData)) {
    var hv = heroVideo.parentNode;
    heroVideo.src = heroVideo.getAttribute('data-src');
    heroVideo.addEventListener('playing', function () { hv.classList.add('is-playing'); }, { once: true });
    heroVideo.addEventListener('error', function () { hv.classList.remove('is-playing'); });
    var hvObs = ('IntersectionObserver' in W) ? new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { var pr = heroVideo.play(); if (pr && pr.catch) pr.catch(function () {}); } else heroVideo.pause(); });
    }, { threshold: .25 }) : null;
    if (hvObs) hvObs.observe(hv); else heroVideo.play().catch(function () {});
  }

  /* ---------- paralaje del hero (transform, rAF) ---------- */
  var heroPhoto = D.getElementById('hero-photo'), heroImg = heroPhoto ? heroPhoto.querySelector('img') : null;
  if (heroImg && !reduced && !heroPhoto.classList.contains('has-video')) {
    var ticking = false;
    function para() {
      var r = heroPhoto.getBoundingClientRect();
      var vh = W.innerHeight;
      if (r.bottom > 0 && r.top < vh) {
        var p = (vh - r.top) / (vh + r.height);          // 0 → 1 mientras cruza la pantalla
        heroImg.style.transform = 'translateY(' + ((p - 0.5) * -18) + '%)';
      }
      ticking = false;
    }
    W.addEventListener('scroll', function () { if (!ticking) { requestAnimationFrame(para); ticking = true; } }, { passive: true });
    para();
  }

  /* ---------- (sin panel: cada inmueble tiene su página) ---------- */
  var current = null;
  function closePanel() {}
  /* ---------- filtros del catálogo ---------- */
  var filtro = { zona: '', tipo: '', max: Infinity };
  var cards = D.querySelectorAll('.card'), cardsWrap = D.getElementById('cards'), conteo = D.getElementById('conteo');
  function applyCards() {
    var n = 0;
    cards.forEach(function (c) {
      var ok = (!filtro.zona || c.getAttribute('data-zona') === filtro.zona) && (!filtro.tipo || c.getAttribute('data-tipo') === filtro.tipo) && (parseInt(c.getAttribute('data-precio'), 10) <= filtro.max);
      c.classList.toggle('is-hidden', !ok); if (ok) n++;
    });
    if (cardsWrap) cardsWrap.classList.toggle('is-empty', n === 0);
    if (conteo) conteo.textContent = n + (n === 1 ? ' inmueble' : ' inmuebles');
    D.querySelectorAll('.catalogo .filtros button').forEach(function (b) {
      var f = b.getAttribute('data-f'), v = b.getAttribute('data-v');
      b.setAttribute('aria-pressed', String(filtro[f] === v && !(f === 'tipo' && v === '' )));
    });
  }
  D.querySelectorAll('.catalogo .filtros button').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-f'), v = b.getAttribute('data-v');
      if (f === 'tipo') { filtro.tipo = (filtro.tipo === v) ? '' : v; } else { filtro.zona = v; if (v === '') filtro.tipo = ''; }
      applyCards();
      if (!reduced) cards.forEach(function (c) { if (!c.classList.contains('is-hidden')) { c.classList.remove('in'); void c.offsetWidth; c.classList.add('in'); } });
    });
  });

  /* presupuesto */
  var rango = D.getElementById('rango'), rangoOut = D.getElementById('rango-out');
  if (rango) {
    function fmtM(v) { return '$' + String(v).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ' millones'; }
    function setRango() {
      var v = parseInt(rango.value, 10), max = parseInt(rango.max, 10), min = parseInt(rango.min, 10);
      filtro.max = v >= max ? Infinity : v * 1000000;
      rango.style.setProperty('--pct', ((v - min) / (max - min) * 100) + '%');
      applyCards();
      var n = D.querySelectorAll('.card:not(.is-hidden)').length;
      rangoOut.innerHTML = 'Hasta ' + fmtM(v) + '<small>' + n + (n === 1 ? ' inmueble' : ' inmuebles') + '</small>';
    }
    rango.addEventListener('input', setRango); setRango();
    D.querySelectorAll('.catalogo .filtros button').forEach(function (b) { b.addEventListener('click', function () { setTimeout(setRango, 0); }); });
  }

  /* fotos que pasan al poner el cursor sobre la tarjeta */
  cards.forEach(function (c) {
    var alts = (c.getAttribute('data-alts') || '').split('|').filter(Boolean), media = c.querySelector('.card-media'), timer = null, idx = -1, imgs = [];
    if (!alts.length || reduced) return;
    function ensure() {
      if (imgs.length) return;
      alts.forEach(function (src) { var im = D.createElement('img'); im.src = src; im.alt = ''; im.className = 'alt'; im.loading = 'lazy'; im.decoding = 'async'; im.width = 900; im.height = 675; media.insertBefore(im, media.querySelector('.card-tipo')); imgs.push(im); });
    }
    function next() { idx = (idx + 1) % (imgs.length + 1); imgs.forEach(function (im, k) { im.classList.toggle('is-on', k === idx - 1); }); }
    c.addEventListener('mouseenter', function () { ensure(); next(); timer = setInterval(next, 900); });
    c.addEventListener('mouseleave', function () { clearInterval(timer); idx = -1; imgs.forEach(function (im) { im.classList.remove('is-on'); }); });
  });

  /* cursor «Ver» */
  var cursor = D.getElementById('cursor');
  if (cursor && W.matchMedia('(hover: hover) and (pointer: fine)').matches && !reduced) {
    var cx = 0, cy = 0, tx = 0, ty = 0, on = false, raf = null;
    function tick() { cx += (tx - cx) * 0.18; cy += (ty - cy) * 0.18; cursor.style.setProperty('--cx', cx.toFixed(1) + 'px'); cursor.style.setProperty('--cy', cy.toFixed(1) + 'px'); raf = (on || Math.abs(tx - cx) > 0.5) ? requestAnimationFrame(tick) : null; }
    D.addEventListener('mousemove', function (ev) { tx = ev.clientX; ty = ev.clientY; if (!raf) raf = requestAnimationFrame(tick); }, { passive: true });
    if (cardsWrap) {
      cardsWrap.addEventListener('mouseenter', function () { on = true; cursor.classList.add('is-on'); if (!raf) raf = requestAnimationFrame(tick); });
      cardsWrap.addEventListener('mouseleave', function () { on = false; cursor.classList.remove('is-on'); });
    }
  }

  /* paralaje de la foto dentro de la palabra «Habitar» */
  var wFoto = D.querySelector('.hero h1 .w-foto .w');
  if (wFoto && !reduced) {
    W.addEventListener('scroll', function () { var y = Math.min(600, W.scrollY); wFoto.style.setProperty('--py', (50 + y / 12) + '%'); }, { passive: true });
  }

  /* ---------- el plano ---------- */
  var map = null, markers = [], mapEl = D.getElementById('map'), fallback = D.getElementById('map-fallback'), mapFicha = D.getElementById('mapa-ficha');
  var mz = '';
  function markerSvg() { return '<svg viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="8"/><line x1="11" y1="0" x2="11" y2="6"/><line x1="11" y1="16" x2="11" y2="22"/><line x1="0" y1="11" x2="6" y2="11"/><line x1="16" y1="11" x2="22" y2="11"/></svg>'; }
  function showMapFicha(code) {
    var r = byCode[code]; if (!r || !mapFicha) return;
    mapFicha.classList.add('is-on');
    mapFicha.innerHTML = '<img src="' + r.fotos[0] + '" alt="' + esc(r.nombre) + '" loading="lazy" decoding="async" width="900" height="675">' +
      '<span class="precio num">' + r.precio + '</span><h3>' + esc(r.nombre) + '</h3><p class="ciudad">' + esc(r.ciudad) + '</p><p class="datos">' + r.datos + '</p>' +
      '<a class="btn" href="' + r.page + '">Ver fotos y ficha</a>';
    markers.forEach(function (m) { m.el.classList.toggle('is-on', m.code === code); });
  }
  function initMap() {
    if (map || !mapEl || !W.L) return;
    if (fallback) fallback.remove();
    map = W.L.map(mapEl, { scrollWheelZoom: false, zoomControl: true, attributionControl: true, tap: true, zoomSnap: 0.25 });
    W.L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>', maxZoom: 18 }).addTo(map);
    if (W.ONE) { map.setView([data[0].lat, data[0].lng], data[0].aprox ? 13 : 15); } else { map.fitBounds(W.L.latLngBounds(data.map(function (r) { return [r.lat, r.lng]; })), { padding: [24, 24], animate: false }); }
    data.forEach(function (r, i) {
      var icon = W.L.divIcon({ className: 'marca-wrap', html: '<button class="marca' + (r.aprox ? ' is-aprox' : '') + '" type="button" aria-label="' + esc(r.nombre) + ', ' + esc(r.ciudad) + ', ' + esc(r.precio) + '">' + markerSvg() + '</button>', iconSize: [44, 44], iconAnchor: [22, 22] });
      var m = W.L.marker([r.lat, r.lng], { icon: icon, keyboard: false }).addTo(map);
      var el = m.getElement().querySelector('.marca');
      markers.push({ code: r.code, marker: m, el: el, r: r });
      setTimeout(function () { el.classList.add('is-in'); }, reduced ? 0 : 120 + i * 70);
      el.addEventListener('click', function (ev) { ev.stopPropagation(); if (W.ONE) { map.setView([r.lat, r.lng], Math.min(17, map.getZoom() + 2), { animate: !reduced }); return; } showMapFicha(r.code); map.panTo([r.lat, r.lng], { animate: !reduced }); });
    });
    map.on('click', function () { markers.forEach(function (m) { m.el.classList.remove('is-on'); }); });
  }
  function visibles() { return markers.filter(function (m) { return !mz || (mz === 'finca' ? m.r.tipo === 'Finca' : m.r.zona === mz); }); }
  function fitAll() {
    var vis = visibles(); if (!map || !vis.length) return;
    map.fitBounds(W.L.latLngBounds(vis.map(function (m) { return [m.r.lat, m.r.lng]; })), { padding: [24, 24], maxZoom: 14, animate: !reduced });
  }
  function applyMap(z) {
    mz = z;
    D.querySelectorAll('.mapa .filtros button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-mz') === z)); });
    if (!map) return;
    markers.forEach(function (m) { if (visibles().indexOf(m) !== -1) m.marker.addTo(map); else map.removeLayer(m.marker); });
    fitAll();
  }
  D.querySelectorAll('.mapa .filtros button').forEach(function (b) { b.addEventListener('click', function () { applyMap(b.getAttribute('data-mz')); }); });
  function loadLeaflet(cb) {
    if (W.L) return cb();
    var base = SCRIPT_BASE;
    var css = D.createElement('link'); css.rel = 'stylesheet'; css.href = base + 'assets/vendor/leaflet.css'; D.head.appendChild(css);
    var s = D.createElement('script'); s.src = base + 'assets/vendor/leaflet.js'; s.onload = cb; D.head.appendChild(s);
  }
  if (mapEl) {
    if ('IntersectionObserver' in W) {
      var mio = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { mio.disconnect(); loadLeaflet(initMap); } }, { rootMargin: '500px 0px' });
      mio.observe(mapEl);
    } else { loadLeaflet(initMap); }
  }
  function gotoCode(code) {
    loadLeaflet(function () {
      initMap(); applyMap('');
      var r = byCode[code]; if (!r) return;
      D.getElementById('plano').scrollIntoView({ behavior: reduced ? 'auto' : 'smooth' });
      map.setView([r.lat, r.lng], 15, { animate: !reduced });
      showMapFicha(code);
    });
  }

  /* ---------- clics delegados ---------- */
  D.addEventListener('click', function (ev) {
    var a = ev.target.closest('a');
    if (!a) return;
    if (a.hasAttribute('data-goto')) { ev.preventDefault(); gotoCode(a.getAttribute('data-goto')); return; }
    if (a.hasAttribute('data-muni') && !W.ONE) {
      ev.preventDefault();
      var muni = a.getAttribute('data-muni');
      loadLeaflet(function () {
        initMap(); applyMap('');
        var pts = data.filter(function (r) { return r.ciudad === muni; });
        if (pts.length) map.fitBounds(W.L.latLngBounds(pts.map(function (r) { return [r.lat, r.lng]; })), { padding: [60, 60], maxZoom: 14, animate: !reduced });
      });
    }
  });
  D.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') { if (links && links.classList.contains('is-open')) menuBtn.click(); }
  });

  // ---------- carrusel de fotos (páginas de detalle) ----------
  var pista = D.getElementById('car-pista');
  if (pista) {
    var slides = [].slice.call(pista.children), carN = D.getElementById('car-n'), minis = [].slice.call(D.querySelectorAll('#car-minis button'));
    var pausaBtn = D.querySelector('.car-pausa'), ci = 0, timer = null, pausado = reduced, enPausaUsuario = reduced, INTERVALO = 4500;
    function anchoSlide() { return pista.clientWidth; }
    function irA(n, instant) {
      n = (n + slides.length) % slides.length;
      pista.scrollTo({ left: n * anchoSlide(), behavior: (instant || reduced) ? 'auto' : 'smooth' });
    }
    function marca(n) {
      if (n === ci) return; ci = n;
      if (carN) carN.textContent = String(n + 1);
      minis.forEach(function (m, k) { if (k === n) m.setAttribute('aria-current', 'true'); else m.removeAttribute('aria-current'); });
      if (minis[n] && minis[n].scrollIntoView) minis[n].scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: reduced ? 'auto' : 'smooth' });
    }
    var st = null;
    pista.addEventListener('scroll', function () {
      clearTimeout(st);
      st = setTimeout(function () { marca(Math.round(pista.scrollLeft / anchoSlide())); }, 80);
    }, { passive: true });
    function arranca() { para(); if (pausado || enPausaUsuario || D.hidden) return; timer = setInterval(function () { irA(ci + 1); }, INTERVALO); }
    function para() { if (timer) { clearInterval(timer); timer = null; } }
    // pausa mientras el cursor, el dedo o el foco están encima; sigue al salir
    pista.addEventListener('pointerenter', function () { pausado = true; para(); });
    pista.addEventListener('pointerleave', function () { pausado = false; arranca(); });
    pista.addEventListener('touchstart', function () { pausado = true; para(); }, { passive: true });
    pista.addEventListener('touchend', function () { pausado = false; setTimeout(arranca, 1500); }, { passive: true });
    pista.addEventListener('focusin', function () { pausado = true; para(); });
    pista.addEventListener('focusout', function () { pausado = false; arranca(); });
    D.addEventListener('visibilitychange', function () { if (D.hidden) para(); else arranca(); });
    pista.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowRight') { ev.preventDefault(); irA(ci + 1); }
      else if (ev.key === 'ArrowLeft') { ev.preventDefault(); irA(ci - 1); }
    });
    D.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-car], [data-ir]');
      if (!b) return;
      if (b.hasAttribute('data-ir')) { irA(parseInt(b.getAttribute('data-ir'), 10)); arranca(); return; }
      var k = b.getAttribute('data-car');
      if (k === 'pausa') {
        enPausaUsuario = !enPausaUsuario;
        pausaBtn.setAttribute('aria-pressed', String(enPausaUsuario));
        pausaBtn.setAttribute('aria-label', enPausaUsuario ? 'Reanudar el paso automático' : 'Pausar el paso automático');
        if (enPausaUsuario) para(); else arranca();
        return;
      }
      irA(ci + (k === 'sig' ? 1 : -1)); arranca();
    });
    // solo pasa solo mientras el carrusel está a la vista
    if ('IntersectionObserver' in W) {
      new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) arranca(); else para(); }); }, { threshold: .4 }).observe(pista);
    } else arranca();
    W.addEventListener('resize', function () { irA(ci, true); });
    if (pausaBtn && reduced) { pausaBtn.setAttribute('aria-pressed', 'true'); pausaBtn.setAttribute('aria-label', 'Reanudar el paso automático'); }
  }

  // ---------- visor de fotos (páginas de detalle) ----------
  var visor = D.getElementById('visor'), fotoLinks = [].slice.call(D.querySelectorAll('.det-galeria .foto-link'));
  if (visor && fotoLinks.length && typeof visor.showModal === 'function') {
    var vImg = D.getElementById('visor-img'), vPie = D.getElementById('visor-pie'), vi = 0, lastFocus = null;
    var srcs = fotoLinks.map(function (a) { return { src: a.getAttribute('href'), alt: a.querySelector('img').getAttribute('alt') || '' }; });
    function muestra(n) {
      vi = (n + srcs.length) % srcs.length;
      vImg.src = srcs[vi].src; vImg.alt = srcs[vi].alt;
      var sl = fotoLinks[vi].closest('.slide'); if (sl) { vImg.style.setProperty('--nw', sl.style.getPropertyValue('--nw')); vImg.style.setProperty('--nh', sl.style.getPropertyValue('--nh')); }
      vPie.textContent = (vi + 1) + ' / ' + srcs.length + ' · ' + srcs[vi].alt;
      var pre = new Image(); pre.src = srcs[(vi + 1) % srcs.length].src;
    }
    function abre(n, origen) {
      lastFocus = origen || D.activeElement; muestra(n);
      visor.showModal(); D.documentElement.style.overflow = 'hidden';
    }
    function cierra() { if (visor.open) visor.close(); }
    visor.addEventListener('close', function () {
      D.documentElement.style.overflow = '';
      var l = fotoLinks[vi]; if (l) { l.focus({ preventScroll: true }); var s = l.closest('.slide'); if (s && s.parentNode.id === 'car-pista') s.parentNode.scrollTo({ left: s.offsetLeft, behavior: 'auto' }); }
      else if (lastFocus && lastFocus.focus) lastFocus.focus();
    });
    fotoLinks.forEach(function (a) { a.addEventListener('click', function (ev) { ev.preventDefault(); abre(parseInt(a.getAttribute('data-n'), 10) || 0, a); }); });
    visor.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-visor]');
      if (b) { var k = b.getAttribute('data-visor'); if (k === 'cerrar') cierra(); else muestra(vi + (k === 'sig' ? 1 : -1)); return; }
      if (ev.target === visor || ev.target.classList.contains('visor-marco')) cierra();  // clic fuera de la foto
    });
    visor.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowRight') { ev.preventDefault(); muestra(vi + 1); }
      else if (ev.key === 'ArrowLeft') { ev.preventDefault(); muestra(vi - 1); }
    });
    // deslizar en el celular
    var tx = null;
    visor.addEventListener('touchstart', function (ev) { tx = ev.touches[0].clientX; }, { passive: true });
    visor.addEventListener('touchend', function (ev) {
      if (tx === null) return; var dx = ev.changedTouches[0].clientX - tx; tx = null;
      if (Math.abs(dx) > 48) muestra(vi + (dx < 0 ? 1 : -1));
    }, { passive: true });
  }
})();
