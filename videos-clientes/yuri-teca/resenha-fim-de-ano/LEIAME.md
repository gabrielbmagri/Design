# Yuri — "Vasco x Flamengo, a resenha de fim de ano da rapaziada do Bairro da Luz" (06/12/2026)

Reels ~32 s, 1080×1920, sem narração e sem legenda, sem logo e sem citar o nome (pedido).
Feito com as skills `hyperframes` (contrato, vertical, music, motion), `hyperframes-registry` (light leak orgânico,
embutido), `media-use` (cor `warm-daylight`, `beats`/`audio` da trilha) e as referências (sans pesada + serifa itálica,
palavras atrás de pessoas/elementos).

- Material: álbum compartilhado do iCloud (6 vídeos 720p + 3 fotos) — `tools/sharedalbum.py <token> dl/`.
- Estrutura: gancho (abraço + "Vasco x Flamengo", o braço passa na frente do título; máscara `tools/matte.py`) →
  o evento (plano do jogo; "a resenha / de fim de ano / DA RAPAZIADA DO BAIRRO DA LUZ" sobe de trás da linha das árvores) →
  carinho (abraços, apertos de mão, risadas; câmera lenta nos abraços, empurrões suaves, cortes na batida a cada 3–5
  tempos) → a rapaziada (3 fotos de grupo com flash de câmera) → esmaece no preto com a música.
- Transições com causa: whip (gancho → campo), luz quente "de memória" nas viradas, cortes secos dentro do miolo,
  flash de câmera nas fotos.
- Grade de batidas: 95,1 BPM a partir de 0,035 s, calculada por índice (`beats.json` = detecção, só para conferir).
- Áudio: "Samba Isobel" — Kevin MacLeod (incompetech.com), CC BY 4.0 — CRÉDITO OBRIGATÓRIO na legenda do post.
  Som ambiente dos vídeos bem baixo (14–18%). Efeitos (whoosh, flash) gerados em código.
- Vídeos (assets/*.mp4, hook_matte.webm) ficam fora do git; refazer com os scripts acima.
