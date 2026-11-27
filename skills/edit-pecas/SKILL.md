---
name: edit-pecas
description: "Propõe as peças que o evento rende (vídeo do YouTube, reels, recap), com os trechos de cada uma e o porquê, para a pessoa aprovar. Use em /edit-pecas, depois da edit-preparar, ou para acrescentar peças a um evento."
---

# edit-pecas

Um evento rende vários vídeos. Esta etapa olha todo o material e propõe as peças: qual vídeo, de que tipo, em que formato, com quais trechos e por quê. Não corta nada: a `edit-cortes` faz cada peça.

- **Lê:**
  - o briefing, `materiais` e `midia` (tipos e durações);
  - as transcrições por frase (`*_frases.txt`) e as notas de edição;
  - `visual` (notas técnicas; folhas de contato só quando precisar) e `musicas`.
- **Escreve:**
  - o bloco `pecas`, com uma entrada por peça aprovada e as etapas da peça como `pendente`;
  - `_CLAUDE\pecas.md`, a proposta legível.
- **Próximo passo:** `/edit-cortes <peça>`, uma peça por vez.

Se `preparar` não estiver `concluido`, pare e sugira terminá-la.

## Ofício
- **O briefing manda.** Se a pessoa disse quais vídeos quer, proponha esses, e sugira extras só com motivo forte.
- **Notas de edição** sobre peças ("esse é bom pra reels") têm prioridade.
- **Tipos de peça:**
  - **fala:** uma pessoa falando para a câmera (palestra, depoimento, a própria pessoa no evento). A base é a transcrição;
  - **entrevista:** pergunta e resposta. A pergunta pode sair, se a resposta se sustenta sozinha, ou virar texto na tela;
  - **fala + cobertura:** a fala é a espinha, e imagens do evento cobrem partes dela;
  - **recap:** música com as melhores imagens, cortado na batida. Pode ter uma ou duas falas curtas.
- **Como achar um reel numa fala longa:**
  - uma ideia completa, que se sustenta sozinha;
  - começo forte (a primeira frase prende sem contexto);
  - 20–60 s;
  - um final que fecha: conclusão, frase de efeito, risada.

  Frase de impacto, número, opinião forte, história curta e humor são bons candidatos. Evite trechos que dependem do que veio antes ("como eu falei…").
- **YouTube:** é a peça longa, com a história do evento em ordem. Pode juntar várias falas e cobertura.
- **Recap:** precisa de cobertura boa e variada (pelas notas técnicas: nítida, sem tremor, com gente) e de música em `Musica\`. Sem música, avise e proponha mesmo assim: a pessoa põe a música depois.
- **Os dois formatos do mesmo bruto:**
  - um reel pode derivar do YouTube (`deriva_de: "yt01"`). Nesse caso, a `edit-cortes` parte dos cortes do yt01 e aperta o ritmo;
  - para um vertical tirado de bruto deitado, confira a resolução e avise: 4K dá recorte nítido; 1080p, não.
- **Não repetir:** o mesmo trecho em dois reels, só com motivo.
- É tendência, não regra: o número de peças é o que o material sustenta. Melhor 3 reels fortes que 8 médios.

## Perfil
Leia `FERR\perfis\<perfil>\estilo-cortes.md`: durações por formato e como a pessoa grava.

## Passo a passo
1. Status. Diga quantos aprendizados estão abertos.
2. Leia o briefing, as notas e a lista de clipes com tipo e duração. Leia **inteiras** as transcrições por frase dos clipes de fala e de entrevista: é aqui que a visão do todo importa.
3. Para recap e cobertura, use as notas técnicas. Abra as folhas de contato só para decidir entre candidatos.
4. Proponha, em `_CLAUDE\pecas.md` e no chat, com uma linha numerada por peça:
   `r01 · reel 9:16 · fala · ~40 s · v003 01:12–02:05 · "frase de abertura…" · por quê`
   Para YouTube e recap, dê o roteiro em blocos (abertura, falas, cobertura, fechamento) e a duração estimada.
5. A pessoa aprova, ajusta ou risca por número ("r03 tira", "r02 começa na frase do custo", "faz um recap de 30 s"). Grave só o que foi aprovado.
6. Sugira a ordem de produção, começando pela peça que a pessoa precisa primeiro.

## Resumo e aprovação
Quando a lista for aprovada, marque `pecas` como `concluido`. Peças novas podem entrar depois: rode a etapa de novo, preservando as que já existem. Anote os aprendizados (ex.: "prefere reels de até 30 s") e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa.
- Rodar de novo não apaga peças: só acrescenta, ou muda as que a pessoa pedir.
- Fale com a pessoa em português, de forma curta.
