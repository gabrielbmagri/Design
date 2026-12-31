# Rei do Disfarce: papel "Meu trabalho é a hora favorita de alguém"

São duas imagens para story (1080×1920). Partem das fotos da barbearia com a mão em pinça e colocam um papel
escrito à mão no lugar do que segurava a pessoa da imagem original. O @ é `@REI_DO_DISFARCE`.

- **`papel.py`:** desenha o papel com a fonte Architects Daughter e cada letra com uma pequena variação, para
  parecer escrito à mão. Depois curva um pouco o papel, aplica a perspectiva e a luz da cena e põe os dedos
  na frente do papel, com a máscara de pele do MediaPipe (com a unha preenchida) e uma sombra leve. Por fim,
  corta em 9:16.
- **Para rodar:** `python3 papel.py <pasta>`. A pasta precisa ter `f1.jpg`, `f2.jpg`, `skin1.npy`, `skin2.npy`
  e `fonts/`.
