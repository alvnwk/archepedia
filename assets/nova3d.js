/* =========================================================
   NOVA CORPORATE — glossy interactive 3D scenes (Three.js)
   Nova3D.mount(canvas, variant, opts)
     variants: "pile" · "monolith" · "balloon" · "globe"
   Classic script + dynamic import() so the pages also work
   when opened straight from disk.
   ========================================================= */

(function () {
  "use strict";

  const D2R = Math.PI / 180;
  let libs = null;
  const load = () =>
    libs ||
    (libs = Promise.all([
      import("three"),
      import("three/addons/environments/RoomEnvironment.js"),
      import("three/addons/utils/BufferGeometryUtils.js"),
      import("three/addons/geometries/RoundedBoxGeometry.js"),
    ]).then(([T, R, U, B]) => ({ THREE: T, RoomEnvironment: R.RoomEnvironment, mergeVertices: U.mergeVertices, RoundedBoxGeometry: B.RoundedBoxGeometry })));

  const CHEVRON = [[0, 1.41], [1.96, -0.55], [1.11, -1.4], [0, -0.29], [-1.11, -1.4], [-1.96, -0.55]];

  async function mount(canvas, variant, opts = {}) {
    if (!canvas) return;
    let THREE, RoomEnvironment, mergeVertices, RoundedBoxGeometry;
    try {
      ({ THREE, RoomEnvironment, mergeVertices, RoundedBoxGeometry } = await load());
    } catch (e) {
      console.warn("[Nova3D] Three.js could not be loaded", e);
      return;
    }
    const host = canvas.parentElement;

    /* ---------- Renderer / scene ---------- */
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: "high-performance" });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.0;
    renderer.setClearColor(0x000000, 0);

    const scene = new THREE.Scene();
    const pmrem = new THREE.PMREMGenerator(renderer);
    scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

    const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 100);
    camera.position.set(0, 0, 12);

    const key = new THREE.DirectionalLight(0xffffff, 2.0);
    key.position.set(4, 6, 6);
    scene.add(key);
    const fill = new THREE.DirectionalLight(0xffffff, 0.6);
    fill.position.set(-6, -2, 3);
    scene.add(fill);

    /* ---------- Materials (logo palette) ---------- */
    const M = {
      black: new THREE.MeshPhysicalMaterial({ color: 0x0a0a0b, roughness: 0.16, clearcoat: 1, clearcoatRoughness: 0.04 }),
      white: new THREE.MeshPhysicalMaterial({ color: 0xf2f2f2, roughness: 0.32, clearcoat: 0.7, clearcoatRoughness: 0.1 }),
      grey: new THREE.MeshPhysicalMaterial({ color: 0x8e9096, roughness: 0.55, clearcoat: 0.3 }),
      soft: new THREE.MeshPhysicalMaterial({ color: 0xd9dade, roughness: 0.85, sheen: 1, sheenRoughness: 0.6, sheenColor: new THREE.Color(0xffffff) }),
      chrome: new THREE.MeshPhysicalMaterial({ color: 0xffffff, metalness: 1, roughness: 0.1, clearcoat: 1 }),
    };

    function chevronGeometry(depth = 0.55, bevel = 0.16) {
      const s = new THREE.Shape();
      CHEVRON.forEach(([x, y], i) => (i ? s.lineTo(x * 0.5, y * 0.5) : s.moveTo(x * 0.5, y * 0.5)));
      s.closePath();
      const ext = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel * 0.9, bevelSegments: 10, curveSegments: 1 });
      const plain = new THREE.BufferGeometry();
      plain.setAttribute("position", ext.getAttribute("position"));
      const g = mergeVertices(plain, 1e-4); // shared vertices -> smooth, toy-like bevels
      g.computeVertexNormals();
      g.center();
      return g;
    }

    /* ---------- Pointer (in canvas NDC) ---------- */
    const pointer = new THREE.Vector2(9, 9);
    const pointerSmooth = new THREE.Vector2(0, 0);
    let pointerInside = false;
    window.addEventListener("pointermove", (e) => {
      const r = canvas.getBoundingClientRect();
      pointer.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
      pointerInside = Math.abs(pointer.x) <= 1 && Math.abs(pointer.y) <= 1;
    });

    const root = new THREE.Group();
    scene.add(root);
    let update = () => {};

    /* =====================================================
       PILE — small Nova chevrons that fly in and assemble
       into one giant Nova logo (interactive, scroll-aware)
       ===================================================== */
    if (variant === "pile") {
      const geo = chevronGeometry(0.5, 0.15);
      const G = 2.05; // size of the giant logo
      const poly = CHEVRON.map(([x, y]) => [x * G, y * G + 0.1]);
      const inside = (x, y) => {
        let c = false;
        for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
          const [xi, yi] = poly[i], [xj, yj] = poly[j];
          if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) c = !c;
        }
        return c;
      };
      // targets: two staggered layers of small chevrons filling the giant one
      const targets = [];
      const SX = 0.72, SY = 0.5;
      [[0, 0.18], [0.5, -0.28]].forEach(([shift, z]) => {
        for (let row = 0, y = -3.2; y <= 3.2; y += SY, row++) {
          for (let x = -4.4 + ((row % 2) * SX) / 2 + shift * SX; x <= 4.4; x += SX) {
            if (inside(x, y) && inside(x - 0.22, y) && inside(x + 0.22, y)) targets.push(new THREE.Vector3(x, y, z + (Math.random() - 0.5) * 0.12));
          }
        }
      });
      const mats = [M.white, M.white, M.white, M.grey, M.white, M.black, M.white, M.grey];
      const bodies = targets.map((tg, i) => {
        const mesh = new THREE.Mesh(geo, mats[i % mats.length]);
        const s = 0.33 + Math.random() * 0.05;
        mesh.scale.setScalar(s);
        const a = Math.random() * Math.PI * 2, r = 9 + Math.random() * 7;
        const scatter = new THREE.Vector3(Math.cos(a) * r, Math.sin(a) * r * 0.6, (Math.random() - 0.5) * 8);
        mesh.position.copy(scatter);
        mesh.quaternion.setFromEuler(new THREE.Euler(Math.random() * 6, Math.random() * 6, Math.random() * 6));
        root.add(mesh);
        return {
          mesh,
          target: tg,
          scatter,
          tq: new THREE.Quaternion().setFromEuler(new THREE.Euler((Math.random() - 0.5) * 0.25, (Math.random() - 0.5) * 0.25, (Math.random() - 0.5) * 0.12)),
          v: new THREE.Vector3(),
          delay: 0.2 + (tg.y + 3.2) * 0.12 + Math.random() * 0.5,
        };
      });
      const ray = new THREE.Raycaster();
      const plane = new THREE.Plane(new THREE.Vector3(0, 0, 1), 0);
      const hit = new THREE.Vector3();
      const d = new THREE.Vector3();
      const goal = new THREE.Vector3();
      const axis = new THREE.Vector3();
      const q = new THREE.Quaternion();
      const Z = new THREE.Vector3(0, 0, 1);

      update = (t, dt) => {
        const p = opts.progress ? opts.progress() : 0;
        const spread = Math.min(1, p * 1.6); // scroll breaks the logo apart again
        ray.setFromCamera(pointer, camera);
        const hasHit = pointerInside && ray.ray.intersectPlane(plane, hit);
        for (const b of bodies) {
          const pos = b.mesh.position;
          const armed = t > b.delay ? 1 : 0;
          goal.copy(b.target).lerp(b.scatter, spread);
          goal.y += Math.sin(t * 0.9 + b.target.x * 0.8) * 0.05; // gentle breathing
          // spring toward the goal
          b.v.addScaledVector(d.subVectors(goal, pos), 9 * armed * dt);
          // pointer pushes the small logos away
          if (hasHit) {
            d.subVectors(pos, hit);
            d.z *= 0.3;
            const dist = d.length();
            if (dist < 1.9) b.v.addScaledVector(d.normalize(), (1 - dist / 1.9) * 60 * dt);
          }
          b.v.multiplyScalar(Math.pow(0.02, dt));
          pos.addScaledVector(b.v, dt);
          // orientation: settle upright, tumble while moving
          const speed = b.v.length();
          b.mesh.quaternion.slerp(b.tq, 1 - Math.exp(-(armed ? 3.5 : 0) * dt));
          if (speed > 0.05) {
            axis.crossVectors(Z, b.v).normalize();
            q.setFromAxisAngle(axis, speed * dt * 0.9);
            b.mesh.quaternion.premultiply(q);
          }
        }
        root.rotation.y = pointerSmooth.x * 0.25;
        root.rotation.x = -pointerSmooth.y * 0.15;
      };
    }

    /* =====================================================
       MONOLITH — one large chrome chevron + satellites
       ===================================================== */
    if (variant === "monolith") {
      const big = new THREE.Mesh(chevronGeometry(0.7, 0.2), M.chrome);
      big.scale.setScalar(2.1);
      root.add(big);
      const sats = [];
      const g = chevronGeometry();
      for (let i = 0; i < 9; i++) {
        const m = new THREE.Mesh(g, i % 2 ? M.white : M.black);
        m.scale.setScalar(0.35 + Math.random() * 0.3);
        root.add(m);
        sats.push({ m, r: 4 + Math.random() * 2.5, a: (i / 9) * Math.PI * 2, s: 0.12 + Math.random() * 0.12, y: (Math.random() - 0.5) * 3 });
      }
      update = (t) => {
        const p = opts.progress ? opts.progress() : 0;
        big.rotation.y = t * 0.25 + pointerSmooth.x * 0.6 + p * 2.0;
        big.rotation.x = Math.sin(t * 0.4) * 0.15 - pointerSmooth.y * 0.4;
        big.position.y = Math.sin(t * 0.7) * 0.15;
        sats.forEach((o, i) => {
          const a = o.a + t * o.s;
          o.m.position.set(Math.cos(a) * o.r, o.y + Math.sin(t * 0.6 + i) * 0.3, Math.sin(a) * o.r * 0.6 - 1);
          o.m.rotation.set(t * 0.4 + i, t * 0.3 + i, 0);
        });
        camera.position.z = 13 - p * 2;
      };
    }

    /* =====================================================
       DEVICES — the company's real homepage, shown on a
       floating 3D browser window and phone
       ===================================================== */
    if (variant === "devices") {
      const shots = window.NOVA_SHOTS || {};
      const key = opts.site || "auralys";
      const dark = !!opts.dark;
      const loader = new THREE.TextureLoader();
      const tex = (src) => {
        const t = loader.load(src);
        t.colorSpace = THREE.SRGBColorSpace;
        t.anisotropy = renderer.capabilities.getMaxAnisotropy();
        return t;
      };
      const screenMat = (src) => new THREE.MeshBasicMaterial({ map: tex(src), toneMapped: false });
      const frameMat = dark ? M.black : M.white;

      // browser window
      const browser = new THREE.Group();
      const W = 6.4, H = 4.0, BAR = 0.34;
      const body = new THREE.Mesh(new RoundedBoxGeometry(W + 0.16, H + BAR + 0.16, 0.18, 6, 0.12), frameMat);
      body.position.y = BAR / 2;
      browser.add(body);
      const screen = new THREE.Mesh(new THREE.PlaneGeometry(W, H), screenMat(shots[key + "-desktop"] || "assets/sites/" + key + "-desktop.jpg"));
      screen.position.z = 0.092;
      browser.add(screen);
      const dotG = new THREE.CircleGeometry(0.055, 24);
      [0, 1, 2].forEach((i) => {
        const dot = new THREE.Mesh(dotG, new THREE.MeshBasicMaterial({ color: [0x8e9096, 0xb4b6bb, 0xd0d2d6][i] }));
        dot.position.set(-W / 2 + 0.2 + i * 0.18, H / 2 + BAR / 2, 0.092);
        browser.add(dot);
      });
      const urlBar = new THREE.Mesh(new RoundedBoxGeometry(2.4, 0.18, 0.01, 4, 0.09), new THREE.MeshBasicMaterial({ color: dark ? 0x2a2c31 : 0xe4e6ea }));
      urlBar.position.set(0, H / 2 + BAR / 2, 0.092);
      browser.add(urlBar);
      root.add(browser);

      // phone
      const phone = new THREE.Group();
      const PW = 1.62, PH = 3.5;
      phone.add(new THREE.Mesh(new RoundedBoxGeometry(PW + 0.16, PH + 0.18, 0.2, 8, 0.24), M.black));
      const pscreen = new THREE.Mesh(new THREE.PlaneGeometry(PW, PH), screenMat(shots[key + "-mobile"] || "assets/sites/" + key + "-mobile.jpg"));
      pscreen.position.z = 0.102;
      phone.add(pscreen);
      root.add(phone);

      // a few small Nova chevrons orbiting the devices
      const g = chevronGeometry(0.5, 0.15);
      const bits = [];
      for (let i = 0; i < 7; i++) {
        const m = new THREE.Mesh(g, i % 3 === 0 ? M.black : dark ? M.white : M.grey);
        m.scale.setScalar(0.28 + Math.random() * 0.2);
        root.add(m);
        bits.push({ m, a: (i / 7) * Math.PI * 2, r: 5.4 + Math.random() * 1.4, s: 0.12 + Math.random() * 0.1, y: (Math.random() - 0.5) * 4 });
      }

      update = (t) => {
        const p = opts.progress ? opts.progress() : 0;
        browser.position.set(-1.0, 0.35 + Math.sin(t * 0.6) * 0.08 + p * 0.6, 0);
        browser.rotation.set(-0.06 - pointerSmooth.y * 0.08, 0.28 + pointerSmooth.x * 0.18 - p * 0.3, 0);
        phone.position.set(3.1, -0.55 + Math.sin(t * 0.7 + 1.5) * 0.12 - p * 0.4, 1.4);
        phone.rotation.set(0.05 - pointerSmooth.y * 0.1, -0.32 + pointerSmooth.x * 0.22 + p * 0.3, 0.04);
        bits.forEach((o, i) => {
          const a = o.a + t * o.s;
          o.m.position.set(Math.cos(a) * o.r, o.y + Math.sin(t * 0.5 + i) * 0.2, Math.sin(a) * 1.2 - 3.2);
          o.m.rotation.set(t * 0.3 + i, t * 0.4 + i, 0);
        });
      };
      camera.position.set(0, 0, 13);
    }

    /* ---------- Resize / visibility ---------- */
    function resize() {
      const w = host.clientWidth, h = host.clientHeight;
      if (!w || !h) return;
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      if (opts._onResize) opts._onResize(camera.aspect);
      // keep the subject framed on narrow screens
      const fit = Math.min(1, camera.aspect / 1.2);
      root.scale.setScalar(variant === "pile" ? Math.max(0.42, Math.min(1, camera.aspect / 1.45)) : variant === "devices" ? Math.max(0.42, Math.min(1, camera.aspect / 1.6)) : Math.max(0.62, fit));
    }
    resize();
    new ResizeObserver(resize).observe(host);

    let visible = true;
    new IntersectionObserver((en) => (visible = en[0].isIntersecting), { rootMargin: "100px" }).observe(host);

    const clock = new THREE.Clock();
    function loop() {
      requestAnimationFrame(loop);
      const dt = Math.min(clock.getDelta(), 1 / 30);
      if (!visible || document.hidden) return;
      const t = clock.elapsedTime;
      const target = pointerInside ? pointer : { x: 0, y: 0 };
      pointerSmooth.x += (target.x - pointerSmooth.x) * 0.05;
      pointerSmooth.y += (target.y - pointerSmooth.y) * 0.05;
      update(t, dt);
      renderer.render(scene, camera);
    }
    requestAnimationFrame(loop);
  }

  window.Nova3D = { mount };
})();
