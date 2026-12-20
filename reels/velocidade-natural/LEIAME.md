# Vídeo acelerado com aparência natural (rampa de velocidade + motion blur)

Problema: o vídeo acelerado mostra que está acelerado nos movimentos do corpo (viradas de cabeça rápidas e "picotadas").

Solução usada no vídeo do jet (dez/2026):
1. **HDR (HLG, iPhone) → SDR**: `zscale=t=linear:npl=203 … tonemap=hable`.
2. **Interpolação para 120 fps**: `minterpolate=fps=120:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`.
3. **Rampa de velocidade** (`jet_ramp.py`): velocidade 1,0 (a aceleração dele) no geral e 0,6 nas viradas de cabeça (`TURNS`), com rampas suaves de 0,22 s em cosseno.
4. **Motion blur de obturador** (`jet_pick.py`): escolhe os quadros dos 120 fps conforme a rampa, depois `tmix=frames=3` e `fps=30`. O borrão natural esconde a cara de vídeo acelerado.
5. **Cor** (`grade.txt`): contraste, céu mais azul, água menos amarela e pele sem laranja. Depois, scale para 1080×1920 com lanczos.
6. **Áudio**: `atempo` por trecho, seguindo a mesma rampa.
