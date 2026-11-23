/* =========================================================
   NOVA CORPORATE — interface layer
   ========================================================= */

/* >>> Official websites of the portfolio companies — edit here <<< */
window.NOVA_LINKS = {
  auralys: "https://blog.auralys.app",
  escld: "https://escld.eu",
};

(function () {
  "use strict";

  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

  /* ---------- External links ---------- */
  $$("[data-external]").forEach((a) => {
    const url = window.NOVA_LINKS[a.dataset.external];
    if (!url) return;
    a.href = url;
    a.target = "_blank";
    a.rel = "noopener";
    const label = a.querySelector("[data-url-label]");
    if (label) label.textContent = url.replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, "");
  });

  /* ---------- Smooth scrolling (Lenis, optional) ---------- */
  let lenis = null;
  if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    import("https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.mjs")
      .then(({ default: Lenis }) => {
        lenis = new Lenis({ lerp: 0.09, smoothWheel: true });
        const raf = (time) => { lenis.raf(time); requestAnimationFrame(raf); };
        requestAnimationFrame(raf);
        lenis.on("scroll", onScroll);
      })
      .catch(() => {});
  }

  /* ---------- Menu ---------- */
  $$("[data-menu]").forEach((b) =>
    b.addEventListener("click", () => {
      const open = document.body.classList.toggle("menu-open");
      if (lenis) open ? lenis.stop() : lenis.start();
    })
  );
  $$(".menu a").forEach((a) => a.addEventListener("click", () => {
    document.body.classList.remove("menu-open");
    if (lenis) lenis.start();
  }));

  /* ---------- Reveal ---------- */
  const io = new IntersectionObserver(
    (entries) => entries.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
    }),
    { threshold: 0.12, rootMargin: "0px 0px -6% 0px" }
  );
  $$("[data-reveal], .line-mask").forEach((el) => io.observe(el));

  /* ---------- Scroll-driven bits ---------- */
  const ribbon = $(".ribbon path");
  const ribbonHost = $(".intro");
  const bar = $(".scrollbar i");
  const heroPanel = $("[data-hero-panel]");
  const immersive = $(".immersive");

  window.NovaProgress = {
    hero: () => (heroPanel ? clamp(scrollY / (heroPanel.offsetHeight + 150)) : 0),
    immersive: () => {
      if (!immersive) return 0;
      const r = immersive.getBoundingClientRect();
      return clamp(-r.top / (r.height - innerHeight));
    },
  };

  const header = $(".header");
  const darkZones = $$("[data-dark]");
  function onScroll() {
    if (header) {
      const y = 48;
      header.classList.toggle("on-dark", darkZones.some((el) => { const r = el.getBoundingClientRect(); return r.top < y && r.bottom > y; }));
    }
    const max = document.documentElement.scrollHeight - innerHeight;
    const p = max > 0 ? scrollY / max : 0;
    if (bar) bar.style.top = `${p * (180 - 36)}px`;
    if (ribbon && ribbonHost) {
      const r = ribbonHost.getBoundingClientRect();
      const k = clamp((innerHeight - r.top) / (r.height + innerHeight * 0.4));
      ribbon.style.strokeDashoffset = String(1 - k);
    }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---------- 3D scenes ---------- */
  function mountAll() {
    if (!window.Nova3D) return;
    $$("canvas[data-scene]").forEach((c) => {
      const prog = c.dataset.progress && window.NovaProgress[c.dataset.progress];
      window.Nova3D.mount(c, c.dataset.scene, { progress: prog || null, site: c.dataset.site, dark: c.dataset.dark === "1" });
    });
  }
  if (document.readyState === "complete") mountAll();
  else window.addEventListener("load", mountAll);

  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
})();
