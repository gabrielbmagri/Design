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
      @font-face { font-family: Berkshire; src: url("assets/fonts/BerkshireSwash-Regular.ttf"); }
      :root { --green: #3C8D40; --dgreen: #1E5222; --red: #C0302B; --cream: #FFF6E6; --gold: #F3D9A4; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      .layer { position: absolute; inset: 0; pointer-events: none; }
      #cam { position: absolute; inset: 0; transform-origin: 50% 50%; }
      .shot { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }
      #vig { background: radial-gradient(ellipse 85% 75% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,.34) 100%); }
      #lowdim { background: linear-gradient(180deg, rgba(0,0,0,0) 62%, rgba(10,14,10,.45) 82%, rgba(10,14,10,.55) 100%); }

      /* título da campanha */
      #tdim { background: radial-gradient(ellipse 75% 45% at 50% 46%, rgba(20,10,6,.55) 0%, rgba(20,10,6,.25) 60%, rgba(0,0,0,0) 100%); opacity: 0; }
      #title { position: absolute; left: 0; right: 0; top: 470px; text-align: center; }
      .tw { display: block; font-family: Berkshire; color: var(--green); line-height: .92; white-space: nowrap;
            -webkit-text-stroke: 14px var(--cream); paint-order: stroke fill;
            text-shadow: 0 7px 0 var(--dgreen), 0 18px 38px rgba(0,0,0,.45); }
      .tw span { display: inline-block; }
      #t1 { font-size: 118px; margin-bottom: 18px; } #t2 { font-size: 250px; } #t3 { font-size: 96px; margin: 6px 0 4px; } #t4 { font-size: 250px; }
      .divider { position: relative; width: 420px; height: 20px; margin: 30px auto 0; }
      .divider i { position: absolute; top: 9px; height: 3px; width: 190px; background: var(--red); border-radius: 2px; box-shadow: 0 2px 10px rgba(0,0,0,.35); }
      .divider i.l { left: 0; transform-origin: right center; } .divider i.r { right: 0; transform-origin: left center; }
      .divider b { position: absolute; left: 50%; top: 2px; width: 17px; height: 17px; margin-left: -8.5px; border-radius: 50%; background: var(--red); box-shadow: 0 0 0 4px rgba(255,246,230,.85); }

      /* frases digitadas (pequenas) */
      .ph { position: absolute; left: 70px; right: 70px; top: 1170px; text-align: center; opacity: 0; }
      .ph .ln { display: block; white-space: nowrap; }
      .ph .ch { display: inline-block; opacity: 0; }
      .ph .s { font: 600 44px/1.2 Montserrat; color: var(--cream); letter-spacing: -.01em; text-shadow: 0 2px 14px rgba(0,0,0,.6), 0 0 2px rgba(0,0,0,.5); }
      .ph .e { font: italic 700 54px/1.1 Playfair; color: var(--gold); text-shadow: 0 2px 16px rgba(0,0,0,.65); }
      .ph .sm { font-size: 36px; font-weight: 500; }
      .ph .dot { display: block; width: 11px; height: 11px; margin: 0 auto 16px; border-radius: 50%; background: var(--red); box-shadow: 0 0 0 3px rgba(255,246,230,.8); opacity: 0; }

      /* fotos (cards sobre o vídeo) */
      .pc { position: absolute; padding: 12px 12px 12px; background: var(--cream); border-radius: 18px; opacity: 0;
            box-shadow: 0 30px 70px rgba(0,0,0,.45), 0 4px 14px rgba(0,0,0,.25); }
      .pc .im { width: 100%; height: 100%; border-radius: 10px; background-size: cover; background-position: center; }

      /* luz quente nas viradas */
      .leak { position: absolute; width: 1500px; height: 2400px; left: -210px; top: -240px; opacity: 0; mix-blend-mode: screen;
              background: radial-gradient(ellipse 35% 45% at 50% 50%, rgba(255,196,120,.95) 0%, rgba(255,120,60,.45) 40%, rgba(255,90,40,0) 72%); }

      /* fechamento */
      #endbg { background: radial-gradient(ellipse 90% 70% at 50% 45%, #1F4A25 0%, #0E2412 70%, #08160B 100%); opacity: 0; }
      #endwrap { position: absolute; left: 0; right: 0; top: 0; height: 1920px; opacity: 0; }
      #fn { position: absolute; left: 0; right: 0; top: 690px; text-align: center; font-family: Vibes; font-size: 180px; color: var(--cream); line-height: 1;
            text-shadow: 0 6px 40px rgba(0,0,0,.5); }
      #fn span { display: inline-block; }
      #fb { position: absolute; left: 90px; right: 90px; top: 980px; text-align: center; }
      #fb .ch { display: inline-block; opacity: 0; }
      #fb .s { font: 500 38px/1.35 Montserrat; color: var(--cream); opacity: .92; }
      #fb .e { font: italic 600 44px/1.25 Playfair; color: var(--gold); }
      #fl { position: absolute; left: 0; right: 0; top: 1250px; text-align: center; font-family: Berkshire; font-size: 64px; color: var(--green);
            -webkit-text-stroke: 7px var(--cream); paint-order: stroke fill; text-shadow: 0 4px 0 var(--dgreen); opacity: 0; }
      #fdiv { position: absolute; left: 50%; top: 1210px; width: 300px; height: 14px; margin-left: -150px; opacity: 0; }
      #fdiv i { position: absolute; top: 6px; height: 2px; width: 130px; background: var(--red); }
      #fdiv i.l { left: 0; } #fdiv i.r { right: 0; }
      #fdiv b { position: absolute; left: 50%; top: 0; width: 13px; height: 13px; margin-left: -6.5px; border-radius: 50%; background: var(--red); }
      #black { background: #000; opacity: 0; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{DUR}}" data-width="1080" data-height="1920" data-motion-blur="on">
      <div id="cam">
        <video id="vb" class="clip shot" src="assets/base.mp4" muted data-volume="0" data-start="0" data-duration="{{VDUR}}" data-media-start="0" data-track-index="1"></video>
      </div>
      <div id="ov" class="clip layer" data-start="0" data-duration="{{DUR}}" data-track-index="2" data-layout-allow-overflow data-layout-allow-occlusion data-layout-allow-overlap>
        <div id="vig" class="layer"></div>
        <div id="lowdim" class="layer"></div>
{{LEAKS}}
{{PHOTOS}}
        <div id="tdim" class="layer"></div>
        <div id="title">
          <div id="t1" class="tw">{{T1}}</div>
          <div id="t2" class="tw">{{T2}}</div>
          <div id="t3" class="tw">{{T3}}</div>
          <div id="t4" class="tw">{{T4}}</div>
          <div class="divider"><i class="l"></i><b></b><i class="r"></i></div>
        </div>
{{PHRASES}}
        <div id="endbg" class="layer"></div>
        <div id="endwrap">
          <div id="fn">{{FN}}</div>
          <div id="fb">{{FB}}</div>
          <div id="fdiv"><i class="l"></i><b></b><i class="r"></i></div>
          <div id="fl">Campanha Natal sem Fome</div>
        </div>
        <div id="black" class="layer"></div>
      </div>
      <audio id="mus" src="assets/musica.wav" data-start="0" data-duration="{{DUR}}" data-volume="1"></audio>
      <audio id="sfx" src="assets/sfx/sfx.wav" data-start="0" data-duration="{{DUR}}" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true, defaults: { immediateRender: false } });
      const q = (s) => document.querySelector(s), qa = (s) => document.querySelectorAll(s);

      // abertura: título palavra a palavra, uma embaixo da outra
      function title(a, b) {
        gsap.set("#tdim", { opacity: 1 });
        const ws = ["#t1", "#t2", "#t3", "#t4"];
        ws.forEach((w, i) => {
          const ch = q(w).querySelectorAll("span");
          if (i < 2) { gsap.set(ch, { opacity: 1, y: 0, scale: 1 }); }
          else tl.fromTo(ch, { opacity: 0, y: 60, scale: 0.7 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(2.2)", stagger: 0.05 }, 0.25 + (i - 2) * 0.32);
        });
        tl.fromTo("#t2", { scale: 1.0 }, { scale: 1.04, duration: b - a, ease: "none", immediateRender: true }, 0);
        tl.fromTo(".divider i", { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power3.out", immediateRender: true }, 0.95);
        tl.fromTo(".divider b", { scale: 0 }, { scale: 1, duration: 0.4, ease: "back.out(3)", immediateRender: true }, 1.1);
        tl.to("#title", { y: -40, opacity: 0, filter: "blur(10px)", duration: 0.45, ease: "power2.in" }, b - 0.45);
        tl.to("#tdim", { opacity: 0, duration: 0.5 }, b - 0.4);
      }
      // frase digitada
      function phrase(sel, a, b, st) {
        const el = q(sel), ch = el.querySelectorAll(".ch");
        tl.set(el, { opacity: 1 }, a);
        tl.fromTo(el.querySelector(".dot"), { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, a);
        tl.fromTo(ch, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.12, ease: "power2.out", stagger: st }, a + 0.15);
        tl.to(el, { opacity: 0, y: -14, duration: 0.3, ease: "power2.in" }, b - 0.3);
      }
      // foto surgindo por cima do vídeo (sem parar o vídeo)
      function photo(sel, a, b, rot, from) {
        const fx = from === "l" ? -700 : from === "r" ? 700 : 0, fy = from === "b" ? 900 : 0;
        tl.fromTo(sel, { x: fx, y: fy, rotation: rot * 2.2, scale: 0.85, opacity: 1 }, { x: 0, y: 0, rotation: rot, scale: 1, opacity: 1, duration: 0.7, ease: "expo.out" }, a);
        tl.to(sel, { y: -18, rotation: rot * 0.7, duration: b - a - 1.05, ease: "sine.inOut" }, a + 0.7);
        tl.to(sel, { x: -fx * 0.6, y: fy ? -300 : -30, opacity: 0, scale: 0.92, duration: 0.35, ease: "power2.in" }, b - 0.35);
      }
      // virada: soco de câmera + luz quente
      function cut(t, kind, leak) {
        if (kind === "punch") tl.fromTo("#cam", { scale: 1.08 }, { scale: 1.0, duration: 0.45, ease: "power3.out" }, t);
        if (kind === "drift") tl.fromTo("#cam", { scale: 1.0 }, { scale: 1.035, duration: 2.3, ease: "none" }, t);
        if (leak) {
          tl.fromTo(leak, { opacity: 0, x: -500 }, { opacity: 0.85, x: 0, duration: 0.22, ease: "power2.out" }, t - 0.2);
          tl.to(leak, { opacity: 0, x: 500, duration: 0.45, ease: "power2.in" }, t + 0.02);
        }
      }
      // fechamento
      function fim(a, D) {
        tl.fromTo("#endbg", { opacity: 0 }, { opacity: 1, duration: 0.8, ease: "power2.inOut" }, a);
        tl.set("#endwrap", { opacity: 1 }, a + 0.5);
        tl.fromTo("#fn span", { opacity: 0, y: 30, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "power3.out", stagger: 0.06 }, a + 0.55);
        tl.fromTo("#fb .ch", { opacity: 0 }, { opacity: 1, duration: 0.1, stagger: 0.026 }, a + 1.35);
        tl.fromTo("#fdiv", { opacity: 0, scaleX: 0.2 }, { opacity: 1, scaleX: 1, duration: 0.5, ease: "power3.out" }, a + 2.9);
        tl.fromTo("#fl", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, a + 3.05);
        tl.fromTo("#black", { opacity: 0 }, { opacity: 1, duration: 1.0, ease: "power1.in" }, D - 1.0);
      }
      {{JS}}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
