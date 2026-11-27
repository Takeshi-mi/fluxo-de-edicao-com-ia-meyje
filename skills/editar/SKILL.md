---
name: editar
description: "Ponto de entrada da edição de vídeos de evento gravados no celular (reels 9:16, YouTube 16:9, recap; revisão no Shotcut): mostra onde o evento e cada peça estão (etapas, pendências, alertas, aprendizados anotados) e abre a skill da etapa certa. Também aplica os aprendizados (/editar aprendizados). Use em /editar, ao abrir ou retomar um evento ou vídeo, depois de um /clear, ou quando perguntarem em que pé está a edição."
---

# editar

Etapas do evento: `edit-iniciar` → `edit-preparar` → `edit-pecas`
Etapas de cada peça: `edit-cortes` → `edit-mapa` → `edit-camera` → `edit-legendas` → `edit-som` → `edit-final`

Antes de tudo, leia `regras-comuns.md` (nesta pasta), uma vez por sessão. `FERR` e `PY` estão definidos lá.

## /editar
1. **Sem projeto:** se não existe `_CLAUDE\projeto.json` na pasta atual:
   - se a pasta tem `Brutos\` ou vídeos, o evento ainda não foi iniciado: ofereça a `edit-iniciar`;
   - se ela não parece pasta de evento (por exemplo, é a pasta de ferramentas ou `Videos\`), pergunte se o Claude Code foi aberto no lugar certo. Explique em uma linha: uma pasta por evento, com os vídeos dentro, e o Claude Code aberto nela.
2. **Status:** rode `PY FERR\scripts\estado.py . status` e mostre de forma curta:
   - as etapas do evento;
   - as peças, com id, formato, tipo e etapa atual;
   - as pendências;
   - os alertas;
   - quantos aprendizados estão abertos.
3. **Próximo passo:** diga qual é e pergunte se segue. Com o "sim", abra a skill da etapa (com a peça, se for etapa de peça) e siga as instruções dela.
   - Etapa aguardando revisão: o próximo passo é continuar essa mesma etapa, nunca pular.
   - Alerta de algo desatualizado (por exemplo, o corte mudou depois do mapa) ou de `.mlt` alterado pela pessoa: mostre primeiro e espere a decisão.
   - Várias peças em andamento: sugira a mais adiantada, ou a que o briefing diz ser prioridade. Aceite qualquer escolha ("r02 cortes", "o recap").
   - A pessoa pediu outra etapa ou um trecho ("câmera do r01 até 0:30"): abra essa etapa e passe a peça e o trecho.
4. **Uma etapa por vez.** Não encadeie etapas sozinho e não dê `/clear`: isso é sempre da pessoa.
5. **Modelo:** lembre, numa linha, o modelo e o esforço sugeridos para a etapa (regras comuns, §7).

## /editar aprendizados
Siga a seção 6 das regras comuns.

## Ambiente
Se `FERR` ou o `PY` não existirem neste computador, pare: o ambiente ainda não foi montado aqui. O passo a passo fica em `FERR\montagem.md`, seção "Para o time".

## Regras
- Não edite vídeo nem rode scripts de etapa: isso é das skills de cada etapa.
- Nunca mova, renomeie ou apague arquivos do evento.
