/* Archè — globe des grandes villes. Projection orthographique (d3-geo), carte Natural Earth (world-atlas). */
(function () {
  var box = document.getElementById("globe"), dataEl = document.getElementById("cities-data");
  if (!box || !dataEl || !window.AG) return;
  var G = window.AG, NS = "http://www.w3.org/2000/svg";
  var cities = JSON.parse(dataEl.textContent);
  var cards = [].slice.call(document.querySelectorAll(".gl-card"));
  var empty = document.querySelector(".gl-empty");
  var btns = [].slice.call(document.querySelectorAll("[data-city-btn]"));
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var size = 600, base = 290, zoom = 1, rot = [-10, -25, 0], spin = !reduce, sel = null, anim = null;
  var proj = G.geoOrthographic().translate([size / 2, size / 2]).scale(base).rotate(rot).clipAngle(90).precision(0.4);
  var path = G.geoPath(proj);

  function el(n, a, p) { var x = document.createElementNS(NS, n); for (var k in a) x.setAttribute(k, a[k]); if (p) p.appendChild(x); return x; }
  var svg = el("svg", { viewBox: "0 0 " + size + " " + size, role: "img", "aria-label": box.dataset.label || "" }, box);
  var sphere = el("path", { "class": "gl-sea" }, svg);
  var grat = el("path", { "class": "gl-grat" }, svg);
  var landG = el("g", {}, svg), bord = el("path", { "class": "gl-bord" }, svg), pinG = el("g", {}, svg);
  var countries = [], borders = null, pins = [];

  cities.forEach(function (c) {
    var g = el("g", { "class": "gl-pin", tabindex: "0", role: "button", "aria-label": c.name }, pinG);
    el("circle", { r: 22, "class": "gl-hit" }, g);
    el("circle", { r: 11, "class": "gl-halo" }, g);
    el("circle", { r: 5.5, "class": "gl-dot" }, g);
    var t = el("text", { x: 10, y: -10, "class": "gl-lab" }, g); t.textContent = c.name;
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
  }

  var last = 0;
  function tick(t) {
    if (spin && !anim) { rot[0] += last ? (t - last) * 0.006 : 0; draw(); }
    last = t;
    if (spin) requestAnimationFrame(tick); else last = 0;
  }
  function stop() { spin = false; }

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
    cards.forEach(function (x) { x.hidden = x.id !== id; });
    if (empty) empty.hidden = true;
    btns.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.cityBtn === id ? "true" : "false"); });
    countries.forEach(function (o) { o.p.classList.toggle("on", String(o.f.id) === c.iso); });
    history.replaceState(null, "", "#" + id);
    if (move) fly(c.lon, c.lat); else draw();
    if (move && window.innerWidth < 900) { var card = document.getElementById(id); if (card) card.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" }); }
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
    g0 = gesture(); svg.classList.add("drag");
  });
  svg.addEventListener("pointermove", function (ev) {
    if (!pts[ev.pointerId] || !g0) return;
    pts[ev.pointerId] = { x: ev.clientX, y: ev.clientY };
    var g = gesture();
    if (g.n !== g0.n) { g0 = g; return; }
    if (g.n > 1 && g0.d > 0) setZoom(g0.z * g.d / g0.d);
    var k = 180 / Math.PI / radiusPx();
    rot = [g0.r[0] + (g.x - g0.x) * k, Math.max(-80, Math.min(80, g0.r[1] - (g.y - g0.y) * k)), 0];
    draw();
  });
  function end(ev) {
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

  /* zoom par boutons */
  [].slice.call(document.querySelectorAll("[data-zoom]")).forEach(function (b) {
    b.addEventListener("click", function () {
      var z = b.dataset.zoom;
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
    var h = location.hash.slice(1);
    if (h && cities.some(function (c) { return c.id === h; })) pick(h, true); else draw();
    box.classList.add("ready");
    if (spin) requestAnimationFrame(tick);
  });
  if (empty) empty.hidden = false;
  cards.forEach(function (x) { x.hidden = true; });
})();
