# Yuri — demandas atendidas (Bairro da Luz)

Reels de 52,6 s (1080×1920). Ele anda pela rua e conta que os pedidos de retirada de entulho
feitos à Prefeitura foram atendidos em menos de 72 horas. As fotos de antes e depois aparecem em
cards de vidro 3D, por trás dele.

## Material

- Vídeo bruto do álbum do iCloud "Novo" (720×1280, 57 s). Áudio do microfone: `Rua_Pasteur_8.m4a`.
- Sincronização: microfone = vídeo + 50,0626 s. Conferido em 2, 20, 40 e 52 s, com deriva menor que 1 ms.
- Trecho usado: 1,5 s a 55,9 s do vídeo. Foi cortado um "ééé" entre 9,12 s e 10,88 s, com um soco de zoom no corte.
- Pares de fotos, com o antes em 07/12 e o depois em 10/12, casados pelo lugar:

| Par | Antes | Depois |
|---|---|---|
| p1 | IMG_0879 | IMG_0963 |
| p2 | IMG_0883 | IMG_0964 |
| p3 | IMG_0876 | IMG_0961 |
| p4 | IMG_0872 | IMG_0967 |
| p5 | IMG_0866 | IMG_0965 |
| p6 | IMG_0860 | IMG_0966 |

As fotos IMG_0965, IMG_0966 e IMG_0967 só vieram em 360×480 e foram ampliadas.

## Correções da transcrição

- "Intúlio" → entulho
- "Pasteu" → Pasteur
- "Filippinho Raves" → Felipinho Ravis
- "Dudu Reina" mantido

## Como refazer

1. Gerar o recorte: `tools/matte.py video.mp4 1.5 1.0 54.4 assets/rua`. Isso gera `assets/rua.mp4` e `assets/rua_matte.webm`, e precisa de `SELFIE_MODEL` apontando para `selfie_multiclass.tflite`.
2. Gerar a voz e a música com ffmpeg. Os comandos estão no histórico, e os alvos são voz em −15 LUFS e música em −31 LUFS.
3. Gerar o `index.html` e o `assets/sfx/sfx.wav`: `python3 build.py words.json .`
4. Conferir e renderizar:
   - `npx hyperframes@0.10.15 check`
   - `npx hyperframes@0.10.15 render -o renders/yuri-demandas.mp4 --quality delivery --max-bitrate 9M`

As mídias pesadas (vídeo, máscara e áudios) não ficam no repositório.

## Créditos (obrigatório na legenda do post)

Música: "Inspired" — Kevin MacLeod (incompetech.com), licença CC BY 4.0.
Os efeitos sonoros foram gerados em código e não exigem crédito.
