# Montagem do fluxo de edição

Fase atual: 6 (teste num clipe curto) · Atualizado em 22/11/2026

**Para editar:** abra o Claude Code na pasta do evento e digite `/editar`.

## Contexto
- Vídeos gravados com câmera, principalmente em eventos. Sem motion/animação por enquanto (dá para acrescentar depois).
- Saídas: Instagram (reels 9:16) e YouTube (16:9), muitas vezes do mesmo bruto.
- Futuro: rodar o mesmo fluxo no Hermes Agent (v0.23.3 instalado; lê SKILL.md no mesmo padrão; dá para apontar `skills.external_dirs` em `%LOCALAPPDATA%\hermes\config.yaml` para a pasta das skills).

## Ambiente
- Windows 11 · Python 3.13.1 · FFmpeg 7.1 (full) · Node 24.19 · Git 2.53
- GPU: RTX 4070 Laptop, 8 GB (driver 566.36): transcrição local rápida.
- PyTorch com CUDA + WhisperX instalados em `.venv` (ver "Instalado").
- Skill de montagem instalada em `~/.claude/skills/fluxo-de-edicao` (commit 703561d).

## Decisões
- Revisão: **Shotcut** (26.11.15, instalado), escolhido depois do teste comparativo com o Kdenlive. O Claude escreve o projeto `.mlt`; o `melt` (motor do Shotcut) renderiza o MP4 para revisar; abre no Shotcut para ajuste fino; Edits no celular para o acabamento. Formato validado pelo render; falta a conferência no Shotcut (`testes/shotcut/VALIDACAO.md`).
- Comparação Shotcut × Kdenlive (21/11/2026, mesmo teste): os dois renderizam igual. O Kdenlive precisou de código-fonte, o dobro de código de escrita, 2 bugs corrigidos e um arquivo 2x maior; o Shotcut acertou de primeira com o formato lido da própria instalação. Detalhes em `testes/*/VALIDACAO.md`.
- Motion/legendas no futuro: HyperFrames renderiza com transparência e entra numa trilha acima da câmera (validar quando chegar lá).
- Tipos: falando para a câmera, entrevistas, recap com música, fala + cobertura.
- Formatos: 9:16 e 16:9, os dois do mesmo bruto.
- Gravação: só celular, Samsung S23+ e S24 (dá para usar os dois ao mesmo tempo, como multicâmera sincronizada pelo áudio). Sugestão de configuração, igual nos dois:
  - 4K 30 fps **deitado** quando o vídeo vai servir YouTube e reels; o recorte 9:16 do 4K sai nítido (o de 1080p não). Em pé quando for só reels.
  - HDR10+ desligado: cores lavadas e incompatibilidade nos editores.
  - Auto FPS desligado: em pouca luz ele baixa o fps sozinho e o vídeo fica com frame rate variável.
  - Estabilização ligada; HEVC opcional (arquivo menor, edição um pouco mais pesada).
- Preparar precisa tratar: frame rate variável (converter para 30 constante), vídeo em pé (rotação, já tratada no gerador), clipes a 60 fps misturados, sincronia entre os dois celulares.
- Áudio: só o microfone do celular → prever limpeza de ruído antes da transcrição. Melhoria barata opcional: microfone de lapela USB-C ligado direto no celular.
- Pastas: ferramentas em `C:\Users\etake\MAGE\Videos\editor-com-ia`, com git local.
- Transcrição: **WhisperX local** na RTX 4070 (instalar PyTorch CUDA + WhisperX ao fim da entrevista, com o "sim" da pessoa).
- Legendas: **o Claude faz**, estilo reels, palavra a palavra, a partir da transcrição; .srt para o YouTube.
- Cortes: **ritmo por formato**: reels apertado, YouTube respirado. Hesitação duvidosa não é cortada: vira marcador.
- Notas faladas: **sim**. Abertura "nota de edição", fechamento "fim da nota" (proposto). Em evento também servem para marcar momento bom para o recap.
- Animação: não, por enquanto (só as legendas).
- Câmera: **zoom alternado no corte + punch nas frases de impacto**. No vertical tirado do horizontal, o enquadramento segue o rosto.
- Som: **poucos efeitos, só nos momentos fortes**, com uma biblioteca inicial de sons gratuitos de licença clara. Limpeza e nivelamento da voz sempre.
- Música: **a pessoa escolhe** e põe na pasta do vídeo; o Claude corta o recap na batida e abaixa a música quando há fala. Música em alta para reels: troca no Edits/Instagram.
- Pastas: **uma pasta por evento** (um evento rende várias peças), em `Videos\Eventos\AAAA-MM-DD_Nome\`, com `Brutos\` (tudo junto, do jeito que vem do Drive: os dois gravam, sobem para o Drive e baixam misturado; o celular de cada vídeo sai do metadado do arquivo; mudado em 22/11/2026), `Musica\`, `Materiais\` (logo, nomes), `Shotcut\` (projetos de cada peça), `Renders\` e `_CLAUDE\` (o que o Claude gera). A pessoa cria só a pasta do evento e põe os vídeos; o edit-iniciar cria o resto.
- Revisões (proposto): depois dos cortes, depois das legendas e no final. Em cada uma, MP4 para ver no celular + projeto Shotcut para ajustar; correções pelo chat, por tempo ou número.
- Nomes: skill mestra **/editar**, etapas com prefixo **edit-**.

## Pontos de atenção
- Recap com música é o tipo que o fluxo de referência menos cobre (ele corta pela fala): precisa escolher imagens por análise visual e cortar na batida da música.
- Vertical a partir do horizontal: reenquadrar seguindo o rosto; a qualidade depende da resolução da câmera.
- Skills e scripts sem nada específico do Claude, para rodarem também no Hermes.

- Material antigo (`Videos/Mage Mentor/VID_*.mp4`) é de um Redmi Note 13 Pro, não dos Samsung: serviu para testar a rotação. Falta um clipe curto de cada Samsung para o teste da fase 6.

## Fluxo aprovado, v2 (22/11/2026; revisado com o vídeo de referência do autor da skill)
1. **edit-iniciar**: cria as subpastas do evento, briefing (pode ser ditado) e materiais do evento: logo, nomes e cargos de quem aparece, patrocinadores. (A etapa "assets" do autor entra aqui: em evento os assets são poucos e conhecidos.)
2. **edit-preparar**: inventário dos dois celulares (rotação, frame rate variável → 30 constante, clipes a 60 fps), sincronia entre celulares pelo áudio, limpeza da voz, transcrição WhisperX por palavra, notas faladas, silêncios; para recap: cenas e melhores imagens (análise de quadros) e batidas da música.
3. **edit-pecas**: do bruto do evento, propõe as peças (1 vídeo do YouTube, N reels, recap) com os trechos de cada uma. A pessoa aprova. (Não existe no fluxo do autor: ele grava 1 vídeo; evento rende várias peças.)
4. **edit-cortes**: por peça: fala/entrevista pela transcrição (ritmo do formato); recap na batida com as melhores imagens. Marcadores no Shotcut (outro take bom, dúvida, hesitação). Aceita a **volta do Shotcut**: se a pessoa ajustar os cortes e salvar, o Claude lê o .mlt e adota os ajustes dela.
5. **edit-mapa** *(novo, equivale ao motion-mapa)*: plano visual de cada peça antes de executar: onde entra cobertura (imagens do evento sobre a fala), punches, palavras de destaque da legenda, nome na tela de quem fala, abertura e encerramento, momentos de som. Entrega lista numerada + marcadores no Shotcut. É a etapa para caprichar (modelo mais capaz, esforço alto); o resto executa o mapa.
6. **edit-camera**: executa o mapa: zoom alternado no corte, punch, reenquadramento 9:16 seguindo o rosto, câmera conversando com a cobertura e os textos (rosto não fica atrás de nome nem de legenda).
7. **edit-legendas**: legenda estilo reels palavra a palavra + .srt do YouTube + nomes na tela. Formato decidido com teste: texto editável no Shotcut ou HyperFrames por cima.
8. **edit-som**: nivelamento da voz, música com ducking, poucos efeitos nos momentos fortes (som segue o que se vê: precisa da câmera e dos textos prontos).
9. **edit-final**: render final por formato, com versões e checklist de entrega.
Mais a skill mestra **/editar** (mostra onde o vídeo está, chama a etapa certa, lembra modelo/esforço) e as regras comuns.

## Observações do vídeo de referência (aplicar)
- Modo de permissão automático no Claude Code durante a edição; senão ele pede confirmação a cada arquivo. Regras de "sempre permitir" para python/ffmpeg/melt na pasta de ferramentas.
- `/clear` + `/editar` entre etapas; o estado em `_CLAUDE/projeto.json` é a memória.
- Esforço médio na maioria; alto só em peças, cortes e mapa.
- Briefing e feedback podem ser ditados (fala para texto).
- O autor revisa no editor com marcadores do Claude; no nosso, marcadores no Shotcut (falta a pessoa confirmar que aparecem).
- Caderno de aprendizados: o Claude avisa no início de cada etapa quantos aprendizados estão pendentes.
- Ele usa microfone e perfil de cor plano; nós: celular, então sem etapa de cor, mas com **limpeza de voz** obrigatória. Os dois celulares podem ter cores diferentes: igualar configurações; se incomodar, ajuste de cor leve no preparar.
- Biblioteca de sons dele é paga (Epidemic Sound); a nossa começa com sons gratuitos de licença clara.

## Instalado (21/11/2026)
- `editor-com-ia\.venv` (Python 3.11, via uv): torch 2.8.0+cu126, whisperx 3.8.6, faster-whisper 1.2.1, librosa 0.11, scenedetect 0.7.3, opencv 5.1 (com YuNet), soundfile, yt-dlp. Log em `instalacao.log`.
- Teste do WhisperX na RTX 4070: 36 s de áudio transcritos em 4 s (large-v3, float16), 49/49 palavras com tempo. Modelo carrega em ~16 s.
- Modelos no cache do Hugging Face (`~\.cache\huggingface\hub`): faster-whisper-large-v3 (2,9 GB) e wav2vec2 português para alinhamento (2,4 GB).
- Armadilhas: (1) a 1ª tentativa de download falhou com WinError 1314 (o Windows bloqueia symlink sem Modo Desenvolvedor); a 2ª passou sozinha, copiando em vez de linkar. Se repetir, baixar com `snapshot_download(local_dir=...)` para `editor-com-ia\modelos\`. (2) Rodar os scripts com `PYTHONIOENCODING=utf-8`, senão os acentos saem quebrados no console.

## Skills escritas (22/11/2026, fase 5)
- Moram em `editor-com-ia\skills\`, versionadas no git. Em `~\.claude\skills\` há atalhos (junction) para cada uma: é uma cópia só, e mudar aqui muda no Claude.
  - `editar`: skill mestra, com `regras-comuns.md` (pastas, segurança, entrega no Shotcut, aprendizados, modelo por etapa) e `estado.md` (esquema do `_CLAUDE\projeto.json`).
  - Evento: `edit-iniciar`, `edit-preparar`, `edit-pecas`.
  - Cada peça: `edit-cortes`, `edit-mapa`, `edit-camera`, `edit-legendas`, `edit-som`, `edit-final`.
- Estado por evento, com um bloco por peça (`yt01`, `r01`, `rc01`…), cada uma com as próprias etapas. Trilhas fixas no Shotcut: V1 camera, V2 cobertura, V3 textos, A1 voz, A2 musica, A3 sfx. Marcadores do Claude em roxo, com o tipo entre colchetes.
- Perfil inicial `perfis\padrao\` com as decisões da entrevista e os números do teste (125%, punch +15% em 0,3 s). Os números sem origem estão marcados "ponto de partida", a medir com as referências.
- Os scripts das etapas (`estado.py`, `inventario.py`, `transcrever.py`, `cortes.py`, `entregar.py`…) nascem no primeiro evento de teste (fase 6), como manda a montagem. Já existem `shotcut_mlt.py` (formato validado) e o ambiente Python.
- Decisões que ficam para o primeiro uso: o formato da legenda (texto do Shotcut ou HyperFrames, teste lado a lado na `edit-legendas`); a redução de ruído da voz (teste na `edit-som`); a biblioteca inicial de sons gratuitos (`FERR\sons\`, com o "sim").

## Para o time e o Hermes (depois de testado)
- Skills em `~/.claude/skills` valem só neste computador, para este usuário, em qualquer pasta (app desktop, terminal, VS Code). Não aparecem no claude.ai web/celular nem para outras pessoas.
- **Hermes:** em `%LOCALAPPDATA%\hermes\config.yaml`, `skills.external_dirs` apontando para `C:\Users\etake\MAGE\Videos\editor-com-ia\skills`. As skills não usam nada próprio do Claude Code.
- **Time:** empacotar `skills\` + `scripts\` como plugin e publicar no catálogo da organização (como os plugins cerebro-meyje e notebooklm-meyje). Cada pessoa instala o plugin e o Shotcut e roda o setup do ambiente (Python 3.11 via uv, torch CUDA, WhisperX; ver `instalacao.log`). A única linha com caminho desta máquina é o `FERR` em `regras-comuns.md`. Cada pessoa ou cliente pode ter o próprio perfil em `perfis\`.

## Próximo passo: fase 6 (teste num clipe curto)
1. Criar `Videos\Eventos\2026-11-22_Teste\` e baixar do Drive para `Brutos\` 1–3 min de vídeo de cada Samsung, misturados (um pouco de fala para a câmera e um pouco de cobertura). Conferir no teste que os Samsung gravam o modelo no metadado.
2. Abrir o Claude Code nessa pasta e digitar `/editar`. O fluxo roda etapa por etapa, e os scripts nascem aqui.

Pendentes da pessoa: conferir o projeto de teste no Shotcut (`testes\shotcut\VALIDACAO.md`); juntar 5–10 referências para o perfil (fase 3, pode vir depois do teste).
