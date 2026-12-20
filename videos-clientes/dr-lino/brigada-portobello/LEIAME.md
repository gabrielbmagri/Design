# Dr. Lino — Brigada Portobello (reels)

Reels de 47 s (1080×1920): o Dr. Lino falando do primeiro ano de atendimentos na Brigada de Incêndio do condomínio Portobello. Tom político e institucional, sem pedir voto e sem número.

## Pipeline
1. **Sincronia**: o áudio do microfone (Dr_Lino_.m4a) começa **25,882 s** antes do vídeo IMG_6024. Conferido em 4 janelas, sem deriva.
2. **Cortes secos**: `cortar.py` recorta as pausas de 0,3 s ou mais (lista `CUTS`). Gera `assets/base.mp4`, `voz_cut.wav` e `cortes.json`. Duração final do vídeo: 44,31 s.
3. **Recorte da pessoa**: `tools/matte.py` (MediaPipe selfie_multiclass) gera `lino.mp4` + `lino_matte.webm`, para as palavras e a logo saírem de trás da cabeça.
4. **Montagem**: `python3 build_lino.py words.json cortes.json <projeto-hyperframes>` gera `index.html` e `assets/sfx/sfx.wav` a partir de `lino.tpl`. Para conferir: `npx hyperframes@0.10.15 check` e `snapshot`. Para gerar o vídeo: `render --quality delivery`.
5. **Mixagem**: voz a −15 LUFS, música a −31 LUFS e master a −14 LUFS.

## Visual
- Legenda no estilo reel-ref-04: Montserrat 800 branca, com a palavra-chave em Playfair itálico verde (#8FD694).
- Palavras-chave no topo, numa faixa livre acima da cabeça (a altura da cabeça foi medida quadro a quadro pelo matte), para nunca tampar o corpo nem ser tampadas por ele. Combinam sans grossa com a cursiva Great Vibes verde.
- Selo do Portobello em vidro branco, subindo de trás da cabeça em "Brigada" e de novo em "hotel… condomínio".
- Carrossel com as 2 artes da campanha de hipertensão, cada uma passando 2 vezes atrás dele (de "Foram atendidas" até "diversos").
- Fim: esmaece para off-white e entra só a logo oficial "Dr. Lino Centro Médico", sem número e sem endereço.
- Efeitos sonoros: digitação por letra, pop nas doenças, whoosh nos cards, brilho no selo e no 2027, grave no "prevenção" e sino no final.

## Crédito obrigatório da música (CC BY 4.0)
Música: "Inspired" — Kevin MacLeod (incompetech.com), licença CC BY 4.0
