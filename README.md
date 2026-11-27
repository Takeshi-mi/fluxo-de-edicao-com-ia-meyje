# Fluxo de edição com IA · MEYJE

O fluxo de edição de vídeo que a MEYJE usa com agentes de IA (Claude Code ou Codex) para **eventos gravados no celular**: palestras, encontros e workshops que viram reels 9:16, vídeos do YouTube 16:9 e recaps com música, todos do mesmo bruto, com revisão no **Shotcut** (grátis).

Ele foi montado com a skill [meyje-fluxo-de-edicao](https://github.com/Takeshi-mi/meyje-fluxo-de-edicao). Este repositório é o **resultado** da montagem: serve de exemplo pronto e de ponto de partida para quem grava parecido.

## As skills

| Skill | O que faz |
| --- | --- |
| `/editar` | **Skill mestra.** Mostra onde o evento e cada peça estão e abre a etapa certa. É a única que você precisa lembrar |
| `/edit-iniciar` | Abre o evento: cria as subpastas, organiza o briefing (pode ser ditado) e os materiais (logo, nomes e cargos, patrocinadores) |
| `/edit-preparar` | Inventário dos celulares (rotação, frame rate variável, 60 fps, HDR), sincronia entre celulares, transcrição por palavra (WhisperX), notas faladas, silêncios e, para recap, cenas e batidas da música |
| `/edit-pecas` | Propõe as peças que o evento rende (YouTube, reels, recap), com os trechos e o porquê, para você aprovar |
| `/edit-cortes` | Primeiro corte de cada peça, no ritmo do formato. Aceita os ajustes que você fizer no Shotcut |
| `/edit-mapa` | Planeja o visual e o som da peça antes de executar: cobertura, punches, destaques da legenda, nomes na tela |
| `/edit-camera` | Zoom alternado nos cortes, punch nas frases fortes e reenquadramento 9:16 seguindo o rosto |
| `/edit-legendas` | Legenda estilo reels palavra a palavra, `.srt` do YouTube e nome e cargo de quem fala |
| `/edit-som` | Limpeza e nivelamento da voz, música com ducking e poucos efeitos, só nos momentos fortes |
| `/edit-final` | Render final por formato, conferência de entrega e capas candidatas |

O evento passa uma vez por iniciar, preparar e peças. Cada peça passa por cortes, mapa, câmera, legendas, som e final. A cada etapa, você recebe um projeto do Shotcut para ajustar e um MP4 para ver no celular.

## O que tem aqui

| Pasta | Conteúdo |
| --- | --- |
| `skills/` | As 10 skills. As regras que valem para todas estão em `skills/editar/regras-comuns.md`, e o esquema do estado do evento em `skills/editar/estado.md` |
| `perfis/padrao/` | O perfil de estilo: identidade, câmera, cortes, legendas e som. O gosto fica aqui; as skills só apontam para ele |
| `scripts/` | Os geradores de projeto do Shotcut (`shotcut_mlt.py`) e do Kdenlive, com os testes |
| `testes/` | Os projetos de teste e a validação do formato (`VALIDACAO.md`): o que foi conferido quadro a quadro e as armadilhas |
| `montagem.md` | O diário da montagem: cada decisão, o ambiente, o que foi instalado e o que falta |

## Para usar no seu computador

1. **Clone** numa pasta de ferramentas, por exemplo `Videos/fluxo-de-edicao`.
2. **Ambiente:** FFmpeg, [Shotcut](https://shotcut.org) e um Python 3.11 (via [uv](https://docs.astral.sh/uv/)) com PyTorch, WhisperX, librosa, PySceneDetect e OpenCV. Com placa NVIDIA, instale o PyTorch com CUDA: a transcrição fica muito mais rápida. O `montagem.md` lista as versões testadas e as armadilhas de instalação no Windows.
3. **Ajuste uma linha:** em `skills/editar/regras-comuns.md`, troque o caminho da pasta de ferramentas (`FERR`) pelo seu. É a única linha que depende da máquina.
4. **Ligue as skills ao agente:** crie um atalho de cada pasta de `skills/` (junction no Windows, symlink no Mac e no Linux), ou copie as pastas, para a pasta de skills do agente que você usa:

   | Agente | Pasta de skills |
   | --- | --- |
   | Claude Code | `~/.claude/skills/` |
   | Codex | `~/.codex/skills/` |

   As skills não usam nada próprio de um agente; os mesmos arquivos valem nos dois.
5. **Perfil:** copie `perfis/padrao/` para um perfil com o seu nome e ajuste ao seu gosto.
6. **Para editar:** crie a pasta do evento com os vídeos em `Brutos/`, abra o agente nela e peça `/editar` (no Codex, `$editar` ou "use a skill editar").

Se o seu jeito de gravar é diferente (outro programa, câmera, vídeo de estúdio), é melhor montar o seu fluxo com a skill [meyje-fluxo-de-edicao](https://github.com/Takeshi-mi/meyje-fluxo-de-edicao) do que adaptar este.

## Estado
O fluxo está na **fase de teste**:
- **Pronto:** as skills estão escritas e o formato do Shotcut foi validado no render.
- **Falta:** os scripts de cada etapa (estado, inventário, transcrição, cortes, entrega) nascem no primeiro evento real, como manda a montagem. Também falta conferir no próprio Shotcut a lista de `testes/shotcut/VALIDACAO.md`.

## Créditos e licença
- Montado com a skill [fluxo-de-edicao](https://github.com/LeiteZ/fluxo-de-edicao), de Lucas Leite (MIT), na edição da MEYJE. Os modelos de skill e as regras comuns partem dela.
- Licença MIT, em [`LICENSE`](LICENSE).
