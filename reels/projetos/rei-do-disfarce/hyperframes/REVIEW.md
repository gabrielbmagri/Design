# Revisão — Reels Rei do Disfarce (HyperFrames)

Feito com as skills `hyperframes` (contrato, types/vertical, types/music, motion), `hyperframes-registry`
(catálogo de transições), `media-use` (efeitos sonoros incluídos, `media-treatment` deep-contrast + vinheta + grão)
e `video-use` (autoavaliação no arquivo final).

- 11,0 s, 1080×1920, 30 fps. Trilha trap 140 BPM (`reels/batida.py`, estilo trap), grade conferida com
  `npx hyperframes beats`.
- Quadro 0 = gancho (resultado platinado, nítido). Ordem: gancho → corte → descoloração → platinado → logo.
- 4 tipos de transição com causa: whip (antes), falha digital na caixa (corte → química), zoom-through + flash branco
  (descoloração → platinado), dip cut + impacto (→ logo). Cortes secos só dentro das cenas (punch-ins).
- Câmera lenta nativa (`data-playback-rate` 0.45–0.6), soco no bumbo, tremor com giro na caixa, desfoque de movimento
  do render (`data-motion-blur`).
- Verificado no MP4: quadro 0 nítido; whip sem faixa preta; falha visível (3,79–3,96 s); flash na revelação;
  logo centralizada; áudio −9 LUFS, pico −1,4 dBFS.
- Limitação: efeitos de shader do media-treatment (digitalGlitch) não saem no render por software; a falha é um
  asset pronto (`assets/glitch.mp4`, gerado com ffmpeg).
- Créditos CC BY (whoosh e impacto): ver `assets/sfx/CREDITS.md` — colocar na legenda do post.

Para refazer: copiar os vídeos para `assets/` (a.mp4, b.mp4, c.mp4 em 1080×1920 H.264), gerar `assets/trilha.wav`
com `python3 reels/batida.py assets/trilha.wav 140 5 2 trap`, gerar o glitch e rodar `npx hyperframes render`.
