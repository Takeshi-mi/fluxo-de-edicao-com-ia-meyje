---
name: edit-som
description: "Faz o som de uma peça: limpa e nivela a voz gravada no celular, encaixa a música com ducking (abaixa quando há fala) e põe poucos efeitos sonoros, só nos momentos fortes do mapa. Entrega no Shotcut, com cada som na trilha dele, e um MP4 para revisar. Use em /edit-som <peça>, depois da edit-legendas."
---

# edit-som

O som entra por último, com o corte, a imagem e os textos travados: o som segue o que se vê.

- **Lê:**
  - os cortes;
  - o mapa (itens `som`, `abertura`, `encerramento`);
  - os eventos visíveis da câmera e das legendas;
  - a música da peça e as batidas;
  - o perfil (`estilo-som.md`);
  - a biblioteca `FERR\sons\`.
- **Escreve:**
  - `pecas.<id>.som`: voz, música com ducking, efeitos `sfx01`… e `base`;
  - a voz tratada em `_CLAUDE\audio\voz\`;
  - os sons usados, copiados para `_CLAUDE\sons\<id>\`;
  - a entrega `.mlt` + MP4.
- **Próximo passo:** `/edit-final <peça>`

Se `<peça>.legendas` não estiver `concluido` (ou `nao_precisa`), pare.

## 1. Voz (sempre)
- O celular em evento pega barulho de fundo, eco e volume variável. A voz passa por uma cadeia, aplicada no arquivo de origem inteiro, uma vez, e reaproveitada pelas outras peças:
  1. passa-alta em ~80 Hz;
  2. redução de ruído;
  3. compressão leve;
  4. nivelamento.
- **Redução de ruído:** na primeira vez, teste as opções num trecho barulhento (`afftdn` e `arnndn` do FFmpeg, ou DeepFilterNet) e escolha pelo resultado. Anote a escolha e os parâmetros aqui.
- **Não exagere:** voz "de lata" é pior que um pouco de ruído. Aplauso e risada da plateia fazem parte do momento.
- A voz tratada vai para `_CLAUDE\audio\voz\<vídeo>.wav`, no mesmo tempo do original (mesma duração, sem deslocar).
  - Na A1 `voz`, ela usa os mesmos cortes da V1.
  - O áudio da V1 fica mudo.
- **Nivelamento:** a voz fica consistente entre os segmentos e entre os celulares. O alvo de loudness da peça (perfil) é medido na etapa final.
- Fades de 2 frames em toda junção.

## 2. Música
- **Recap:** a música é a base, já cortada no trecho pela `edit-cortes`. As falas dentro do recap ganham ducking.
- **Fala com música de fundo** (se o mapa ou o briefing pedir):
  - a música fica bem abaixo da voz (perfil);
  - abaixa ~0,2 s antes da fala e volta ~0,5 s depois da pausa;
  - sobe nos respiros e no fim.
- O ducking é feito em keyframes de ganho no clipe de música (A2), calculados pelas falas no tempo da peça, e fica editável no Shotcut.
- A música entra e sai em ponto musical: no início de um compasso; no fim, na resolução, ou com fade de 1–2 s.
- **Reels com música em alta:** se a pessoa vai pôr a música no Edits, a música daqui é só guia, ou nenhuma. A `edit-final` exporta também a versão sem música.

## 3. Efeitos (poucos, só nos fortes)
- **O som segue o que se vê.** Entram só os momentos `som` do mapa e os eventos visíveis fortes: punch de ápice, entrada de cobertura com impacto, abertura, encerramento.
  - Jump cut, base automática e aproximação lenta não levam som.
  - Corte e zoom sob a cobertura não aparecem: sem som.
- **Um protagonista por momento:** no máximo 2 camadas (principal + grave), e só nos momentos mais fortes.
- **Sincronia:**
  - o transiente do impacto cai no frame do evento;
  - o **pico** do whoosh cai no frame da troca ou da chegada;
  - pop e clique começam no evento;
  - pode vir 1 frame adiantado, para casar com a percepção.
- **Combinar com o movimento:** grande e lento pede som grave e longo; pequeno e rápido pede som curto e agudo.
- **Não repita** o mesmo arquivo em menos de ~20 s.
- **Nível:** bem abaixo da voz, com os números por categoria do perfil e um teto de pico. Nada mais alto que a voz, salvo um momento intencional.

## 4. A biblioteca (`FERR\sons\`)
- Pastas por categoria (whoosh, impacto, grave, riser, pop, clique…) e um índice gerado por script. Para cada som, o índice guarda:
  - a duração útil;
  - o **tempo até o pico**;
  - a forma (ataque seco, crescendo);
  - o brilho;
  - a licença e a origem.
- **Licença clara, sempre:** de preferência CC0 ou uma licença que dispensa crédito. CC BY exige crédito na descrição: anote em `sons\creditos.md`. Som sem licença clara não entra.
- **Primeira vez de todas:** a biblioteca está vazia. Proponha montar uma inicial pequena, com 3–5 sons de cada categoria principal. Pesquise as fontes gratuitas atuais e as licenças, e baixe só com o "sim".
- **Faltou um som:** é melhor nenhum que um ruim. Anote em `sons\faltando.md`.
- **Sons novos** entram por `sons\_entrada\`: o Claude confere a licença, separa por categoria, padroniza e atualiza o índice.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `voz.py` | cadeia de limpeza da voz por arquivo de origem; mede loudness | mesma duração do original; não exagerar no filtro |
| `musica_ducking.py` | keyframes de ganho da música pelas falas | tempo da peça; ponto musical |
| `sfx.py` | eventos + rascunho do Claude → arquivo, alinhamento pelo pico, nível, trilha | pular o silêncio inicial do arquivo; sem sobrepor na mesma trilha; repetição |
| `sons_indice.py` | índice da biblioteca | pico e duração útil medidos, não estimados |
| `entregar.py` | já existe: acrescenta A1, A2 e A3 e silencia o áudio da V1 | versão nova |

Na primeira vez, escreva os scripts que faltam, teste, faça o commit e anote o uso aqui.

## Passo a passo
1. Status da peça. Diga quantos aprendizados estão abertos. Confira a volta do Shotcut.
2. Voz tratada (em segundo plano, se faltar). Na primeira vez, faça o teste de redução de ruído e a pessoa escuta.
3. Música e ducking.
4. O Claude escreve o rascunho dos efeitos: para cada som, o evento, a camada, a categoria e o alinhamento. O script escolhe o arquivo, alinha e nivela, e avisa sobre som não achado, repetição ou dois principais colados.
5. Entrega: `.mlt` + MP4 de revisão. Nos clipes, o nome segue `sfxNN <som>` e o nível vai no ganho do clipe.

## Resumo no chat
Curto: a voz (o que foi aplicado e o loudness), a música (o nível sob a fala), a lista dos efeitos com tempo e momento, os avisos e os caminhos. Marque `<peça>.som` como `aguardando_aprovacao`.

## Revisão
- Por número: "sfx03 mais baixo" (3 dB a menos), "sfx05 tira", "troca o sfx07" (outro som do mesmo papel), "sfx03 um frame antes", "música mais baixa na fala", "voz menos filtrada".
- Se a pessoa ajustar um nível no Shotcut e aprovar assim, anote a diferença: é aprendizado para o perfil.

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados e sugira `/clear` e `/editar`.

## Perfil
Leia `FERR\perfis\<perfil>\estilo-som.md`: densidade, níveis por categoria, música sob a fala e loudness alvo.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa. Nunca sobrescreva um arquivo entregue.
- Fale com a pessoa em português, de forma curta.
