# Campanha Natal sem Fome — reels (ação social de Natal, 20/12)

Reels de 38 s, 1080×1920. Sem narração, sem legenda, sem logo e sem o nome do Yuri. Tom de ação social: nada político, promocional ou sensacionalista (sem foco na pobreza, só nas entregas, nos sorrisos e nas crianças).

## Pipeline
1. Baixar o álbum (iCloud `photos.icloud.com/shared/album/…`): abrir com Playwright, capturar as respostas `ckdatabasews …/records/query` e baixar o `resOriginalRes.downloadURL` de cada `CPLMaster`.
2. `base.py <pasta>`: corta 13 planos no tempo da música (100,25 BPM, fase 0,30 s, cortes a cada 2/4 batidas). Faz o tone-map HLG→SDR (hable) e a cor, usa câmera lenta a partir dos 120 fps (0,5–0,6×) e `tmix=3` nos planos 1× (motion blur). Os vídeos de baixa resolução (464p do WhatsApp) entram como card creme sobre fundo desfocado.
3. `build_natal.py <pasta> <projeto-hf>`: gera `index.html` (HyperFrames), `sfx.wav` e `musica.wav`.

## Visual
- Título de abertura com a fonte **Berkshire Swash** (Google Fonts), praticamente idêntica à arte da campanha. Palavras empilhadas ("Campanha / Natal / sem / Fome") em verde #3C8D40, contorno creme, sombra verde-escura e o divisor vermelho com ponto.
- Frases pequenas digitadas (Montserrat creme + Playfair itálico dourado), tiradas do texto do post: "domingo, 20 de dezembro", "levamos alimentos para as mesas", "e, acima de tudo, carinho", "brinquedos para as crianças", "alegria e esperança" e "gratidão ao Fábio, idealizador do projeto, e a todos que fazem parte dessa caminhada".
- 4 fotos surgem como cards por cima do vídeo, sem parar a ação.
- Transições: soco de câmera nos cortes e luz quente em 4 viradas.
- Fim: fundo verde-escuro com "Feliz Natal" (Great Vibes), a bênção do post e "Campanha Natal sem Fome", depois esmaece para o preto.
- Efeitos sonoros: sininhos, sino no título e no fim, digitação, whoosh e brilho nas fotos.

## Música (crédito obrigatório, CC BY 4.0)
Música: "Jingle Bells Calm" — Kevin MacLeod (incompetech.com), licença CC BY 4.0
