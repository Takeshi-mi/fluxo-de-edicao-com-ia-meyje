# Regras comuns das skills edit-*

Todas as skills de edição (`/editar` e `/edit-*`) leem este arquivo uma vez por sessão. Se uma regra geral mudar, mude aqui, não em cada skill.

## 0. Onde fica cada coisa
- **Pasta de ferramentas (`FERR`):** `C:\Users\etake\MAGE\Videos\editor-com-ia`. Em outro computador, só esta linha muda.
  - **Python do fluxo (`PY`):** `FERR\.venv\Scripts\python.exe`. É Python 3.11 com torch CUDA, WhisperX, librosa, PySceneDetect e OpenCV com YuNet. Rode sempre com `PYTHONIOENCODING=utf-8`, senão os acentos quebram.
  - **Scripts:** `FERR\scripts\`. Antes de escrever um script, veja se ele já existe. Cada script novo ou alterado ganha um teste rápido e um commit (a pasta tem git).
  - **Perfil:** `FERR\perfis\<perfil>\`. O nome vem do estado do vídeo; o padrão é `padrao`.
  - **Sons:** `FERR\sons\`, a biblioteca de efeitos, com índice e licenças.
  - **Shotcut:** `C:\Program Files\Shotcut\shotcut.exe`. O motor de render é o `melt.exe` da mesma pasta.
- **Pasta do evento:** é onde o Claude é aberto. Há uma por evento ou por vídeo avulso, ex.: `Videos\Eventos\2026-11-21_Nome\`.

| Pasta | O que tem | Quem mexe |
|---|---|---|
| `Brutos\` | vídeos originais de todos os celulares, misturados, do jeito que vieram do Drive (com ou sem subpastas). O celular de cada vídeo sai do próprio arquivo | só a pessoa |
| `Musica\` | músicas escolhidas pela pessoa | só a pessoa |
| `Materiais\` | logo, nomes e cargos, patrocinadores | a pessoa; o Claude pode acrescentar, nunca trocar |
| `Shotcut\` | projetos `.mlt` de cada peça | o Claude cria versões novas; a pessoa abre e ajusta |
| `Renders\` | vídeos finais, `.srt` e capas | o Claude cria versões novas |
| `_CLAUDE\` | estado, transcrições, análises, renders de revisão, aprendizados | o Claude |

- **Peça:** cada vídeo que sai do evento. Ids:
  - `yt01`: YouTube 16:9;
  - `r01`, `r02`…: reels 9:16;
  - `rc01`: recap.
- **Ordem das etapas:**
  - o evento passa uma vez por **iniciar → preparar → peças**;
  - cada peça passa por **cortes → mapa → câmera → legendas → som → final**.

## 1. Conversa e segurança
- Fale com a pessoa em português e de forma curta. Ela pode responder ditando, então entenda os erros de ditado.
- Nunca mova, renomeie ou apague arquivos da pessoa: brutos, músicas e materiais. Tudo o que o Claude gera fica em `_CLAUDE\`, menos os projetos (`Shotcut\`) e os renders finais (`Renders\`).
- Nunca sobrescreva um arquivo já entregue: gere uma versão nova (`r01_cortes_v02.mlt`). A numeração continua de uma etapa para a outra na mesma peça.
- Quando precisar apagar algo, mova para `_CLAUDE\lixeira\` e deixe a pessoa apagar.
- Só mude uma skill, um script ou o perfil com o "sim" da pessoa. Faça um commit no git de `FERR` a cada mudança aprovada.
- Vídeo de evento em 4K ocupa muito disco. Antes de gerar mídia nova (conversões, proxies), estime o tamanho e avise se o disco for ficar com menos de 30 GB livres.

## 2. Estado do vídeo sem ler o arquivo inteiro
`_CLAUDE\projeto.json` é a memória do evento e sobrevive ao `/clear`. O esquema está em `estado.md`, nesta pasta. Leia e mude o estado sempre pelo script de estado (`PY FERR\scripts\estado.py <pasta> …`), nunca abrindo o arquivo inteiro:
- `status`: etapas do evento, tabela das peças, pendências, alertas e aprendizados abertos;
- `<bloco>` ou `<peça> <bloco>`: resumo legível. Use `--json` para o bloco inteiro e `--item <id>` para um item só;
- `--set <caminho> <valor>`: muda um campo solto;
- `--etapa <etapa>=<status>` muda uma etapa do evento, e `--etapa <peça>.<etapa>=<status>` uma etapa da peça;
- `--pendencia <peça|evento> <etapa> "<texto>"` anota uma pendência, e `--resolver <id>` a resolve.

Os blocos inteiros são gravados pelos scripts de cada etapa.

## 3. Tempo e entrega no Shotcut
- **Tempos no estado:** sempre em segundos **do arquivo de origem**, não da sequência. Assim eles sobrevivem a novas versões do corte.
- **Frames:** a conversão de segundos para frames fica num lugar só (`shotcut_mlt.py`), com a taxa do projeto do evento (`midia.fps_projeto`, normalmente 30). Erro de taxa aparece como descompasso crescente no fim do vídeo.
- **Projeto `.mlt`:** sempre escrito por `scripts\entregar.py`, que usa o `shotcut_mlt.py`. Nunca à mão. O formato e as armadilhas estão em `FERR\testes\shotcut\VALIDACAO.md`.
  - O `entregar.py` monta o projeto da peça com todas as camadas que já existem no estado: cortes, câmera, cobertura, textos e som.
- **Trilhas fixas:** os mesmos nomes em todas as peças, mesmo vazias, para a pessoa se acostumar.
  - V1 `camera` (com o áudio original enquanto a voz não foi tratada);
  - V2 `cobertura` (imagens do evento sobre a fala);
  - V3 `textos` (nomes, legendas, títulos);
  - A1 `voz` (voz tratada, a partir da etapa de som);
  - A2 `musica`;
  - A3 `sfx`.
- **Marcadores do Claude:** cor roxa `#9b59b6`, com o texto começando pelo tipo entre colchetes: `[dúvida]`, `[hesitação]`, `[nota]`, `[sugestão]`, `[alerta]`, `[mapa]`. Um marcador de outra cor, ou sem colchetes, é da pessoa e, na volta, vira instrução.
- **Fades de áudio:** 2 frames em toda ponta de clipe de áudio, para tirar os estalos. É o mínimo do Shotcut.
- **Formato novo ou que mudou:** gere antes um arquivo de teste curto, a pessoa abre no Shotcut e confere, e o resultado vai para `VALIDACAO.md`. Se a lista "A conferir no Shotcut" desse arquivo ainda tiver itens abertos, lembre a pessoa na primeira entrega real.
- **Revisão:** cada `.mlt` vai com um MP4 de revisão (`_CLAUDE\revisao\<peça>_<etapa>_vNN.mp4`) para ver no celular. É um render rápido pelo melt, em segundo plano.
- **A volta do Shotcut:** ao entregar, grave no estado o hash do `.mlt`. Leia o arquivo de volta na etapa seguinte, ou quando a pessoa disser "mexi no Shotcut", se o hash mudou ou se há um `.mlt` mais novo da peça em `Shotcut\`.
  - Os cortes (V1) e os marcadores dela valem mais que os do Claude.
  - Avise, sem resolver sozinho, o que estiver fora do modelo: mudança de velocidade, transição, filtro desconhecido, clipe novo de outro arquivo.
- **Ajuste manual no Shotcut:** de câmera, texto ou som, **não** volta para as etapas seguintes, porque a próxima versão é gerada do estado. Combine com a pessoa: o retoque fino fica para depois da etapa final, ou é pedido por número ("cam07 mais lento").

## 4. Caderno de aprendizados (`_CLAUDE\aprendizados.md`)
Durante a revisão de qualquer etapa, anote na hora toda correção, elogio ou preferência que vale para outros vídeos:
- "zoom mais sutil", "esse som ficou ótimo": **anota**;
- "tira essa frase": **não anota**, porque vale só para este vídeo;
- na dúvida, anota com "(talvez só deste vídeo)".

Formato: `- [ ] <peça> <etapa> · <o que foi pedido, com contexto> · <dd/mm>`.
- Depois de aplicado: `- [x] … → <onde entrou>`.
- Se era só daquele vídeo: `- [-] …`.
- Nunca apague linhas.

Anotar não muda nada: as skills só mudam quando a pessoa pede (seção 6). No começo de cada etapa, diga numa linha quantas linhas `- [ ]` estão abertas.

## 5. Trechos, ponto salvo e fechar uma etapa
- **Visão do todo:** peças, cortes e mapa olham a peça inteira.
- **Por trecho:** câmera, legendas e som podem ir por trecho num YouTube longo, escolhido na hora ("até 3:00", "o gancho").
  - Um item pertence ao trecho em que começa.
  - Cada trecho lê o que os anteriores fizeram.
- **Ponto salvo:** o trecho ou a etapa terminou, as revisões foram aplicadas e a entrega foi gerada. Só aí sugira `/clear` e `/editar`.
- **Pendência:** um pedido que ainda não foi aplicado é anotado na hora pelo script de estado e aparece no status. Nunca sugira `/clear` com uma revisão que não foi aplicada nem anotada.
- **Fechar a etapa:** quando ela é aprovada inteira, marque `concluido`, diga quantos aprendizados ficaram anotados e sugira `/clear` e `/editar`.
- **Tudo que depende de uma etapa anterior grava de que versão partiu** (ex.: `base: {"cortes": 2}`). Se a anterior mudar, o status avisa o que ficou desatualizado.

## 6. Aplicar os aprendizados (quando a pessoa pedir)
1. Leia as linhas `- [ ]` do caderno do evento (e de outros eventos, se a pessoa pedir).
2. Proponha onde cada uma entra:
   - o que é gosto vai para o perfil (`estilo-*.md`, `identidade.md`);
   - o que é ofício, e vale para qualquer vídeo, vai para a skill da etapa;
   - o que vale para todas as etapas vai para este arquivo.
3. A pessoa filtra. Grave só o que ela aprovou, mostrando antes o texto das mudanças maiores. Marque cada linha e faça o commit no git de `FERR`.

## 7. Economia de limite e modelo por etapa
- Dê `/clear` entre as etapas: o histórico longo é reprocessado a cada mensagem.
- Leia resumos e recortes, não arquivos inteiros:
  - a transcrição por frase (`*_frases.txt`), nunca a por palavra;
  - o estado pelo script;
  - folhas de contato pequenas, e um quadro grande só quando houver dúvida real.
- Renders, transcrição e análises longas rodam em segundo plano: esperar não gasta limite.
- Sugestão de modelo por etapa:

| Etapa | Modelo | Esforço |
|---|---|---|
| `/editar`, iniciar, final | leve (Haiku ou Sonnet) | baixo |
| preparar, legendas | intermediário (Sonnet) | médio |
| câmera, som, aplicar aprendizados | o mais capaz (Opus) | médio |
| peças, cortes, mapa | o mais capaz (Opus) | alto |

- Trocar de modelo logo depois do `/clear` não custa nada.
- Durante a edição, use o modo de permissão automático. Sem ele, cada arquivo pede confirmação.
- Estas skills não dependem de nada próprio de um agente. Valem os mesmos arquivos no Claude Code (`~/.claude/skills`), no Codex (`~/.codex/skills`) e no Hermes Agent (`skills.external_dirs` apontando para `FERR\skills`).
