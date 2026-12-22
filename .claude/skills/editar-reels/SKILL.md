---
name: editar-reels
description: Edita reels (vídeo vertical 9:16 de pessoas falando, recebidos, publis, parcerias) no estilo do Gabriel. Use sempre que ele disser "editar reels", "faz um reels", "monta o reels", "edita esse vídeo pro Instagram", mandar um vídeo de influenciadores/casal apresentando um produto, ou pedir legendas, cortes e efeitos num vídeo curto.
---

# Editar reels (estilo do Gabriel)

Ele não precisa repetir as preferências: siga tudo abaixo por padrão. O pedido dele
sempre vence; quando ele der um ajuste novo, aplique e ofereça gravar aqui como regra.

## Preferências fixas (pedidas por ele)

1. **Cortar as partes vazias**: começo sem fala, pausas (> ~0,45 s viram ~0,13 s de
   respiro) e silêncios longos. Silêncio longo com AÇÃO (abrir o recebido, mostrar o
   produto) não some: vira um trecho acelerado de ~4–5 s.
2. **Acelerar só um pouquinho**: 1,05–1,10× (padrão 1,08×), sem atrapalhar o entendimento.
3. **Zoom in e zoom out** alternando por trecho: "soco" de zoom out (1,14→1,0) no início
   de um trecho, empurrão lento de zoom in (1,0→1,08) no seguinte.
4. **Legenda de DUAS FONTES (referência `reel-ref-01` e o print do Tallis Gomes)**:
   blocos de até ~5 palavras; a frase em sans bold (Montserrat 700, caixa normal,
   branca, sombra suave, sem caixa e sem contorno) e a **última palavra forte do bloco**
   embaixo, GRANDE, em serifa itálica (Playfair Display itálico, creme). Cada palavra
   aparece quando é falada (sobe e acende). O bloco sempre termina numa palavra forte,
   para a ordem de leitura bater com a fala. Fica no meio-baixo (y≈1180 de 1920).
5. **Palavras-chave no fundo, ATRÁS das pessoas e ALTAS** (y≈140), para a cabeça não
   tampar tudo: frases curtas do que está sendo dito (Playfair Display itálico, grande,
   creme CLARO `#F6EFE4` ~90% com sombra suave escura, para aparecer mesmo depois da cor quente de cinema; texto encolhe para caber). Entram LETRA POR LETRA subindo de baixo para cima, com som suave de digitação, recortadas pela segmentação de pessoas.
   Uma a cada ~5–8 s, nos momentos fortes.
6. **Card do Instagram como HOLOGRAMA** de quem está sendo divulgado: GRANDE (~1040 px
   de largura), surge DE BAIXO com efeito sonoro (whoosh + brilho), treme como
   holograma ao entrar e fica atrás da cabeça deles, inclinado em perspectiva, com
   brilho, linhas de varredura e ~60% de opacidade, na altura das cabeças (y≈540) (referência: `reels/projetos/ref-card-holograma-lovable.png`, anúncio da lovable.dev
   com painel flutuando atrás da pessoa). Aparece quando citam a marca e no final no
   "segue lá / arroba". Montar o card do print do perfil: logo em círculo, nome, @,
   descrição, cidade.
7. **Muitos efeitos, com bom gosto**: flash suave nos cortes, entradas com easing,
   palavras subindo ao entrar, grão de filme leve.
8. **Cores neutras** nos textos e elementos: creme `#F4EEE6`, areia/taupe `#C9B79C`,
   marrom-taupe `#786856`, charcoal `#2E2A27`, branco. Escolher a paleta olhando o
   ambiente do vídeo e a cor da marca divulgada, para não brigar com elas.
9. **Cor de CINEMA** (referência: `reels/projetos/ref-cor-cinema-tallis.png`):
   meios-tons quentes e encorpados, sombras levemente frias, altas suaves, contraste
   +, vinheta BEM LEVE (`vignette=angle=PI/8`; ele achou a "fumaça preta" das bordas forte demais), nitidez leve e grão. Preset `COR_CINEMA` no `editar_reels.py`.
10. **Música de fundo que dita o tom sem atrapalhar a narração**: trilha gerada em
    código (`reels/musica.py`, sem direitos autorais; clima `aconchego` = piano de
    feltro, pad quente, ritmo leve, ~84 BPM), ~15 dB abaixo da voz e com ducking
    (abaixa quando falam). Escolher o clima pelo sentimento do vídeo.
11. **Final com esmaecer para preto** (~1,8 s) enquanto a música baixa; deixar ~1,6 s
    de cauda depois da última fala.
12. Áudio da voz: passa-alta 80 Hz e loudnorm. Saída comprimida para o celular (~60 MB), enviada como anexo. Micro-fade (15–20 ms) em cada emenda de corte para não dar "tic"; nada de chiado agudo nos efeitos (chocalho e teclas sempre macios). Saída 1080×1920, 30 fps, H.264, comprimida para o celular (~60 MB; ele baixa pelo app). Enviar como anexo (`display: attach`).

13. **Palavra em destaque NÃO se repete na legenda** (pedido dele): se a palavra-chave
    está na tela (topo/atrás da cabeça), ela sai da legenda naquele trecho, junto com os
    conectivos colados nela ("o ano de início" → some da legenda). Se a linha da legenda
    ficar só com conectivo, a linha inteira sai. Cada palavra aparece UMA vez na tela.
    Implementado em `videos-clientes/dr-lino/brigada-portobello/build_lino.py` (`em_destaque`).
14. **Palavras-chave nunca tampam o corpo nem são tampadas**: medir o topo da cabeça
    quadro a quadro pelo matte e usar só a faixa livre acima dela (linha única
    "2026 *o ano do início*" quando o espaço é curto).

## Variante: reels "na batida" (barbearia, corte, produto, sem fala)

Quando ele mandar fotos/vídeos curtos de um resultado (ex.: corte de cabelo) e pedir
"só efeitos e música", SEM narração, SEM legenda e SEM palavras na tela:
- 10–15 s, trilha phonk/trap com grave (808) gerada por `reels/batida.py` (130 BPM,
  intro de 4 batidas com riser → drop com impacto → golpe final).
- `reels/reels_batida.py config.json`: plano a plano na grade da batida, intercalando
  vídeos e fotos para mostrar todos os ângulos; zoom-soco no bumbo, tremida e separação
  RGB na caixa, giro com desfoque entre planos, flash no drop e no fim, vibração,
  dupla exposição (um vídeo "por cima" do outro), CONTORNO DE RAIO elétrico em volta da
  pessoa (núcleo branco + brilho azul), cor de cinema, grão e esmaecer no fim.
- Trilha `estilo: "trap"` (140 BPM, sino sombrio, chimbal com tercinas, 808) ou `"phonk"`
  (cowbell). Câmera lenta suave (`vel` < 1 mistura quadros), whoosh com brilho em cada
  transição, e cena final `{"logo": true}`: logo da marca no fundo PRETO entrando com
  impacto (escala, RGB, tremor, flash), brilho atravessando e esmaecer.
- Barbearia Rei do Disfarce: logo recortada em `reels/projetos/rei-do-disfarce/logo.png`;
  máx. 12 s, ~4 s de cada vídeo na ordem que ele mandar, sem legenda nem narração.
- Exemplos: `reels/projetos/barbearia-corte/config.json`, `reels/projetos/rei-do-disfarce/config.json`.
- Pegada R&B (ex.: barbeiro Rodrigo, "batida tipo Wonderful do Ja Rule"): trilha `estilo: "rnb"`
  (88 BPM, piano elétrico, sub grave, estalo no 2 e no 4, chimbal com swing, chiado de vinil),
  `"intensidade": 0.5` (soco, tremida, RGB e flash pela metade: "um pouquinho de cada, sem exagero"),
  `"raio_estilo": "fio"` (fio de luz DOURADO e liso no contorno, com um ponto de brilho percorrendo,
  em vez do raio azul), `pre_cor`/`grade` quentes, `lufs` -13. Vídeos HDR do iPhone (HLG) são
  convertidos para SDR automaticamente. Exemplo: `reels/projetos/rodrigo-barbeiro/config.json`.
- MODELO DO CAPCUT que ele mandar ("quero igual"): abrir o link (curl segue para
  `capcut.com/template-detail/...`; a prévia está em `og:video:secure_url`), medir os cortes
  quadro a quadro (diferença entre quadros) e copiar a linha do tempo EXATA, trocando o assunto
  pelo material dele. Ele insere a música original depois no app, então entregar SEM ÁUDIO e
  com os cortes nos mesmos tempos do modelo (música começando do 0). Modelo "Homage X No Batidão"
  (21,7 s, ~117 BPM) já recriado em `reels/capcut_homage.py` (config de exemplo:
  `reels/projetos/rodrigo-barbeiro/homage.json`): abertura com revelação em faixa, chicotes a cada
  4 tempos, telas divididas, glitch de listras, rabiscos de luz, flashes e cortes secos no final.
  Ele AMOU o recorte: nas telas divididas a pessoa (só o cliente sentado, nunca o barbeiro) é
  recortada e salta por cima dos blocos (`recorte`), cópias recortadas entram deslizando
  (`adesivos`) e metade dos rabiscos de luz passa por trás dela. Usar planos só com o cliente.
  IMPACTO (`impactos`): nos cortes de chicote, o recorte do PRÓXIMO plano vem flutuando de baixo
  ou do lado, acelera, bate no recorte da tela e toma o lugar dele no corte, com estouro (flash),
  tremor, giro leve e separação RGB. É o efeito favorito dele nesse modelo.

## Variante: fala andando na rua + antes e depois em cards de vidro (político)

Quando ele mandar um vídeo bruto de alguém falando e andando, um ÁUDIO DE MICROFONE à parte
e fotos de antes/depois (ex.: Yuri Teca, demandas atendidas pela prefeitura):
- Sincronizar o áudio do microfone com o do vídeo por correlação cruzada do envelope e
  conferir em 4 pontos (deriva < 5 ms). Usar só a voz do microfone; o áudio da câmera fica mudo.
- Cortes pontuais: tirar só o início vazio e hesitações longas ("ééé"), com soco de zoom no corte.
- Identificar antes/depois pela DATA das fotos (EXIF) e casar os pares pelo lugar (folha lado a lado).
- Fotos em CARDS DE VIDRO 3D (perspectiva, `rotateY` ±24°, borda branca fina, `backdrop-filter`),
  atrás dele (camada sob a máscara da pessoa): ANTES entram de lado enquanto ele cita as ruas;
  depois cada par volta (de lado, de baixo ou saindo de trás da cabeça) e vira DEPOIS com uma
  cortina de vidro + linha de luz + brilho, com som de brilho. Gancho: um par já no quadro 0 virando.
- Palavras-chave só nas palavras fortes (sans 900 + cursiva Great Vibes), umas subindo de trás da
  cabeça, outras na frente; ruas e nomes (prefeito, deputado) numa pílula de vidro que digita.
- Legenda fina (Montserrat 300), palavra acende quando é falada, numa pílula translúcida.
- Música de "jornada" bem baixa (~−31 LUFS sob a voz em −15), crédito CC BY na legenda do post.
- Lições: palavra "atrás da cabeça" só funciona com zoom da câmera ≤ 1,03 naquele trecho e o texto
  acima do topo da cabeça; evitar `backdrop-filter`/`filter: blur` em dezenas de elementos
  (limite ~40, senão o render pode sair preto); `data-color-grading` no vídeo de máscara (webm com
  alfa) mantém a transparência, então a cor da pessoa recortada bate com o fundo.
- FEEDBACK DELE (aprovou o vídeo, mas pediu para a próxima): as demandas precisam ficar MAIS VISÍVEIS.
  Os cards atrás dele ficaram parcialmente tapados pelo corpo e passaram rápido. Na próxima:
  cards maiores (ocupando boa parte da largura) e na FRENTE ou num espaço livre ao lado dele,
  segurar cada antes/depois por mais tempo (≥ 2 s no DEPOIS), em alguns momentos um antes/depois em
  tela cheia ou dividida (split) com legenda curta da rua, e deixar o "atrás da cabeça" só para as palavras.
- Projeto modelo: `videos-clientes/yuri-teca/demandas-atendidas-rua/` (build.py gera o index.html).

- Projeto modelo 2 (médico/político, Portobello): `videos-clientes/dr-lino/brigada-portobello/` —
  selo da logo do lugar subindo de trás da cabeça, carrossel 3D das artes da campanha
  atrás dele, fim esmaecendo para off-white com SÓ a logo oficial (sem número/endereço).
  Lição HyperFrames: `fromTo` cujo "from" tem opacity precisa de `opacity` no "to" também,
  senão o elemento não aparece no render.

## Sempre usar as skills e referências do repositório (pedido dele)

Antes de editar, ler na branch `main` as skills `hyperframes` (contrato + `references/types/vertical.md`,
`types/music.md`, `motion.md`), `hyperframes-registry`, `media-use`, `video-use` e `referencias-visuais`, e seguir:
- QUADRO 0 = GANCHO: o resultado/rosto já no primeiro quadro, nítido, nunca preto nem logo.
- 3–5 tipos de transição, cada uma com causa na tela; cortes secos só dentro da cena.
- Densidade de cortes segue a energia da música (nem todo corte em toda batida).
- Grade de batidas calculada por índice (`npx hyperframes beats` para conferir).
- Cor por `npx hyperframes media-treatment`; efeitos de shader não saem no render por software:
  fazer falha/RGB como asset pronto com ffmpeg.
- Autoavaliação no MP4 final (quadros nos cortes, loudness) antes de entregar; registrar em REVIEW.md.
- Projeto modelo: `reels/projetos/rei-do-disfarce/hyperframes/`.

## Ferramentas (pasta `reels/` do repositório)

- `reels/transcrever.py <video_ou_audio> words.json [medium]`: transcrição palavra a
  palavra local (faster-whisper; `pip install faster-whisper`). Conferir nomes próprios
  e corrigir no config (`correcoes`), ex.: "Dosseria" → "Doceria".
- `reels/editar_reels.py config.json`: faz cortes, base com cor, zoom, palavras-chave e
  card-holograma atrás das pessoas, trilha, whoosh, grão e esmaecer (mediapipe `selfie_multiclass_256x256.tflite`, baixar de
  storage.googleapis.com/mediapipe-models), legenda e flash. Fontes Montserrat e
  Playfair Display (google/fonts no GitHub) em `fonts/` ao lado do config.
- `reels/musica.py trilha saida.wav <seg> [clima]` / `musica.py whoosh saida.wav`: trilha e efeito sonoro.
- Exemplo completo de config: `reels/projetos/doceria-da-eva/config.json`.

## Passo a passo

1. Baixar o vídeo (link do iCloud: abrir com Playwright, capturar as respostas de
   `ckdatabasews` e baixar `resOriginalRes`). Ver orientação, duração e uma folha de quadros.
2. Transcrever e ler a fala inteira; anotar os instantes das palavras fortes.
3. Montar o card da marca a partir do print do perfil (se houver).
4. Escrever o config (palavras-chave curtas e no tom do vídeo, cards, correções) e rodar.
5. Conferir uma folha de quadros do resultado (legenda legível, palavras atrás das
   pessoas, card visível, nada cortado no meio da frase) antes de entregar.
6. Entregar o MP4 com SendUserFile e sugerir uma legenda de post com o @ da marca.

## Referências

- Skills de edição mais completas no repositório (branch main): `short-form-edit`,
  `cut-silences`, `edit-video`, `hyperframes`, `style-library`, `referencias-visuais`.
  Consultar para ideias de ritmo, gancho nos 3 primeiros segundos e estilos.
