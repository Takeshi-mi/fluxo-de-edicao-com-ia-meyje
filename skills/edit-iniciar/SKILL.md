---
name: edit-iniciar
description: "Abre um evento (ou vídeo avulso) para edição: cria as subpastas, organiza o briefing (pode ser ditado) e anota os materiais do evento (logo, nomes e cargos de quem aparece, patrocinadores, termos). Use em /edit-iniciar, ao começar um evento novo."
---

# edit-iniciar

Prepara a pasta, o estado e o briefing. Não analisa nenhum vídeo: isso é da `edit-preparar`.

- **Lê:** a pasta atual e o que já existir em `Materiais\`.
- **Escreve:**
  - as subpastas que faltam, vazias;
  - `_CLAUDE\projeto.json` (estado inicial), `_CLAUDE\briefing.md` e `_CLAUDE\aprendizados.md` (só o cabeçalho);
  - o bloco `materiais` no estado.
- **Próximo passo:** `/edit-preparar`

## Passo a passo
1. **Conferir a pasta.** O Claude Code está aberto na pasta do evento? O nome deve seguir o padrão `AAAA-MM-DD_Nome`, com vídeos em `Brutos\` ou soltos.
   - Se for a pasta de ferramentas, `Videos\` ou outra coisa, pergunte se o Claude Code foi aberto no lugar certo.
   - **Projeto já iniciado** (`_CLAUDE\projeto.json` existe): não sobrescreva nada. Mostre o status e pergunte se é para atualizar o briefing ou os materiais.
   - **Vídeos soltos na raiz:** não mova. Pergunte se a pessoa quer movê-los ela mesma para `Brutos\`, ou se a edição usa os vídeos onde estão. Anote a resposta no estado.
   - **Não precisa separar por celular:** os vídeos vêm misturados do Drive, e a `edit-preparar` descobre o celular pelo próprio arquivo.
2. **Subpastas:** liste as que faltam (`Brutos`, `Musica`, `Materiais`, `Shotcut`, `Renders`, `_CLAUDE`) e crie, vazias, com o "sim".
3. **Script de estado:** se `FERR\scripts\estado.py` não existir (primeira vez de todas), escreva-o conforme `../editar/estado.md`. Teste numa pasta de teste, faça o commit e anote o uso nas regras comuns. Depois crie o estado inicial:
   - projeto com o nome da pasta;
   - perfil;
   - etapas do evento como `pendente`;
   - `pecas: {}`.
4. **Perfil:** se houver um só em `FERR\perfis\`, use esse. Com mais de um, pergunte de quem, ou para quem, é o vídeo.
5. **Briefing:** peça numa mensagem curta, sem formulário: "Me conta, do jeito que vier, sobre o evento e o que você quer dele: que vídeos imagina, quem fala, o que não pode faltar." A pessoa costuma ditar.
   - Organize sem inventar. Preserve as palavras e a intenção dela; não acrescente tom, público ou ideia que ela não disse.
   - Seções sugeridas (omita as vazias):
     - sobre o evento;
     - peças que ela imagina (YouTube, reels, recap) e prazos;
     - quem aparece;
     - direcionamentos gerais;
     - observações por etapa (cortes, câmera, legendas, som).
   - Salve em `_CLAUDE\briefing.md` e mostre. Pergunte de volta só o que estiver realmente ambíguo.
6. **Materiais do evento:** é o que, no fluxo de evento, substitui a busca de assets.
   - **Logo** do evento, do cliente ou da marca. Liste `Materiais\`; se faltar, peça o arquivo (PNG com fundo transparente ou SVG). Nunca baixe um "parecido".
   - **Pessoas que aparecem:** nome e cargo exatamente como devem sair na tela. Confirme a grafia, que vai para a transcrição e para os nomes na tela. Pode vir ditado, num print do programa do evento ou numa lista em `Materiais\`.
   - **Patrocinadores** (se entram no vídeo): logos em `Materiais\patrocinadores\`.
   - **Termos:** nomes próprios, marcas e termos técnicos do briefing, para a transcrição acertar.
   - O que faltar não trava a etapa: vira pendência.
7. **Encerrar** dizendo o que falta para a próxima etapa: vídeos em `Brutos\`, e música em `Musica\` se houver recap.

## Resumo e aprovação
Mostre as pastas criadas, o briefing salvo e os materiais (o que tem e o que falta). Marque `iniciar` como `concluido` e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa.
- Fale com a pessoa em português, de forma curta.
