---
name: edit-cortes
description: "Faz o primeiro corte de uma peça (reel, YouTube ou recap): escolhe takes, tira erros, pausas e notas de edição, corta o recap na batida da música, e entrega o projeto no Shotcut com marcadores e um MP4 para revisar no celular. Aceita os ajustes feitos no Shotcut. Use em /edit-cortes <peça>, depois da edit-pecas."
---

# edit-cortes

O primeiro corte limpo de uma peça, sem zoom, cobertura, legenda ou efeito. Não é o corte final: é a base que a pessoa refina, pelo chat ou no Shotcut.

- **Lê:**
  - a peça (`pecas.<id>`): tipo, formato, trechos, duração alvo, `deriva_de`, música;
  - as frases dos trechos da peça, as notas, os silêncios, `transcricao.engolidos` e o sync;
  - no recap, também `visual` e as batidas da música.
- **Escreve:**
  - `pecas.<id>.cortes` (versão e segmentos) e `pecas.<id>.marcadores`;
  - a entrega `Shotcut\<id>_cortes_vNN.mlt`, com `_CLAUDE\revisao\<id>_cortes_vNN.mp4`.
- **Próximo passo:** `/edit-mapa <peça>`

Se `pecas` não estiver `concluido`, pare. Se o comando veio sem a peça, pergunte qual, mostrando as que estão com o corte pendente.

## Ofício: fala e entrevista
- **Leia por frase, decida por frase.** O arquivo por palavra só é aberto, por script, para um trecho específico.
- **Identifique os takes:** frases repetidas ou parecidas, recomeços, frases abandonadas, "pera", "de novo", "vou repetir".
- **Escolha o take nesta ordem:**
  1. o que a nota de edição sobre aquele trecho diz;
  2. o último take completo, que costuma ser o mais solto;
  3. um take anterior limpo, se o último tropeçou.
- Antes de descartar uma frase como incompleta, procure em `engolidos` um take que a transcrição perdeu.
- O Claude escolhe pelo texto, não pela entrega (voz, expressão, olhar). Com dois takes bons, escolha um e marque o outro com `[dúvida]`.
- Escolha e descarte entre ideias e takes, **nunca no meio da frase**.
- **Ritmo por formato:** o ar entre as frases e a folga das bordas estão no perfil.
  - Reel: apertado. Começa na primeira palavra forte, e cada frase precisa merecer o lugar.
  - YouTube: respirado. As pausas de efeito ficam.
- **Hesitação** ("ééé", "hum", "tipo"): corte só a que está isolada por silêncio dos dois lados e é longa. A colada na fala fica e, se for duvidosa, vira o marcador `[hesitação]`.
- **Notas de edição:** o trecho inteiro sai, de "nota de edição" até "fim da nota".
- **Ordem:** a gravada. Reordenar é só sugestão (`[sugestão]`). No reel, abrir com a frase mais forte é comum: proponha no resumo, e a pessoa decide.
- **Entrevista:** a pergunta sai se a resposta se sustenta sozinha. Se não, fica curta, ou vira texto na tela (anote para a `edit-mapa`). Tire os "uhum" de quem pergunta, quando caem sobre a resposta.
- **Som do evento:** palmas, risadas e reação da plateia são parte do momento. Não corte como se fosse pausa.
- **Derivada** (`deriva_de`): parta dos segmentos aprovados da peça-mãe, escolha o trecho e aperte o ritmo. Não refaça a escolha de takes.
- **Na dúvida, não corta e marca.**

## Ofício: recap
- **A música manda.** Escolha o trecho dela (o início forte ou a seção de mais energia, com um fim que resolve) para a duração alvo. Fade de saída só se não houver fim natural.
- **Cortar na batida:** cada troca de imagem cai numa batida, no frame dela ou 1 frame antes.
  - Partes calmas: troca a cada 2–4 tempos.
  - Partes fortes: a cada 1–2 tempos.
  - As trocas mais marcantes vão no início dos compassos.
- **Escolha das imagens:**
  - pelas notas técnicas (nítida, sem tremor, boa exposição) e pelas folhas de contato;
  - mostre gente, rosto, reação, detalhe, plano geral, palco, a marca do evento;
  - varie: aberto, médio, detalhe. Não repita o mesmo lugar em seguida;
  - comece com algo que situa (plano geral, entrada, marca) e termine com algo que fecha (aplauso, foto do grupo, logo).
- Use de cada cena o melhor pedaço: o mais estável, com a ação no meio. Nunca o começo tremido.
- **Clipe a 60 fps** pode virar câmera lenta (50%) num momento de emoção. Anote `velocidade` no segmento e confira num teste se o Shotcut lê.
- **Fala curta dentro do recap** (uma frase de impacto): anote. O ducking da música é da etapa de som.

## Bordas (trabalho de script)
- O Claude dá o início e o fim aproximados, nas palavras de borda. O script ajusta cada borda pela **energia do áudio**, aplica a folga do perfil (~0,1 s) e arredonda para frames.
- Muleta curta que a transcrição não escreveu, colada na borda: o script mantém e cria um `[hesitação]` para conferir. Não afirme que é fala sem ouvir.
- **Nunca rode o ajuste de bordas sobre cortes que voltaram do Shotcut**: ele desfaria o acerto da pessoa.

## Marcadores (no Shotcut, não no chat)
Ancorados no tempo de origem, com texto curto:
- `[dúvida]`: havia outro take bom; diga onde está;
- `[hesitação]`: pensou em cortar e não cortou;
- `[nota]`: nota de edição de confiança baixa ou não entendida;
- `[sugestão]`: reordenação, trecho a mais;
- `[alerta]`: problema técnico, como sync duvidoso, transcrição ruim ou imagem tremida sem alternativa.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `cortes.py` | segmentos do Claude → bordas por energia, folga, frames; grava no estado | nunca sobre cortes da volta do Shotcut; tempos de origem |
| `recap.py` | batidas + cenas escolhidas → segmentos na batida | troca no frame da batida; pedaço estável da cena |
| `entregar.py` | estado da peça → `.mlt` (pelo `shotcut_mlt.py`) + MP4 de revisão + hash no estado | trilhas fixas; versão nova; perfil vertical ou horizontal; `escala()` sem borda; fades de 2 frames |
| `volta_shotcut.py` | `.mlt` salvo pela pessoa → segmentos e marcadores dela | só V1 vira corte; avisar o que está fora do modelo; o Shotcut reescreve o XML do jeito dele |

Na primeira vez, escreva os scripts que faltam, teste, faça o commit e anote o uso aqui. Para a volta, peça à pessoa que mude algo num `.mlt` de teste e salve no Shotcut: copie o formato que ele grava, em vez de chutar.

## Passo a passo
1. Status da peça. Diga quantos aprendizados estão abertos. Se a peça já tem um `.mlt` entregue e alterado pela pessoa, faça a volta do Shotcut primeiro.
2. Leia as frases dos trechos da peça (só eles).
3. Escreva a lista de segmentos (id, vídeo, início e fim aproximados, começo do texto) e os marcadores. O script ajusta as bordas.
4. **Entrega:** o `.mlt` e o MP4 de revisão, em segundo plano. Na primeira entrega de todas, lembre a conferência pendente em `VALIDACAO.md`.
5. Resumo.

## Resumo no chat
Curto:
- duração do bruto usado, duração do corte e a duração alvo;
- quantos segmentos;
- os marcadores por tipo;
- o que realmente importa;
- os caminhos do `.mlt` e do MP4.

Marque `<peça>.cortes` como `aguardando_aprovacao`.

## Revisão
- **Pelo chat:** por tempo do MP4 ("em 0:12 tira essa frase"), convertido para o tempo de origem pelos segmentos; ou por id ("s004 sai", "s007 começa em 'porque'").
- **Pelo Shotcut:** a pessoa ajusta, salva (Ctrl+S) e avisa; leia de volta. Os ajustes dela valem mais. Se um deles contradiz algo que o Claude afirmou, reconheça.
- Ajuste só o que foi citado, gere uma versão nova (`_v02`) e anote os aprendizados.

## Aprovação
O corte trava: marque `concluido`. Se ele mudar depois do mapa ou da câmera, essas etapas ficam desatualizadas, e o status avisa. Diga quantos aprendizados ficaram anotados e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa. Nunca sobrescreva um `.mlt` entregue.
- Fale com a pessoa em português, de forma curta.
