---
name: edit-legendas
description: "Faz as legendas e os textos de uma peça a partir da transcrição: legenda estilo reels palavra a palavra com os destaques do mapa, .srt para o YouTube, nome e cargo de quem fala e os textos do mapa. Entrega no Shotcut e um MP4 para revisar. Use em /edit-legendas <peça>, depois da edit-camera."
---

# edit-legendas

Todo texto que aparece na tela, e o `.srt`. O texto vem do que foi falado; o estilo vem do perfil.

- **Lê:**
  - os cortes aprovados e a transcrição por palavra dos segmentos (por script);
  - o mapa (`destaque`, `nome`, `texto`, `abertura`, `encerramento`);
  - os materiais (grafia dos nomes e termos);
  - o enquadramento da câmera (onde está o rosto) e o perfil.
- **Escreve:**
  - `pecas.<id>.legendas` (formato, blocos `lg001`…, nomes `nm01`…, textos `tx01`…, `base`);
  - os arquivos de texto ou de vídeo em `_CLAUDE\legendas\<id>\`;
  - o `.srt` (YouTube);
  - a entrega `.mlt` + MP4.
- **Próximo passo:** `/edit-som <peça>`

Se `<peça>.camera` não estiver `concluido`, pare.

## Formato: decidir no primeiro uso, com teste
Há duas opções. A primeira peça decide, com um teste curto; anote a escolha no `FERR\montagem.md` e nesta skill.
- **A. Texto do Shotcut:** um filtro de texto por bloco, na trilha V3.
  - A pessoa corrige uma palavra direto no Shotcut.
  - O estilo é mais limitado: fonte, contorno, caixa, animação simples.
- **B. HyperFrames:** HTML renderizado com transparência (MOV ProRes 4444 ou WebM com alfa) na trilha V3.
  - O estilo é livre: a palavra que acende, o pop, o destaque com cor.
  - Corrigir uma palavra exige um render novo, feito pelo Claude. Antes de construir, leia a skill `hyperframes` e o guia `hyperframes.md` da skill `fluxo-de-edicao`.

**O teste:** as duas opções na mesma frase de 10 s. A pessoa compara no celular e no Shotcut (abre, toca sem travar). Confira também se o melt renderiza o vídeo com alfa igual ao Shotcut.

**Sugestão:** B para reels, onde o estilo vende; `.srt` para o YouTube.

## Texto
- **Fonte de verdade:** a transcrição por palavra dos segmentos da peça, no tempo da peça.
  - Nunca reescreva o que foi falado.
  - Corrija só a grafia: nomes e termos dos materiais.
  - Uma muleta que ficou no corte ("é…", "tipo") sai só da legenda, se o perfil pedir.
- **Reels, palavra a palavra:**
  - blocos de 1–4 palavras, até ~16 caracteres por linha, 1–2 linhas;
  - a quebra segue a fala (pausa, vírgula, fim de ideia), nunca separando o artigo do substantivo;
  - a palavra atual acende, e os destaques do mapa usam a cor ou o tamanho do perfil;
  - sem ponto final; números em algarismo.
- **Posição no reel:**
  - dentro da área segura do Instagram, fora dos ~20% de baixo e da coluna de botões da direita. Em 1080x1920, a legenda fica entre ~55% e 72% da altura;
  - nunca sobre o rosto: confira com o enquadramento da câmera;
  - confira a área segura atual do Instagram na primeira vez.
- **Tempo:**
  - o bloco aparece no início da primeira palavra (pode ser 1–2 frames antes) e some no fim da última;
  - se o vão até o próximo bloco é menor que 0,3 s, emende.
- **YouTube (`.srt`):**
  - linhas de até ~42 caracteres, no máximo 2 linhas, 1–6 s por legenda, frase inteira quando couber;
  - no tempo da peça, em `Renders\<id>_vNN.srt`, com a mesma versão do render final;
  - legenda queimada no vídeo, só se o perfil pedir.
- **Nomes na tela:** nome e cargo dos materiais, no estilo do perfil.
  - Ficam 3–4 s, com entrada e saída curtas.
  - No vertical, vão no terço superior ou acima da legenda, sem cobrir o rosto.
- **Textos do mapa:** pergunta da entrevista, número, título. O logo do evento, se o mapa pedir, sai de `Materiais\`.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `legendas.py` | palavras → blocos no tempo da peça (reels) e `.srt` (YouTube) | tempo da peça pelos segmentos; frames; quebra pela fala; grafia dos materiais |
| formato A ou B | blocos → filtros de texto (A) ou projeto HyperFrames + render com alfa (B) | área segura; rosto; versão fixa do HyperFrames por evento (anotar no estado) |
| `entregar.py` | já existe: acrescenta a V3 | versão nova |

Na primeira vez, escreva os scripts que faltam, teste, faça o commit e anote o uso aqui.

## Passo a passo
1. Status da peça. Diga quantos aprendizados estão abertos. Confira a volta do Shotcut.
2. **Primeira peça de todas:** o teste de formato. Espere a escolha da pessoa.
3. Blocos de legenda, nomes e textos. Confira a grafia de todo nome próprio contra os materiais.
4. Construa no formato escolhido. No formato B, o render roda em segundo plano, e confira 2–3 quadros sobre a câmera.
5. Entrega: `.mlt` + MP4 de revisão (+ `.srt`).

## Resumo no chat
Curto:
- quantos blocos;
- os destaques usados;
- os nomes na tela;
- as palavras de grafia duvidosa (a pessoa confirma);
- os caminhos.

Marque `<peça>.legendas` como `aguardando_aprovacao`.

## Revisão
Por id ou por tempo: "lg023 é 'Anna' com dois n", "nm01 cargo errado", "tira o destaque do lg040", "legenda mais para cima". A grafia corrigida vira aprendizado e vai para os termos dos materiais.

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados e sugira `/clear` e `/editar`.

## Perfil
Leia `estilo-legendas.md` e `identidade.md`, em `FERR\perfis\<perfil>\`.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa. Nunca sobrescreva um arquivo entregue.
- Fale com a pessoa em português, de forma curta.
