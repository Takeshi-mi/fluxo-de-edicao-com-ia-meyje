---
name: edit-camera
description: "Executa a parte de imagem do mapa de uma peça: zoom alternado nos cortes, punch nas frases fortes, reenquadramento 9:16 seguindo o rosto e as imagens de cobertura sobre a fala, com o rosto longe de nomes e legendas. Entrega no Shotcut com keyframes editáveis e um MP4 para revisar. Use em /edit-camera <peça>, depois da edit-mapa."
---

# edit-camera

Põe em prática a parte visual do mapa: o enquadramento, a base de zooms, as ênfases e a cobertura. O resultado vai para o Shotcut como keyframes no filtro Size, Position & Rotate de cada clipe, que a pessoa pode editar, mais os clipes de cobertura na V2.

- **Lê:** os cortes e o mapa aprovados, `visual` (cenas, rostos), o formato da peça e o perfil.
- **Escreve:**
  - `pecas.<id>.camera`: `movimentos` (`cam01`…), `cobertura` (`cb01`…) e `base`;
  - o cache de rostos em `_CLAUDE\visual\rostos\`;
  - os eventos para o som;
  - a entrega `.mlt` + MP4.
- **Próximo passo:** `/edit-legendas <peça>`

Se `<peça>.mapa` não estiver `concluido`, pare. Se o corte mudou depois do mapa, avise antes.

## 1. Enquadramento
- **Vertical a partir de bruto deitado:** recorte 9:16 que segue o rosto. O rosto vem do YuNet, rodado em resolução reduzida e guardado em cache por vídeo.
  - **Suavize:** com zona morta (o recorte só anda quando o rosto sai de uma faixa central) e movimento lento, com curva. Nada de tremer seguindo cada quadro.
  - **Duas pessoas (entrevista):** enquadre quem fala, pela transcrição. A troca de uma para a outra acontece no corte ou com movimento suave. Se as duas cabem, use um plano mais aberto.
  - **Sem rosto** (cobertura, palco distante): o centro de interesse vem do mapa ou do movimento; na dúvida, o centro.
  - **Altura dos olhos:** ~35% da altura do quadro, com espaço em cima. Confira em todo plano fechado.
  - Nunca mostre a borda do quadro: o `escala()` do `shotcut_mlt.py` limita o deslocamento à margem.
- **Bruto em pé num reel:** escala 100%, sem recorte.
- **Bruto em pé num 16:9:** evite. Se precisar, ponha atrás um fundo desfocado do próprio clipe.

## 2. Base automática (por script)
- **Alternância de planos:** a cada corte, o plano troca entre aberto e fechado, com os valores do perfil. Isso disfarça o jump cut.
  - O plano de cada corte é escolhido pelo lugar onde a câmera **de fato** terminou no segmento anterior.
  - O primeiro segmento e um cenário novo começam abertos.
  - Um corte com mudança de plano menor que 5% gera um aviso.
- **Aproximação lenta** por segmento (valor do perfil), somada à base no mesmo filtro: o script combina as duas.
- **Na vertical,** a escala soma com o recorte: o "100%" é o recorte 9:16 que preenche a tela.
- **Resolução:** zoom além do que a fonte aguenta perde nitidez. Um bruto 4K num quadro 1080 aguenta ~200%; um 1080 em 1080, só uns 10–15% a mais. Avise quando passar.

## 3. Itens do mapa
- **Punch:** entra acima do alvo e assenta (força e duração no perfil), com curva `expo.out`. Ele parte de onde a câmera está.
- **Zoom com intenção:** curva por papel: chegada `expo.out`, aceleração `expo.in`, movimento contínuo `sine.inout`.
- **Cobertura:**
  - vai na V2, com corte seco (ou na batida, se houver música), no formato da peça (preenchendo o quadro);
  - o clipe de cobertura não tem áudio próprio (o ambiente baixo fica a cargo da etapa de som);
  - sob a cobertura a câmera não aparece: não gaste movimento ali. O plano depois da cobertura é escolhido pelo que fica bom, e não precisa alternar.
- **Textos:** o rosto fica longe da área do nome e da legenda, conforme o mapa. No reel, a legenda fica entre ~55% e 72% da altura, e o rosto no terço superior.

## 4. Cuidados (cada um pareceu bug quando aconteceu)
- Nada de salto de escala instantâneo no meio de um take visível. Salto, só onde fica escondido: no corte ou na saída de uma cobertura.
- Todo movimento parte de onde a câmera está. Partir de outro valor faz a câmera "pular" antes de andar.
- Não inverta a direção no corte: acelerar para dentro e, depois do corte, chegar mais fechado e recuar parece sem sentido.
- Uma coisa por vez em cada camada: dois movimentos de escala, ou dois de posição, ao mesmo tempo brigam.

## 5. Keyframes no Shotcut
- **A curva é do próprio keyframe** (letras do MLT em `CURVAS`, no `shotcut_mlt.py`). Use poucos keyframes, que a pessoa consegue editar, e não keyframes densos.
- Já foram medidas: linear, `quad.out`, `expo.out`, `sine.inout` e `expo.in`. Antes de usar outra curva, confira com um teste curto e anote em `VALIDACAO.md`.
- Os keyframes são relativos ao começo do clipe. O `in` e o `out` do filtro ficam no tempo de origem: o `shotcut_mlt.py` já faz isso.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `rostos.py` | YuNet por vídeo, em resolução reduzida, com cache | rotação; vários rostos; quadros sem rosto |
| `camera.py` | base + movimentos do Claude + enquadramento → keyframes por clipe; avisos de conflito; eventos para o som | partir de onde a câmera está; sem borda; olhos a ~35%; uma coisa por camada |
| `entregar.py` | já existe (ver cortes): acrescenta a câmera e a cobertura | versão nova |

Na primeira vez, escreva os scripts que faltam, teste, faça o commit e anote o uso aqui.

## Passo a passo
1. Status da peça. Diga quantos aprendizados estão abertos. Confira a volta do Shotcut, se a pessoa mexeu no último `.mlt`.
2. Rostos (em segundo plano, se faltar o cache).
3. O Claude escreve o rascunho numerado: `cam01`… (o quê, onde, com palavra, tempo ou corte, duração, curva, de quanto a quanto) e `cb01`… (cena, de onde a onde, sobre qual segmento).
4. O script calcula tudo e avisa conflitos. Corrija antes de mostrar.
5. Entrega: `.mlt` + MP4 de revisão.

## Resumo no chat
Curto: quantos movimentos e de que tipo, as coberturas, os avisos e os caminhos. Marque `<peça>.camera` como `aguardando_aprovacao`.

## Revisão
- Por número: "cam07 mais lento", "cam05 mais forte", "cb03 outra imagem", "no s014 sem punch", "rosto mais para cima no s002".
- Ajuste feito à mão no Shotcut não volta para o plano: peça por número.
- Anote os aprendizados: "punch mais sutil" é gosto e vai para o perfil.

## Aprovação
Marque `concluido`. Os eventos visíveis (punch, entrada de cobertura com impacto, chegada rápida) ficam no estado para a etapa de som. Sugira `/clear` e `/editar`.

## Perfil
Leia `FERR\perfis\<perfil>\estilo-camera.md`: os planos aberto e fechado, a força e a duração do punch, a aproximação lenta e a altura dos olhos.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa. Nunca sobrescreva um `.mlt` entregue.
- Fale com a pessoa em português, de forma curta.
