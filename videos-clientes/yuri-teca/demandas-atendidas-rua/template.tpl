<!DOCTYPE html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=1080, height=1920">
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face { font-family: Montserrat; src: url("assets/fonts/Montserrat[wght].ttf"); font-weight: 100 900; }
      @font-face { font-family: Playfair; src: url("assets/fonts/PlayfairDisplay-Italic[wght].ttf"); font-style: italic; font-weight: 400 900; }
      @font-face { font-family: Vibes; src: url("assets/fonts/GreatVibes-Regular.ttf"); }
      :root { --cream: #F7EEDF; --ink: #16130F; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      .layer { position: absolute; inset: 0; pointer-events: none; }
      #cam { position: absolute; inset: 0; transform-origin: 52% 30%; }
      .shot { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }
      #topdim { background: linear-gradient(180deg, rgba(18,14,10,.55) 0%, rgba(18,14,10,.38) 16%, rgba(18,14,10,0) 34%); opacity: 0; }

      /* ---------- cards de vidro 3D ---------- */
      .card { position: absolute; width: 470px; height: 626px; border-radius: 38px; padding: 12px; opacity: 0;
              background: rgba(255,255,255,.16); border: 1.5px solid rgba(255,255,255,.6);
              backdrop-filter: blur(18px) saturate(150%); -webkit-backdrop-filter: blur(18px) saturate(150%);
              box-shadow: 0 40px 90px rgba(0,0,0,.38), inset 0 1px 0 rgba(255,255,255,.7); }
      .card .ph { position: absolute; left: 12px; top: 12px; width: 446px; height: 602px; border-radius: 28px; object-fit: cover; opacity: .95; }
      .card .af { clip-path: inset(0 0 0 100%); }
      .card .edge { position: absolute; top: 12px; height: 602px; left: 456px; width: 4px; border-radius: 4px; background: #fff;
                    box-shadow: 0 0 24px 6px rgba(255,255,255,.85); opacity: 0; }
      .card .sheen { position: absolute; inset: 0; border-radius: 38px; opacity: 0; mix-blend-mode: screen;
                     background: linear-gradient(112deg, rgba(255,255,255,0) 30%, rgba(255,255,255,.55) 47%, rgba(255,255,255,0) 62%); }
      .lab { position: absolute; top: 32px; left: 32px; padding: 11px 22px 10px; border-radius: 999px;
             font: 700 26px/1 Montserrat; letter-spacing: .22em; color: #fff;
             background: rgba(16,14,12,.46); border: 1px solid rgba(255,255,255,.5); }
      .lab.ld { background: rgba(255,255,255,.88); color: var(--ink); opacity: 0; }

      /* leque final: tela curva com os "depois" */
      .mini { position: absolute; top: 540px; width: 188px; height: 250px; border-radius: 24px; padding: 7px; opacity: 0;
              background: rgba(255,255,255,.18); border: 1.2px solid rgba(255,255,255,.6);
              backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); box-shadow: 0 24px 60px rgba(0,0,0,.35); }
      .mini img { width: 100%; height: 100%; border-radius: 18px; object-fit: cover; }

      /* ---------- palavras-chave ---------- */
      .kw { position: absolute; left: 0; right: 0; text-align: center; opacity: 0; visibility: hidden; }
      .kl { white-space: nowrap; line-height: .95; }
      .ch { display: inline-block; }
      .sans { font-family: Montserrat; font-weight: 900; letter-spacing: -.035em; color: #fff; text-shadow: 0 10px 40px rgba(0,0,0,.35); }
      .huge { line-height: .82; }
      .script { font-family: Vibes; color: var(--cream); text-shadow: 0 6px 26px rgba(0,0,0,.45); line-height: 1.05; }
      #rise { position: absolute; left: 0; right: 0; top: 112px; height: 430px; overflow: hidden; }
      .kw-behind { top: 14px; }
      .kw-front { top: 212px; }
      .over { margin-top: -118px; transform: rotate(-5deg); }
      .under { margin-top: -34px; }

      /* ---------- pílula (ruas / nomes) ---------- */
      .pill { position: absolute; top: 1092px; left: 50%; transform: translateX(-50%); display: flex; align-items: center; gap: 14px;
              padding: 14px 28px 14px 22px; border-radius: 999px; white-space: nowrap; opacity: 0;
              background: rgba(18,16,14,.34); border: 1px solid rgba(255,255,255,.38);
              backdrop-filter: blur(16px) saturate(140%); -webkit-backdrop-filter: blur(16px) saturate(140%);
              box-shadow: 0 14px 40px rgba(0,0,0,.25); }
      .pill .nm { font: 600 34px/1 Montserrat; color: #fff; letter-spacing: .01em; }
      .pill .role { font: italic 500 30px/1 Playfair; color: var(--cream); opacity: .9; }
      .pin { width: 18px; height: 18px; border-radius: 50%; border: 3px solid #fff; box-shadow: 0 0 0 5px rgba(255,255,255,.25); }
      .dot { width: 10px; height: 10px; border-radius: 50%; background: var(--cream); }

      /* ---------- legenda fina / vidro ---------- */
      .cap { position: absolute; left: 0; right: 0; top: 1184px; text-align: center; opacity: 0; }
      .cap .cb { display: inline-block; padding: 12px 26px 13px; border-radius: 22px; white-space: nowrap;
                 background: linear-gradient(180deg, rgba(255,255,255,.16), rgba(255,255,255,.07)); border: 1px solid rgba(255,255,255,.28);
                 box-shadow: inset 0 1px 0 rgba(255,255,255,.35), 0 10px 30px rgba(0,0,0,.18); }
      .cap .cb { background-color: rgba(30,26,22,.30); }
      .cw { margin-right: .26em; } .cw:last-child { margin-right: 0; }
      .cw { font: 300 44px/1.1 Montserrat; color: #fff; letter-spacing: .005em; opacity: .5; text-shadow: 0 2px 14px rgba(0,0,0,.35); }

      #fade { background: #000; opacity: 0; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{DUR}}" data-width="1080" data-height="1920" data-motion-blur="on">

      <div id="cam">
        <video id="va" data-color-grading="{&quot;preset&quot;:&quot;warm-daylight&quot;,&quot;intensity&quot;:0.7,&quot;adjust&quot;:{&quot;exposure&quot;:0.03,&quot;contrast&quot;:0.1,&quot;highlights&quot;:-0.14,&quot;shadows&quot;:0.08,&quot;whites&quot;:0,&quot;blacks&quot;:0,&quot;temperature&quot;:0.1,&quot;tint&quot;:0,&quot;vibrance&quot;:0.16,&quot;saturation&quot;:0.02},&quot;details&quot;:{&quot;vignette&quot;:0.1,&quot;vignetteMidpoint&quot;:0.5,&quot;vignetteRoundness&quot;:0,&quot;vignetteFeather&quot;:0.65,&quot;grain&quot;:0.06,&quot;grainSize&quot;:0.25,&quot;grainRoughness&quot;:0.5},&quot;effects&quot;:{&quot;blur&quot;:0,&quot;pixelate&quot;:0,&quot;chromaBleed&quot;:0,&quot;tapeDamage&quot;:0,&quot;tapeTracking&quot;:0,&quot;tapeNoise&quot;:1,&quot;tapeSpeed&quot;:0.5,&quot;filmArtifacts&quot;:0,&quot;halftone&quot;:0,&quot;halftoneSize&quot;:0,&quot;twoInkPrint&quot;:0,&quot;twoInkPrintSize&quot;:0,&quot;ascii&quot;:0,&quot;asciiSize&quot;:0.06578947368421052,&quot;asciiInvert&quot;:0,&quot;asciiStyle&quot;:0,&quot;asciiColor&quot;:1,&quot;asciiRotation&quot;:0,&quot;dither&quot;:0,&quot;ditherSize&quot;:0,&quot;bloom&quot;:0,&quot;bloomRadius&quot;:8,&quot;monoScreen&quot;:0,&quot;monoScreenSize&quot;:0,&quot;monoScreenAngle&quot;:0,&quot;monoScreenSpread&quot;:0,&quot;monoScreenShape&quot;:0,&quot;monoScreenInvert&quot;:0,&quot;scanlines&quot;:0,&quot;scanlineCount&quot;:0,&quot;scanlineSoftness&quot;:0,&quot;chromaticAberration&quot;:0,&quot;chromaticAngle&quot;:0,&quot;crtCurvature&quot;:0,&quot;digitalGlitch&quot;:0,&quot;digitalGlitchColorSplit&quot;:0,&quot;digitalGlitchLineTear&quot;:0,&quot;digitalGlitchPixelate&quot;:0,&quot;digitalGlitchBlockAmount&quot;:0,&quot;digitalGlitchBlockDisplacement&quot;:0,&quot;digitalGlitchBlockOpacity&quot;:0,&quot;digitalGlitchSpeed&quot;:0,&quot;engraving&quot;:0,&quot;engravingSpacing&quot;:0.4117647058823529,&quot;engravingMinThickness&quot;:0.2,&quot;engravingMaxThickness&quot;:0.4571428571428572,&quot;engravingAngle&quot;:0.25,&quot;engravingContrast&quot;:0.4666666666666667,&quot;engravingSharpness&quot;:0.59,&quot;engravingWave&quot;:0.2,&quot;engravingWaveFrequency&quot;:0.2222222222222222,&quot;crosshatch&quot;:0,&quot;crosshatchSpacing&quot;:0.28,&quot;crosshatchThickness&quot;:0.25,&quot;crosshatchAngle&quot;:0.25,&quot;crosshatchContrast&quot;:0.3333333333333333,&quot;crosshatchEdges&quot;:0.5,&quot;crosshatchLineWeight&quot;:0,&quot;crosshatchWave&quot;:0.33,&quot;crosshatchWaveFrequency&quot;:0.2222222222222222,&quot;kuwahara&quot;:0,&quot;kuwaharaRadius&quot;:0.14285714285714285,&quot;kuwaharaSharpness&quot;:0.3125,&quot;kuwaharaSaturation&quot;:0.5},&quot;lut&quot;:null,&quot;colorSpace&quot;:&quot;rec709&quot;}" class="clip shot grade" src="assets/rua.mp4" muted data-volume="0" data-start="0" data-duration="{{CUTA}}" data-media-start="0" data-track-index="1"></video>
        <video id="vb" data-color-grading="{&quot;preset&quot;:&quot;warm-daylight&quot;,&quot;intensity&quot;:0.7,&quot;adjust&quot;:{&quot;exposure&quot;:0.03,&quot;contrast&quot;:0.1,&quot;highlights&quot;:-0.14,&quot;shadows&quot;:0.08,&quot;whites&quot;:0,&quot;blacks&quot;:0,&quot;temperature&quot;:0.1,&quot;tint&quot;:0,&quot;vibrance&quot;:0.16,&quot;saturation&quot;:0.02},&quot;details&quot;:{&quot;vignette&quot;:0.1,&quot;vignetteMidpoint&quot;:0.5,&quot;vignetteRoundness&quot;:0,&quot;vignetteFeather&quot;:0.65,&quot;grain&quot;:0.06,&quot;grainSize&quot;:0.25,&quot;grainRoughness&quot;:0.5},&quot;effects&quot;:{&quot;blur&quot;:0,&quot;pixelate&quot;:0,&quot;chromaBleed&quot;:0,&quot;tapeDamage&quot;:0,&quot;tapeTracking&quot;:0,&quot;tapeNoise&quot;:1,&quot;tapeSpeed&quot;:0.5,&quot;filmArtifacts&quot;:0,&quot;halftone&quot;:0,&quot;halftoneSize&quot;:0,&quot;twoInkPrint&quot;:0,&quot;twoInkPrintSize&quot;:0,&quot;ascii&quot;:0,&quot;asciiSize&quot;:0.06578947368421052,&quot;asciiInvert&quot;:0,&quot;asciiStyle&quot;:0,&quot;asciiColor&quot;:1,&quot;asciiRotation&quot;:0,&quot;dither&quot;:0,&quot;ditherSize&quot;:0,&quot;bloom&quot;:0,&quot;bloomRadius&quot;:8,&quot;monoScreen&quot;:0,&quot;monoScreenSize&quot;:0,&quot;monoScreenAngle&quot;:0,&quot;monoScreenSpread&quot;:0,&quot;monoScreenShape&quot;:0,&quot;monoScreenInvert&quot;:0,&quot;scanlines&quot;:0,&quot;scanlineCount&quot;:0,&quot;scanlineSoftness&quot;:0,&quot;chromaticAberration&quot;:0,&quot;chromaticAngle&quot;:0,&quot;crtCurvature&quot;:0,&quot;digitalGlitch&quot;:0,&quot;digitalGlitchColorSplit&quot;:0,&quot;digitalGlitchLineTear&quot;:0,&quot;digitalGlitchPixelate&quot;:0,&quot;digitalGlitchBlockAmount&quot;:0,&quot;digitalGlitchBlockDisplacement&quot;:0,&quot;digitalGlitchBlockOpacity&quot;:0,&quot;digitalGlitchSpeed&quot;:0,&quot;engraving&quot;:0,&quot;engravingSpacing&quot;:0.4117647058823529,&quot;engravingMinThickness&quot;:0.2,&quot;engravingMaxThickness&quot;:0.4571428571428572,&quot;engravingAngle&quot;:0.25,&quot;engravingContrast&quot;:0.4666666666666667,&quot;engravingSharpness&quot;:0.59,&quot;engravingWave&quot;:0.2,&quot;engravingWaveFrequency&quot;:0.2222222222222222,&quot;crosshatch&quot;:0,&quot;crosshatchSpacing&quot;:0.28,&quot;crosshatchThickness&quot;:0.25,&quot;crosshatchAngle&quot;:0.25,&quot;crosshatchContrast&quot;:0.3333333333333333,&quot;crosshatchEdges&quot;:0.5,&quot;crosshatchLineWeight&quot;:0,&quot;crosshatchWave&quot;:0.33,&quot;crosshatchWaveFrequency&quot;:0.2222222222222222,&quot;kuwahara&quot;:0,&quot;kuwaharaRadius&quot;:0.14285714285714285,&quot;kuwaharaSharpness&quot;:0.3125,&quot;kuwaharaSaturation&quot;:0.5},&quot;lut&quot;:null,&quot;colorSpace&quot;:&quot;rec709&quot;}" class="clip shot grade" src="assets/rua.mp4" muted data-volume="0" data-start="{{CUTA}}" data-duration="{{B_DUR}}" data-media-start="{{B_MS}}" data-track-index="1"></video>

        <div id="behind" class="clip layer" data-start="0" data-duration="{{DUR}}" data-track-index="2" data-layout-allow-overflow data-layout-allow-occlusion data-layout-allow-overlap>
          <div id="topdim" class="layer"></div>
          <div id="stage" class="layer">
{{CARDS}}
{{FAN}}
          </div>
          <div id="rise">
{{KW_BEHIND}}
          </div>
        </div>

        <video id="ma" data-color-grading="{&quot;preset&quot;:&quot;warm-daylight&quot;,&quot;intensity&quot;:0.7,&quot;adjust&quot;:{&quot;exposure&quot;:0.03,&quot;contrast&quot;:0.1,&quot;highlights&quot;:-0.14,&quot;shadows&quot;:0.08,&quot;whites&quot;:0,&quot;blacks&quot;:0,&quot;temperature&quot;:0.1,&quot;tint&quot;:0,&quot;vibrance&quot;:0.16,&quot;saturation&quot;:0.02},&quot;details&quot;:{&quot;vignette&quot;:0.1,&quot;vignetteMidpoint&quot;:0.5,&quot;vignetteRoundness&quot;:0,&quot;vignetteFeather&quot;:0.65,&quot;grain&quot;:0.06,&quot;grainSize&quot;:0.25,&quot;grainRoughness&quot;:0.5},&quot;effects&quot;:{&quot;blur&quot;:0,&quot;pixelate&quot;:0,&quot;chromaBleed&quot;:0,&quot;tapeDamage&quot;:0,&quot;tapeTracking&quot;:0,&quot;tapeNoise&quot;:1,&quot;tapeSpeed&quot;:0.5,&quot;filmArtifacts&quot;:0,&quot;halftone&quot;:0,&quot;halftoneSize&quot;:0,&quot;twoInkPrint&quot;:0,&quot;twoInkPrintSize&quot;:0,&quot;ascii&quot;:0,&quot;asciiSize&quot;:0.06578947368421052,&quot;asciiInvert&quot;:0,&quot;asciiStyle&quot;:0,&quot;asciiColor&quot;:1,&quot;asciiRotation&quot;:0,&quot;dither&quot;:0,&quot;ditherSize&quot;:0,&quot;bloom&quot;:0,&quot;bloomRadius&quot;:8,&quot;monoScreen&quot;:0,&quot;monoScreenSize&quot;:0,&quot;monoScreenAngle&quot;:0,&quot;monoScreenSpread&quot;:0,&quot;monoScreenShape&quot;:0,&quot;monoScreenInvert&quot;:0,&quot;scanlines&quot;:0,&quot;scanlineCount&quot;:0,&quot;scanlineSoftness&quot;:0,&quot;chromaticAberration&quot;:0,&quot;chromaticAngle&quot;:0,&quot;crtCurvature&quot;:0,&quot;digitalGlitch&quot;:0,&quot;digitalGlitchColorSplit&quot;:0,&quot;digitalGlitchLineTear&quot;:0,&quot;digitalGlitchPixelate&quot;:0,&quot;digitalGlitchBlockAmount&quot;:0,&quot;digitalGlitchBlockDisplacement&quot;:0,&quot;digitalGlitchBlockOpacity&quot;:0,&quot;digitalGlitchSpeed&quot;:0,&quot;engraving&quot;:0,&quot;engravingSpacing&quot;:0.4117647058823529,&quot;engravingMinThickness&quot;:0.2,&quot;engravingMaxThickness&quot;:0.4571428571428572,&quot;engravingAngle&quot;:0.25,&quot;engravingContrast&quot;:0.4666666666666667,&quot;engravingSharpness&quot;:0.59,&quot;engravingWave&quot;:0.2,&quot;engravingWaveFrequency&quot;:0.2222222222222222,&quot;crosshatch&quot;:0,&quot;crosshatchSpacing&quot;:0.28,&quot;crosshatchThickness&quot;:0.25,&quot;crosshatchAngle&quot;:0.25,&quot;crosshatchContrast&quot;:0.3333333333333333,&quot;crosshatchEdges&quot;:0.5,&quot;crosshatchLineWeight&quot;:0,&quot;crosshatchWave&quot;:0.33,&quot;crosshatchWaveFrequency&quot;:0.2222222222222222,&quot;kuwahara&quot;:0,&quot;kuwaharaRadius&quot;:0.14285714285714285,&quot;kuwaharaSharpness&quot;:0.3125,&quot;kuwaharaSaturation&quot;:0.5},&quot;lut&quot;:null,&quot;colorSpace&quot;:&quot;rec709&quot;}" class="clip shot grade" src="assets/rua_matte.webm" muted data-volume="0" data-start="0" data-duration="{{CUTA}}" data-media-start="0" data-track-index="3"></video>
        <video id="mb" data-color-grading="{&quot;preset&quot;:&quot;warm-daylight&quot;,&quot;intensity&quot;:0.7,&quot;adjust&quot;:{&quot;exposure&quot;:0.03,&quot;contrast&quot;:0.1,&quot;highlights&quot;:-0.14,&quot;shadows&quot;:0.08,&quot;whites&quot;:0,&quot;blacks&quot;:0,&quot;temperature&quot;:0.1,&quot;tint&quot;:0,&quot;vibrance&quot;:0.16,&quot;saturation&quot;:0.02},&quot;details&quot;:{&quot;vignette&quot;:0.1,&quot;vignetteMidpoint&quot;:0.5,&quot;vignetteRoundness&quot;:0,&quot;vignetteFeather&quot;:0.65,&quot;grain&quot;:0.06,&quot;grainSize&quot;:0.25,&quot;grainRoughness&quot;:0.5},&quot;effects&quot;:{&quot;blur&quot;:0,&quot;pixelate&quot;:0,&quot;chromaBleed&quot;:0,&quot;tapeDamage&quot;:0,&quot;tapeTracking&quot;:0,&quot;tapeNoise&quot;:1,&quot;tapeSpeed&quot;:0.5,&quot;filmArtifacts&quot;:0,&quot;halftone&quot;:0,&quot;halftoneSize&quot;:0,&quot;twoInkPrint&quot;:0,&quot;twoInkPrintSize&quot;:0,&quot;ascii&quot;:0,&quot;asciiSize&quot;:0.06578947368421052,&quot;asciiInvert&quot;:0,&quot;asciiStyle&quot;:0,&quot;asciiColor&quot;:1,&quot;asciiRotation&quot;:0,&quot;dither&quot;:0,&quot;ditherSize&quot;:0,&quot;bloom&quot;:0,&quot;bloomRadius&quot;:8,&quot;monoScreen&quot;:0,&quot;monoScreenSize&quot;:0,&quot;monoScreenAngle&quot;:0,&quot;monoScreenSpread&quot;:0,&quot;monoScreenShape&quot;:0,&quot;monoScreenInvert&quot;:0,&quot;scanlines&quot;:0,&quot;scanlineCount&quot;:0,&quot;scanlineSoftness&quot;:0,&quot;chromaticAberration&quot;:0,&quot;chromaticAngle&quot;:0,&quot;crtCurvature&quot;:0,&quot;digitalGlitch&quot;:0,&quot;digitalGlitchColorSplit&quot;:0,&quot;digitalGlitchLineTear&quot;:0,&quot;digitalGlitchPixelate&quot;:0,&quot;digitalGlitchBlockAmount&quot;:0,&quot;digitalGlitchBlockDisplacement&quot;:0,&quot;digitalGlitchBlockOpacity&quot;:0,&quot;digitalGlitchSpeed&quot;:0,&quot;engraving&quot;:0,&quot;engravingSpacing&quot;:0.4117647058823529,&quot;engravingMinThickness&quot;:0.2,&quot;engravingMaxThickness&quot;:0.4571428571428572,&quot;engravingAngle&quot;:0.25,&quot;engravingContrast&quot;:0.4666666666666667,&quot;engravingSharpness&quot;:0.59,&quot;engravingWave&quot;:0.2,&quot;engravingWaveFrequency&quot;:0.2222222222222222,&quot;crosshatch&quot;:0,&quot;crosshatchSpacing&quot;:0.28,&quot;crosshatchThickness&quot;:0.25,&quot;crosshatchAngle&quot;:0.25,&quot;crosshatchContrast&quot;:0.3333333333333333,&quot;crosshatchEdges&quot;:0.5,&quot;crosshatchLineWeight&quot;:0,&quot;crosshatchWave&quot;:0.33,&quot;crosshatchWaveFrequency&quot;:0.2222222222222222,&quot;kuwahara&quot;:0,&quot;kuwaharaRadius&quot;:0.14285714285714285,&quot;kuwaharaSharpness&quot;:0.3125,&quot;kuwaharaSaturation&quot;:0.5},&quot;lut&quot;:null,&quot;colorSpace&quot;:&quot;rec709&quot;}" class="clip shot grade" src="assets/rua_matte.webm" muted data-volume="0" data-start="{{CUTA}}" data-duration="{{B_DUR}}" data-media-start="{{B_MS}}" data-track-index="3"></video>
      </div>

      <div id="front" class="clip layer" data-start="0" data-duration="{{DUR}}" data-track-index="4" data-layout-allow-overflow data-layout-allow-occlusion data-layout-allow-overlap>
{{KW_FRONT}}
{{PILLS}}
{{CAPS}}
        <div id="fade" class="layer"></div>
      </div>

      <audio id="voz" src="assets/voz.wav" data-start="0" data-duration="{{DUR}}" data-volume="1"></audio>
      <audio id="mus" src="assets/musica.wav" data-start="0" data-duration="{{DUR}}" data-volume="1"></audio>
      <audio id="sfx" src="assets/sfx/sfx.wav" data-start="0" data-duration="{{DUR}}" data-volume="1"></audio>
    </div>

    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true, defaults: { immediateRender: false } });
      const q = (s) => document.querySelector(s), qa = (s) => document.querySelectorAll(s);
      gsap.set(".card, .mini", { transformPerspective: 1500 });

      // poses base dos cards
      gsap.set(".card", { rotationY: (i, el) => (parseFloat(el.style.left) < 300 ? 24 : -24) });

      function dim(a, b) {
        tl.to("#topdim", { opacity: 1, duration: 0.3, ease: "sine.out" }, a - 0.05);
        tl.to("#topdim", { opacity: 0, duration: 0.35, ease: "sine.in" }, b - 0.2);
      }

      function kw(sel, a, b, layer) {
        const el = q(sel), rows = el.querySelectorAll(".kl");
        tl.set(el, { autoAlpha: 1 }, a);
        let t = a + (layer === "front" ? 0.05 : 0.12);
        rows.forEach((r, j) => {
          const ch = r.querySelectorAll(".ch"), huge = r.classList.contains("huge");
          if (layer === "behind") tl.fromTo(r, { y: 420 }, { y: 0, duration: 0.8, ease: "expo.out" }, a + j * 0.13);
          tl.fromTo(ch, { opacity: 0, yPercent: layer === "front" ? 80 : 25 },
                        { opacity: 1, yPercent: 0, duration: 0.34, ease: "power3.out", stagger: huge ? 0.05 : 0.035 }, t);
          t += 0.12 + ch.length * 0.035;
        });
        if (b < {{DUR}} - 0.05) tl.to(el, { y: -46, opacity: 0, filter: "blur(12px)", duration: 0.3, ease: "power2.in" }, b - 0.3);
      }

      function pill(sel, a, b, first, last) {
        const el = q(sel);
        tl.fromTo(el, { opacity: 0, y: first ? 26 : 10, scale: first ? 0.86 : 0.97 },
                      { opacity: 1, y: 0, scale: 1, duration: first ? 0.42 : 0.22, ease: first ? "back.out(1.6)" : "power2.out" }, a);
        tl.fromTo(el.querySelectorAll(".nm .ch"), { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.2, stagger: 0.028, ease: "power2.out" }, a + 0.08);
        if (el.querySelector(".role")) tl.fromTo(el.querySelector(".role"), { opacity: 0, x: -10 }, { opacity: .9, x: 0, duration: 0.35 }, a + 0.45);
        tl.to(el, { opacity: 0, y: last ? 16 : -8, duration: last ? 0.3 : 0.16, ease: "power2.in" }, b - (last ? 0.3 : 0.16));
      }

      function wipe(sel, t) {
        tl.fromTo(sel + " .af", { clipPath: "inset(0 0 0 100%)" }, { clipPath: "inset(0 0 0 0%)", duration: 0.62, ease: "power2.inOut" }, t);
        tl.fromTo(sel + " .edge", { x: 0, opacity: 1 }, { x: -446, duration: 0.62, ease: "power2.inOut" }, t);
        tl.to(sel + " .edge", { opacity: 0, duration: 0.18 }, t + 0.6);
        tl.to(sel + " .la", { opacity: 0, y: -10, duration: 0.2 }, t + 0.35);
        tl.fromTo(sel + " .ld", { opacity: 0, y: 10, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }, t + 0.5);
        tl.fromTo(sel + " .sheen", { opacity: 0, backgroundPosition: "-480px 0" }, { opacity: 1, backgroundPosition: "520px 0", duration: 0.7, ease: "sine.inOut" }, t + 0.45);
        tl.to(sel + " .sheen", { opacity: 0, duration: 0.2 }, t + 1.15);
      }

      // GANCHO: o card já está no quadro 0 (antes) e vira "depois"
      function hook() {
        gsap.set("#hc", { opacity: 1, rotationY: 24 });
        tl.fromTo("#hc", { rotationY: 26, y: 0 }, { rotationY: 16, y: -14, duration: 1.7, ease: "sine.inOut", immediateRender: true }, 0);
        wipe("#hc", 0.55);
        tl.to("#hc", { x: 300, y: -160, z: -900, rotationY: -8, opacity: 0, duration: 0.45, ease: "power2.in" }, 1.72);
      }

      // ANTES: cards entram de lado, alternando, enquanto ele cita as ruas
      function before(sel, t, ry, i) {
        const s = ry > 0 ? -1 : 1;
        tl.fromTo(sel, { x: s * 620, rotationY: ry * 2.8, z: -150, opacity: 0 },
                       { x: 0, rotationY: ry, z: 0, opacity: 1, duration: 0.55, ease: "expo.out" }, t);
        if (i <= 4) {
          tl.to(sel, { z: -320, x: -s * 70, opacity: 0, filter: "blur(6px)", duration: 0.5, ease: "power2.in" }, t + 2.0);
        } else {
          tl.to(sel, { x: -s * 300, y: -120, z: -1100, opacity: 0, duration: 0.5, ease: "power2.in" }, 18.85);
        }
      }

      // DEPOIS: cada par entra de um jeito e "vira" com a cortina de vidro
      function reveal(sel, t, ry, kind) {
        const el = q(sel), left = parseFloat(el.style.left), cx = 540 - (left + 235);
        const from = kind === "side" ? { x: (ry > 0 ? -1 : 1) * 640, rotationY: ry * 2.8, opacity: 0 }
                   : kind === "bottom" ? { y: 980, rotationX: 38, opacity: 1 }
                   : { x: cx, y: -60, scale: 0.32, z: -520, rotationY: 0, opacity: 0 };
        tl.fromTo(sel, Object.assign({ x: 0, y: 0, z: 0, scale: 1, rotationX: 0, rotationY: ry }, from),
                       { x: 0, y: 0, z: 0, scale: 1, rotationX: 0, rotationY: ry, opacity: 1, duration: 0.62, ease: "expo.out" }, t);
        tl.to(sel, { rotationY: ry * 0.72, y: -12, duration: 2.1, ease: "sine.inOut" }, t + 0.62);
        wipe(sel, t + 1.0);
        tl.to(sel, { z: -720, y: -70, rotationY: -ry * 0.3, opacity: 0, duration: 0.34, ease: "power2.in" }, t + 2.76);
      }

      // leque final: os 6 "depois" sobem atrás dele numa tela curva
      function fan(a, b) {
        qa(".mini").forEach((m, i) => {
          const x = 16 + i * 176, ry = (2.5 - i) * 13;
          gsap.set(m, { left: x });
          tl.fromTo(m, { y: 760, rotationY: ry, rotationX: 30, opacity: 1 },
                       { y: 0, rotationX: 0, opacity: 1, duration: 0.7, ease: "expo.out" }, a + i * 0.09);
          tl.to(m, { y: -24, duration: (b - 0.42 + i * 0.03) - (a + 0.8 + i * 0.09), ease: "sine.inOut" }, a + 0.8 + i * 0.09);
          tl.to(m, { y: -260, z: -600, opacity: 0, duration: 0.4, ease: "power2.in" }, b - 0.42 + i * 0.03);
        });
      }

      // câmera: soco no jump cut e nas 72 horas; empurrões lentos no resto
      function cam(D) {
        tl.fromTo("#cam", { scale: 1.07 }, { scale: 1.0, duration: {{CUTA}}, ease: "sine.out", immediateRender: true }, 0);
        tl.fromTo("#cam", { scale: 1.12 }, { scale: 1.05, duration: 0.5, ease: "expo.out" }, {{CUTA}});
        tl.to("#cam", { scale: 1.08, duration: 21.6 - {{CUTA}} - 0.5, ease: "none" }, {{CUTA}} + 0.5);
        tl.to("#cam", { scale: 1.0, duration: 0.9, ease: "power2.inOut" }, 21.6);
        tl.to("#cam", { scale: 1.06, duration: 0.12, ease: "expo.out" }, 23.32);
        tl.to("#cam", { scale: 1.0, duration: 1.2, ease: "power2.out" }, 23.44);
        tl.to("#cam", { scale: 1.07, duration: 45.85 - 24.64, ease: "none" }, 24.64);
        tl.to("#cam", { scale: 1.0, duration: 0.8, ease: "power3.out" }, 45.85);
        tl.to("#cam", { scale: 1.02, duration: D - 46.65, ease: "sine.in" }, 46.65);
        tl.fromTo("#fade", { opacity: 0 }, { opacity: 1, duration: 0.62, ease: "power1.in" }, D - 0.62);
      }

      // legendas: aparecem suaves; cada palavra acende quando é falada
      qa(".cap").forEach((c) => {
        const s = +c.dataset.s, e = +c.dataset.e;
        tl.fromTo(c, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.16, ease: "power2.out" }, s - 0.04);
        c.querySelectorAll(".cw").forEach((w) => tl.to(w, { opacity: 1, duration: 0.1 }, +w.dataset.s));
        tl.to(c, { opacity: 0, duration: 0.1 }, e - 0.1);
      });

      {{JS}}

      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
