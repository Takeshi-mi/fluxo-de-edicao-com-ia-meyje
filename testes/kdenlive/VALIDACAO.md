# Validação do formato Kdenlive

21/11/2026 · Kdenlive 26.08.3 · melt 7.43.0 · gerador: `scripts/kdenlive_mlt.py` · teste: `scripts/teste_kdenlive.py` (mesmo projeto do teste do Shotcut)

## Confirmado pelo render do melt
- [x] Mesmos cortes, zooms, pan vertical, efeito sonoro e fades do teste do Shotcut. Diferença entre os renders: PSNR 38 dB no 16:9 e 45 dB no 9:16 (visualmente iguais).
- [x] O efeito entra no frame 209, a -12,9 dB. Os fades batem com os do Shotcut.

## A conferir no Kdenlive (pela pessoa)
- [ ] abre os dois projetos sem erro e sem pedir para trocar de perfil (o vertical a 29,97 não existe na lista do Kdenlive)
- [ ] trilhas: V1 "camera", A1 "camera (audio)", A2 "sfx"; vídeo e áudio de cada clipe agrupados
- [ ] 3 marcadores (guias) com texto e cor
- [ ] efeito Transform com keyframes no s003
- [ ] fades de áudio nas pontas

## Armadilhas encontradas (2 bugs pegos pela conferência do render)
- Os efeitos não ficam em arquivos na instalação: vêm embutidos no executável. Fonte: código da tag v26.08.3 (`data/effects`).
- A documentação oficial do formato tem as seções de filtros e mixes como "TODO". O formato foi copiado de `tests/dataset/test-keyframes.kdenlive`.
- Filtro dentro de `<entry>`: a posição que ele vê é a do arquivo de origem. Sem in/out, os keyframes caem adiantados (bug 2); in/out relativos ao clipe fazem o fade nunca ser aplicado (bug 1). Correto: in/out no tempo da origem, e keyframes relativos ao `in`.
- O clipe de câmera vira duas peças (vídeo em V, áudio em A), ligadas por um grupo "AVSplit" em JSON.
- O motor de zoom do Kdenlive (`qtblend`) renderizou mais rápido que o `affine` do Shotcut: 9 s contra 12 s (16:9) e 8 s contra 19 s (9:16).
