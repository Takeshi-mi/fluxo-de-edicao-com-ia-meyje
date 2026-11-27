# Validação do formato Shotcut

21/11/2026 · Shotcut 26.11.15 · melt 7.43.0 · gerador: `scripts/shotcut_mlt.py` · teste: `scripts/teste_shotcut.py`

## Confirmado pelo render do melt (conferido quadro a quadro)
- [x] Cortes em frames inteiros a 29,97 fps: 4 segmentos de 90 frames, cada borda no frame exato (tl 90 → "frame 240", tl 180 → B "frame 30", tl 270 → "frame 420").
- [x] Size, Position & Rotate (`affine`) com keyframes: plano fechado fixo (125%), punch (100→115% em 9 frames), aproximação lenta (100→110%).
- [x] Projeto vertical 1080x1920 a partir de fonte 1920x1080, com pan seguindo um ponto (cx 0,3 → 0,7).
- [x] Curvas medidas contra as fórmulas: `''` linear, `e` quad.out, `q` expo.out, `c` sine.inout, `p` expo.in, `$` natural, `~` suave. As outras letras seguem a tabela do MLT, mas ainda não foram medidas.
- [x] Trilha de áudio (A1) com clipe posicionado: o efeito entra no frame exato (209).
- [x] Ganho: pedido -12 dB, medido -12,9 dB (a diferença é a perda do AAC).

## A conferir no Shotcut (pela pessoa)
- [ ] abre os dois projetos sem erro
- [ ] trilhas "V1 camera" e "A1 sfx" com os clipes s001–s004 e "sfx01 impacto"
- [ ] 3 marcadores visíveis, com texto e cor
- [ ] filtro Size, Position & Rotate editável no s003, com os keyframes visíveis
- [ ] fades de áudio nas pontas dos clipes
- [ ] o que toca no Shotcut bate com o MP4 do melt

## Armadilhas encontradas
- No melt, o produtor `color` tem tamanho próprio dentro do `affine`. Para testar curvas, use vídeo.
- `-attach-cut` na linha de comando do melt não aplicou o `affine`. Use sempre o projeto em XML.
- Keyframe de filtro é relativo ao primeiro frame do clipe; o `in`/`out` do filtro fica no tempo da origem.
- O fade de áudio do Shotcut tem no mínimo 2 frames.
