<!DOCTYPE html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=1080, height=1920">
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face { font-family: Montserrat; src: url("assets/fonts/Montserrat[wght].ttf"); font-weight: 100 900; }
      @font-face { font-family: Playfair; src: url("assets/fonts/PlayfairDisplay-Italic.ttf"); font-style: italic; font-weight: 400 900; }
      @font-face { font-family: Vibes; src: url("assets/fonts/GreatVibes-Regular.ttf"); }
      :root { --green: #8FD694; --cream: #FFF8EE; --off: #F9F8F4; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      .layer { position: absolute; inset: 0; pointer-events: none; }
      #cam { position: absolute; inset: 0; transform-origin: 52% 28%; }
      .shot { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }
      #topdim { background: linear-gradient(180deg, rgba(8,14,10,.62) 0%, rgba(8,14,10,.42) 13%, rgba(8,14,10,0) 25%); opacity: 0; }

      /* carrossel das campanhas (atrás dele) */
      .cc { position: absolute; top: 470px; left: 0; width: 400px; height: 566px; border-radius: 30px; padding: 10px; opacity: 0;
            background: rgba(255,255,255,.2); border: 1.5px solid rgba(255,255,255,.65);
            backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
            box-shadow: 0 34px 80px rgba(0,0,0,.4), inset 0 1px 0 rgba(255,255,255,.7); }
      .cc .cimg { width: 100%; height: 100%; border-radius: 22px; background-size: cover; background-position: top center; }

      /* selo do Portobello */
      .badge { position: absolute; left: 50%; width: 200px; margin-left: -100px; padding: 14px 16px 12px; border-radius: 30px; opacity: 0;
               background: rgba(255,255,255,.92); border: 1.5px solid rgba(255,255,255,1);
               box-shadow: 0 18px 50px rgba(0,0,0,.35); }
      .badge .bimg { width: 100%; aspect-ratio: 680 / 580; background: url(assets/logo-portobello.png) center / contain no-repeat; }

      /* palavras-chave */
      .kw { position: absolute; left: 0; right: 0; text-align: center; opacity: 0; visibility: hidden; }
      .kl { white-space: nowrap; line-height: .95; display: flex; justify-content: center; align-items: baseline; }
      .kl.sans, .kl.script { display: block; }
      .ch { display: inline-block; }
      .sans { font-family: Montserrat; font-weight: 900; letter-spacing: -.035em; color: #fff; text-shadow: 0 8px 34px rgba(0,0,0,.45); }
      .script { font-family: Vibes; color: var(--green); text-shadow: 0 5px 22px rgba(0,0,0,.55); line-height: 1.05; }
      .under { margin-top: -30px; }

      /* pílula com o nome */
      .pill { position: absolute; left: 50%; transform: translateX(-50%); top: 1235px; display: flex; align-items: center; gap: 14px;
              padding: 14px 30px 14px 22px; border-radius: 999px; white-space: nowrap; opacity: 0;
              background: rgba(14,20,16,.42); border: 1px solid rgba(255,255,255,.4);
              backdrop-filter: blur(16px) saturate(140%); -webkit-backdrop-filter: blur(16px) saturate(140%); }
      .pill .nm { font: 700 36px/1 Montserrat; color: #fff; }
      .pill .role { font: italic 600 32px/1 Playfair; color: var(--green); }
      .pill .dot { width: 12px; height: 12px; border-radius: 50%; background: var(--green); box-shadow: 0 0 0 5px rgba(143,214,148,.25); }

      /* legenda (referência reel-ref-04): sans bold branca + ênfase em itálico verde */
      .cap { position: absolute; left: 110px; right: 110px; top: 1060px; text-align: center; }
      .cw { display: inline-block; opacity: 0; margin: 0 .12em; font: 800 56px/1.06 Montserrat; letter-spacing: -.035em; color: #fff;
            text-shadow: 0 3px 16px rgba(0,0,0,.5), 0 0 2px rgba(0,0,0,.35); }
      .cw.em { font: italic 700 64px/1 Playfair; letter-spacing: -.01em; color: var(--green); }

      /* fechamento com a logo */
      #endbg { background: var(--off); opacity: 0; }
      #endlogo { position: absolute; left: 50%; top: 760px; width: 500px; margin-left: -250px; opacity: 0; }
      #endline { position: absolute; left: 50%; top: 1240px; width: 0; height: 2px; margin-left: 0; background: #B5262A; opacity: .8; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{DUR}}" data-width="1080" data-height="1920" data-motion-blur="on">

      <div id="cam">
        <video id="vb" class="clip shot grade" {{GRADE}} src="assets/lino.mp4" muted data-volume="0" data-start="0" data-duration="{{VDUR}}" data-media-start="0" data-track-index="1"></video>
        <div id="behind" class="clip layer" data-start="0" data-duration="{{DUR}}" data-track-index="2" data-layout-allow-overflow data-layout-allow-occlusion data-layout-allow-overlap>
          <div id="topdim" class="layer"></div>
{{CAROUSEL}}
{{BADGES}}
{{KW_BEHIND}}
        </div>
        <video id="mb" class="clip shot grade" {{GRADE}} src="assets/lino_matte.webm" muted data-volume="0" data-start="0" data-duration="{{VDUR}}" data-media-start="0" data-track-index="3"></video>
      </div>

      <div id="front" class="clip layer" data-start="0" data-duration="{{DUR}}" data-track-index="4" data-layout-allow-overflow data-layout-allow-occlusion data-layout-allow-overlap>
{{KW_FRONT}}
        <div id="nm" class="pill"><span class="dot"></span><span class="nm">Dr. Lino</span><span class="role">médico</span></div>
{{CAPS}}
        <div id="endbg" class="layer"></div>
        <img id="endlogo" src="assets/logo-drlino-2x.png" alt="Dr. Lino Centro Médico">
      </div>

      <audio id="voz" src="assets/voz.wav" data-start="0" data-duration="{{VDUR}}" data-volume="1"></audio>
      <audio id="mus" src="assets/musica.wav" data-start="0" data-duration="{{DUR}}" data-volume="1"></audio>
      <audio id="sfx" src="assets/sfx/sfx.wav" data-start="0" data-duration="{{DUR}}" data-volume="1"></audio>
    </div>

    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true, defaults: { immediateRender: false } });
      const q = (s) => document.querySelector(s), qa = (s) => document.querySelectorAll(s);
      gsap.set(".cc", { transformPerspective: 1400 });

      function dim(a, b) {
        tl.to("#topdim", { opacity: 1, duration: 0.3, ease: "sine.out" }, Math.max(0, a - 0.05));
        tl.to("#topdim", { opacity: 0, duration: 0.35, ease: "sine.in" }, b - 0.25);
      }

      // palavra-chave: letra a letra; as "behind" sobem de trás da cabeça e param ACIMA dela (nunca tapadas)
      function kw(sel, a, b, layer, rise, first) {
        const el = q(sel), rows = el.querySelectorAll(".kl");
        if (first) gsap.set(el, { autoAlpha: 1 }); else tl.set(el, { autoAlpha: 1 }, a);
        let t = a + 0.05;
        rows.forEach((r, j) => {
          const ch = r.querySelectorAll(".ch");
          if (layer === "behind" && !first) tl.fromTo(r, { y: rise }, { y: 0, duration: 0.8, ease: "expo.out" }, a + j * 0.12);
          if (first) { gsap.set(r.querySelectorAll(".sans .ch"), { opacity: 1 });
            tl.fromTo(r.querySelectorAll(".script .ch"), { opacity: 0, yPercent: 70 }, { opacity: 1, yPercent: 0, duration: 0.3, ease: "power3.out", stagger: 0.04 }, 0.5); }
          else tl.fromTo(ch, { opacity: 0, yPercent: 70 }, { opacity: 1, yPercent: 0, duration: 0.3, ease: "power3.out", stagger: 0.034 }, t);
          t += 0.1 + ch.length * 0.034;
        });
        tl.to(el, { y: -40, opacity: 0, filter: "blur(10px)", duration: 0.28, ease: "power2.in" }, b - 0.28);
      }

      // selo do Portobello: sobe de trás da cabeça e fica no alto
      function badge(sel, a, b, top, rise) {
        tl.fromTo(sel, { y: rise, opacity: 1, scale: 0.8 }, { y: 0, scale: 1, opacity: 1, duration: 0.9, ease: "expo.out" }, a);
        tl.to(sel, { y: -10, duration: b - a - 1.25, ease: "sine.inOut" }, a + 0.9);
        tl.to(sel, { y: -60, opacity: 0, scale: 0.9, duration: 0.35, ease: "power2.in" }, b - 0.35);
      }

      // carrossel: cards passam da direita para a esquerda numa tela curva, atrás dele
      function card(sel, t0, d) {
        tl.fromTo(sel, { x: 1180, rotationY: -38, z: -120, opacity: 1 },
                       { x: -500, rotationY: 38, z: -120, opacity: 1, duration: d, ease: "none" }, t0);
        tl.fromTo(sel, { scale: 0.86 }, { scale: 1.0, duration: d / 2, ease: "sine.out", yoyo: true, repeat: 1 }, t0);
        tl.set(sel, { opacity: 0 }, t0 + d);
      }

      function pill(a, b) {
        tl.fromTo("#nm", { opacity: 0, y: 24, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, a);
        tl.to("#nm", { opacity: 0, y: 12, duration: 0.3, ease: "power2.in" }, b - 0.3);
      }

      // câmera: troca de enquadramento em cada corte seco (jump cut) + empurrão lento
      function cam(cuts, end) {
        let s = 1.0, t = 0;
        tl.fromTo("#cam", { scale: 1.0 }, { scale: 1.03, duration: cuts[0], ease: "none", immediateRender: true }, 0);
        cuts.forEach((c, i) => {
          const z = i % 2 === 0 ? 1.075 : 1.0;
          const n = i + 1 < cuts.length ? cuts[i + 1] : end;
          tl.set("#cam", { scale: z }, c);
          tl.to("#cam", { scale: z + 0.025, duration: n - c, ease: "none" }, c);
        });
      }

      // legendas: palavra entra quando é falada (pulinho)
      qa(".cap").forEach((c) => {
        const s = +c.dataset.s, e = +c.dataset.e;
        tl.set(c, { autoAlpha: 1 }, s - 0.02);
        c.querySelectorAll(".cw").forEach((w) => tl.fromTo(w, { opacity: 0, y: 14, scale: 0.88 }, { opacity: 1, y: 0, scale: 1, duration: 0.16, ease: "back.out(2)" }, +w.dataset.s));
        tl.set(c, { autoAlpha: 0 }, e);
      });
      gsap.set(".cap", { autoAlpha: 0 });

      // fechamento: esmaece para o off-white e a logo oficial aparece
      function fim(a, D) {
        tl.fromTo("#endbg", { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power2.inOut" }, a);
        tl.fromTo("#endlogo", { opacity: 0, scale: 0.86, y: 20, filter: "blur(8px)" }, { opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "expo.out" }, a + 0.5);
        tl.to("#endlogo", { scale: 1.03, duration: D - a - 1.4, ease: "none" }, a + 1.4);
      }

      {{JS}}

      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
