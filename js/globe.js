/* Archè — globe des grandes villes. Projection orthographique (d3-geo), carte Natural Earth (world-atlas). */
(function () {
  var box = document.getElementById("globe"), dataEl = document.getElementById("cities-data");
  if (!box || !dataEl || !window.AG) return;
  var G = window.AG, NS = "http://www.w3.org/2000/svg";
  var cities = JSON.parse(dataEl.textContent);
  var focus = box.dataset.focus || "", L = JSON.parse(box.dataset.ui || "{}");
  var btns = [].slice.call(document.querySelectorAll("[data-city-btn]"));
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var size = 600, base = 290, zoom = 1, rot = [-10, -25, 0], spin = !reduce && !focus, sel = null, anim = null;
  var proj = G.geoOrthographic().translate([size / 2, size / 2]).scale(base).rotate(rot).clipAngle(90).precision(0.4);
  var path = G.geoPath(proj);

  function el(n, a, p) { var x = document.createElementNS(NS, n); for (var k in a) x.setAttribute(k, a[k]); if (p) p.appendChild(x); return x; }
  var svg = el("svg", { viewBox: "0 0 " + size + " " + size, role: "img", "aria-label": box.dataset.label || "" }, box);
  var sphere = el("path", { "class": "gl-sea" }, svg);
  var grat = el("path", { "class": "gl-grat" }, svg);
  var landG = el("g", {}, svg), bord = el("path", { "class": "gl-bord" }, svg), pinG = el("g", {}, svg);
  var countries = [], borders = null, pins = [];

  /* petit encadré qui s'ouvre sur la ville choisie, avec un lien vers sa page */
  var pop = null;
  if (!focus) {
    pop = document.createElement("div"); pop.className = "gl-pop"; pop.hidden = true;
    pop.setAttribute("role", "dialog");
    box.parentNode.appendChild(pop);
    pop.addEventListener("pointerdown", function (ev) { ev.stopPropagation(); });
  }
  function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function openPop(c) {
    if (!pop) return;
    pop.innerHTML = '<button type="button" class="gl-x" aria-label="' + esc(L.close || "Fermer") + '">×</button>'
      + (c.img ? '<img src="' + esc(c.img) + '" alt="" width="240" height="120" loading="lazy">' : "")
      + '<p class="gl-eb">' + esc(c.country) + '</p><p class="gl-pt">' + esc(c.name) + '</p><p class="gl-ps">' + esc(c.short) + '</p>'
      + (c.warn ? '<p class="gl-warn"><span aria-hidden="true">⚠️</span> ' + esc(c.warn) + '</p>' : "")
      + '<a class="btn" href="' + esc(c.url) + '">' + esc(L.read || "Lire la fiche") + '</a>';
    pop.setAttribute("aria-label", c.name);
    pop.querySelector(".gl-x").addEventListener("click", closePop);
    pop.hidden = false; place();
  }
  function closePop() {
    if (!pop || pop.hidden) return;
    pop.hidden = true; sel = null;
    btns.forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
    countries.forEach(function (o) { o.p.classList.remove("on"); });
    history.replaceState(null, "", location.pathname + location.search); draw();
  }
  function place() {
    if (!pop || pop.hidden || !sel) return;
    var o = pins.filter(function (x) { return x.c.id === sel; })[0];
    if (!o || o.g.style.display === "none") { pop.style.visibility = "hidden"; return; }
    pop.style.visibility = "";
    var st = box.parentNode.getBoundingClientRect(), sv = svg.getBoundingClientRect(), k = sv.width / size, xy = proj([o.c.lon, o.c.lat]);
    var x = sv.left - st.left + xy[0] * k, y = sv.top - st.top + xy[1] * k, w = pop.offsetWidth, h = pop.offsetHeight;
    var left, top;
    if (st.width - x - 28 >= w) { left = x + 28; top = Math.max(0, Math.min(st.height - h, y - h / 2)); }
    else { left = Math.max(0, Math.min(st.width - w, x - w / 2)); top = y - h - 18; if (top < 0) top = y + 22; }
    pop.style.left = left + "px"; pop.style.top = top + "px";
  }
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") closePop(); });
  window.addEventListener("resize", place);

  cities.forEach(function (c) {
    var g = el("g", { "class": "gl-pin", tabindex: "0", role: "button", "aria-label": c.name }, pinG);
    el("circle", { r: 22, "class": "gl-hit" }, g);
    el("circle", { r: 11, "class": "gl-halo" }, g);
    el("circle", { r: 5.5, "class": "gl-dot" }, g);
    g.addEventListener("click", function (ev) { ev.stopPropagation(); pick(c.id, true); });
    g.addEventListener("keydown", function (ev) { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); pick(c.id, true); } });
    pins.push({ c: c, g: g });
  });

  function draw() {
    proj.rotate(rot).scale(base * zoom);
    sphere.setAttribute("d", path({ type: "Sphere" }));
    grat.setAttribute("d", path(G.geoGraticule10()));
    countries.forEach(function (o) { o.p.setAttribute("d", path(o.f) || ""); });
    if (borders) bord.setAttribute("d", path(borders) || "");
    var centre = [-rot[0], -rot[1]], w = svg.getBoundingClientRect().width, f = w ? Math.max(1, Math.min(1.8, 420 / w)) : 1;
    pins.forEach(function (o) {
      var ll = [o.c.lon, o.c.lat], vis = G.geoDistance(ll, centre) < Math.PI / 2 - 0.05, xy = proj(ll);
      o.g.style.display = vis ? "" : "none";
      if (vis) o.g.setAttribute("transform", "translate(" + xy[0].toFixed(1) + "," + xy[1].toFixed(1) + ") scale(" + f.toFixed(2) + ")");
      o.g.classList.toggle("on", sel === o.c.id);
    });
    place();
  }

  var last = 0;
  function tick(t) {
    if (spin && !anim) { rot[0] += last ? (t - last) * 0.006 : 0; draw(); }
    last = t;
    if (spin) requestAnimationFrame(tick); else last = 0;
  }
  var spinBtn = document.querySelector("[data-spin]");
  function stop() { spin = false; if (spinBtn) spinBtn.hidden = false; }
  if (spinBtn) {
    spinBtn.hidden = spin;
    spinBtn.addEventListener("click", function () {
      if (spin) return;
      closePop(); spin = true; spinBtn.hidden = true; last = 0; requestAnimationFrame(tick);
    });
  }

  function fly(lon, lat) {
    var a = rot.slice(), b = [-lon, -Math.max(-60, Math.min(60, lat)), 0];
    var d = ((b[0] - a[0]) % 360 + 540) % 360 - 180; b[0] = a[0] + d;
    if (reduce) { rot = b; draw(); return; }
    var t0 = performance.now(), dur = 1100, z0 = zoom, z1 = zoom;
    anim = true;
    (function step(t) {
      var k = Math.min(1, (t - t0) / dur), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
      rot = [a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e, 0]; zoom = z0 + (z1 - z0) * e; draw();
      if (k < 1) requestAnimationFrame(step); else anim = null;
    })(t0);
  }

  function pick(id, move) {
    var c = cities.filter(function (x) { return x.id === id; })[0];
    if (!c) return;
    stop(); sel = id;
    btns.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.cityBtn === id ? "true" : "false"); });
    countries.forEach(function (o) { o.p.classList.toggle("on", String(o.f.id) === c.iso); });
    if (!focus) history.replaceState(null, "", "#" + id);
    if (move) fly(c.lon, c.lat); else { rot = [-c.lon, -Math.max(-60, Math.min(60, c.lat)), 0]; draw(); }
    openPop(c);
  }
  btns.forEach(function (b) { b.addEventListener("click", function () { pick(b.dataset.cityBtn, true); }); });

  /* un doigt (ou la souris) : tourner ; deux doigts : pincer pour zoomer */
  var pts = {}, g0 = null;
  function radiusPx() { return base * zoom * svg.getBoundingClientRect().width / size; }
  function setZoom(z) { zoom = Math.max(1, Math.min(6, z)); }
  function gesture() {
    var ids = Object.keys(pts), p = ids.map(function (i) { return pts[i]; });
    var mx = 0, my = 0; p.forEach(function (q) { mx += q.x / p.length; my += q.y / p.length; });
    var d = p.length > 1 ? Math.hypot(p[0].x - p[1].x, p[0].y - p[1].y) : 0;
    return { n: p.length, x: mx, y: my, d: d, r: rot.slice(), z: zoom };
  }
  svg.addEventListener("pointerdown", function (ev) {
    if (ev.target.closest && ev.target.closest(".gl-pin")) return;
    stop(); pts[ev.pointerId] = { x: ev.clientX, y: ev.clientY };
    try { svg.setPointerCapture(ev.pointerId); } catch (e) {}
    g0 = gesture(); g0.moved = 0; svg.classList.add("drag");
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!pts[ev.pointerId] || !g0) return;
    pts[ev.pointerId] = { x: ev.clientX, y: ev.clientY };
    var g = gesture();
    if (g.n !== g0.n) { g.moved = 99; g0 = g; return; }
    g0.moved = Math.max(g0.moved || 0, Math.hypot(g.x - g0.x, g.y - g0.y));
    if (g.n > 1 && g0.d > 0) setZoom(g0.z * g.d / g0.d);
    var k = 180 / Math.PI / radiusPx();
    rot = [g0.r[0] + (g.x - g0.x) * k, Math.max(-80, Math.min(80, g0.r[1] - (g.y - g0.y) * k)), 0];
    draw();
  });
  function end(ev) {
    if (g0 && Object.keys(pts).length === 1 && (g0.moved || 0) < 5 && ev.type === "pointerup") closePop();
    delete pts[ev.pointerId];
    g0 = Object.keys(pts).length ? gesture() : null;
    if (!g0) svg.classList.remove("drag");
  }
  svg.addEventListener("pointerup", end); svg.addEventListener("pointercancel", end);
  /* pincer sur un pavé tactile ou Ctrl + molette */
  svg.addEventListener("wheel", function (ev) {
    if (!ev.ctrlKey) return;
    ev.preventDefault(); stop(); setZoom(zoom * Math.exp(-ev.deltaY * 0.01)); draw();
  }, { passive: false });
  /* Safari (pavé tactile) */
  var gz = 1;
  svg.addEventListener("gesturestart", function (ev) { ev.preventDefault(); gz = zoom; });
  svg.addEventListener("gesturechange", function (ev) { ev.preventDefault(); if (!Object.keys(pts).length) { stop(); setZoom(gz * ev.scale); draw(); } });

  /* redresser : axe des pôles vertical, équateur à l'horizontale, sans changer la longitude */
  function upright() {
    var a = rot.slice(), b = [a[0], 0, 0];
    if (reduce) { rot = b; draw(); return; }
    var t0 = performance.now(), dur = 700; anim = true;
    (function step(t) {
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      rot = [spin ? rot[0] : a[0], a[1] * (1 - e), 0]; draw();
      if (k < 1) requestAnimationFrame(step); else anim = null;
    })(t0);
  }

  /* zoom par boutons */
  [].slice.call(document.querySelectorAll("[data-zoom]")).forEach(function (b) {
    b.addEventListener("click", function () {
      var z = b.dataset.zoom;
      if (z === "upright") { upright(); return; }
      if (z === "reset") { zoom = 1; } else { setZoom(zoom * (z === "in" ? 1.4 : 1 / 1.4)); }
      stop(); draw();
    });
  });

  /* rotation au clavier quand le globe a le focus */
  svg.setAttribute("tabindex", "0");
  svg.addEventListener("keydown", function (ev) {
    var m = { ArrowLeft: [-8, 0], ArrowRight: [8, 0], ArrowUp: [0, 8], ArrowDown: [0, -8] }[ev.key];
    if (!m || ev.target !== svg) return;
    ev.preventDefault(); stop(); rot = [rot[0] + m[0], Math.max(-80, Math.min(80, rot[1] - m[1])), 0]; draw();
  });

  draw();
  fetch(box.dataset.src).then(function (r) { return r.json(); }).then(function (w) {
    G.feature(w, w.objects.countries).features.forEach(function (f) {
      countries.push({ f: f, p: el("path", { "class": "gl-land" }, landG) });
    });
    borders = G.mesh(w, w.objects.countries, function (a, b) { return a !== b; });
    var h = focus || location.hash.slice(1);
    if (h && cities.some(function (c) { return c.id === h; })) pick(h, !focus); else draw();
    box.classList.add("ready");
    if (spin) requestAnimationFrame(tick);
  });
})();
