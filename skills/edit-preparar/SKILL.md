---
name: edit-preparar
description: "Transforma os brutos do evento em algo que o Claude lê: inventário dos celulares (rotação, frame rate variável, 60 fps, HDR), sincronia entre os dois celulares, transcrição com tempo por palavra (WhisperX na GPU), notas de edição faladas, silêncios e, para recap e cobertura, cenas, notas técnicas, folhas de contato e batidas da música. Use em /edit-preparar, depois da edit-iniciar."
---

# edit-preparar

Quase tudo aqui é script: o Claude confere os alertas e resume. Esta etapa não corta nada e não escolhe peças.

- **Lê:** `Brutos\`, `Musica\`, o briefing e `materiais` (pessoas e termos).
- **Escreve:**
  - os blocos `midia`, `transcricao`, `notas_edicao`, `visual` e `musicas`;
  - os arquivos em `_CLAUDE\transcricao\`, `_CLAUDE\audio\`, `_CLAUDE\visual\` e `_CLAUDE\musica\`;
  - `_CLAUDE\midia\`, só com o que precisar ser convertido.
- **Próximo passo:** `/edit-pecas`

Se `iniciar` não estiver `concluido`, pare e sugira terminá-la.

## Ofício
### Inventário
- **Os vídeos vêm misturados do Drive**, dos dois celulares, com ou sem subpastas. Leia `Brutos\` inteiro, incluindo as subpastas.
  - Se houver um `.zip` do Drive, peça à pessoa para extrair. O Claude não mexe nos arquivos dela.
  - **Repetidos:** o mesmo vídeo baixado duas vezes, às vezes com `(1)` no nome. Se o tamanho, a duração e a data forem iguais, use um só e avise.
- **ffprobe em cada vídeo:** duração, resolução **de exibição** (com a rotação aplicada), rotação, fps, codec, áudio e data de gravação.
  - **Celular:** pelo metadado do próprio arquivo (`com.android.manufacturer` e `com.android.model`; o Android grava os dois). Mostre o nome comercial (S23+, S24).
  - No primeiro evento, confira que os Samsung gravam esse metadado. Se não gravarem, o celular fica "desconhecido": o fluxo não depende dele, que só serve para comparar a cor e as configurações dos aparelhos.
  - Ordene pela data de gravação, pelo metadado `creation_time`. Ele pode estar em UTC: confira com o nome do arquivo, que nos Samsung é `AAAAMMDD_HHMMSS` no horário local.
- **Taxa do projeto:** a da maioria dos clipes, normalmente 30. Clipes a 60 fps entram no projeto de 30 normalmente (o motor descarta quadros). Anote-os: servem para câmera lenta no recap.
- **Frame rate variável (VFR):** compare a taxa média com a nominal e meça a variação entre os quadros.
  - Converta só o que for VFR de verdade. A conversão vai para 30 constante, com a GPU (`h264_nvenc` ou `hevc_nvenc`, qualidade alta), em `_CLAUDE\midia\cfr\`, e o campo `usar` aponta para a cópia.
  - Estime o tamanho antes (regras comuns §1). Nos outros arquivos, `usar` é o próprio original.
- **Rotação:** vídeo gravado em pé guarda a rotação no metadado, e o melt desvira sozinho. Anote a resolução já desvirada; o `sondar()` do `shotcut_mlt.py` faz isso.
- **HDR:** se aparecer vídeo HDR (HDR10+ ligado no celular), alerte que as cores ficam lavadas no Shotcut. Converter para SDR, só com o "sim".
- **Alertas:**
  - arquivo ilegível, sem áudio ou muito curto (menos de 1 s);
  - VFR ou HDR;
  - celulares com configurações diferentes (resolução, fps);
  - cores visivelmente diferentes entre os celulares.
- **Tipo provável de cada clipe**, para a `edit-pecas`:
  - `fala`: alguém falando, com transcrição densa;
  - `entrevista`: duas vozes, pergunta e resposta;
  - `cobertura`: pouca ou nenhuma fala, imagem do evento;
  - `misto`.

### Sincronia entre os dois celulares
- Só para clipes que se sobrepõem no tempo, pela data de gravação, com folga de alguns minutos: os relógios dos celulares podem diferir.
- Faça a correlação cruzada das formas de onda (áudio a 16 kHz mono), com o clipe mais longo como referência. Anote `offset` e `confianca`, e valide numa palavra marcante nos dois arquivos.
- Com confiança baixa, avise e peça ajuda. Não chute.

### Áudio e transcrição
- Extraia o áudio de cada clipe com fala para WAV 16 kHz mono em `_CLAUDE\audio\`.
- **Transcrição:** WhisperX `large-v3`, `float16` na GPU, `language="pt"`, com alinhamento por palavra (wav2vec2 português). Passe como contexto os termos e os nomes das pessoas.
  - Antes, confirme que o torch vê a GPU. Se cair para a CPU, avise: fica muito mais lento.
  - Carregue o modelo uma vez (~16 s) e transcreva todos os clipes na mesma execução, em segundo plano.
  - **Confira o que foi engolido:** procure trechos com energia de voz e sem palavra e retranscreva esses trechos **sem** o contexto. Anote em `transcricao.engolidos` para a etapa de cortes.
  - **Barulho de evento:** transcreva o áudio original. Se um trecho sair ruim, transcreva de novo esse trecho com a voz filtrada e fique com o melhor resultado. Anote o que funcionou: é aprendizado.
  - **Cobertura sem fala:** não transcreva. Basta a detecção de voz, para saber que não tem fala.
- **Saídas para o Claude ler:** `vNNN_frases.txt` por clipe, com uma frase por linha (`[mm:ss.s–mm:ss.s] texto`) e as pausas ≥ 0,3 s marcadas (`(pausa 1,2 s)`). O arquivo por palavra (`vNNN_palavras.json`) é só para os scripts.
- **Silêncios:** mapeie os trechos sem fala acima de ~0,3 s, pelas palavras e pela detecção de voz, com o `silencedetect` do FFmpeg de apoio. Esta etapa só mapeia: quem corta é a de cortes.

### Notas de edição faladas
- Procure a abertura "nota de edição" e o fechamento "fim da nota", tolerando variações da transcrição ("nota da edição", "fim de nota").
- Cada nota vale para o que acabou de ser falado ou filmado, salvo se ela disser outra coisa. Em evento, a nota também marca um momento bom ("isso vai pro recap", "esse é bom pra reels").
- Anote:
  - o vídeo;
  - o início e o fim, incluindo as expressões, para o trecho inteiro sair do corte;
  - o texto e uma interpretação curta;
  - a etapa (peças, cortes, recap, câmera…);
  - a confiança.
- Abertura sem fechamento: a nota termina na próxima pausa de 1 s ou mais, com confiança baixa.

### Visual (para recap e cobertura)
- Rode se o briefing pede recap, ou se há clipes de cobertura.
- **Cenas:** PySceneDetect em cada clipe de cobertura e misto.
- **Notas técnicas por cena** (por script, sem o Claude olhar):
  - nitidez (variância do Laplaciano);
  - exposição (escuro demais ou estourado);
  - tremor (fluxo óptico entre quadros);
  - rostos (YuNet);
  - movimento.

  Grave em `_CLAUDE\visual\cenas.json`.
- **Folhas de contato:** uma imagem por clipe ou grupo de cenas, com quadros pequenos numerados pelo id da cena e pelo tempo. Assim o Claude escolhe as imagens olhando poucas imagens, e não o vídeo. A folha tem até 1600 px de largura; abra um quadro grande só com dúvida real.

### Música (se houver em `Musica\`)
- Com o librosa: BPM, batidas, tempos fortes (início de compasso) e seções (partes calmas e fortes, picos de energia). Grave em `_CLAUDE\musica\<id>_batidas.json`.
- Música sem licença clara: lembre que o YouTube pode bloquear o vídeo. Para reels, a música em alta entra depois, no Edits.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `inventario.py` | ffprobe de tudo (recursivo), celular pelo metadado, repetidos, VFR, HDR, rotação, ordem, tipo provável | resolução de exibição (rotação); `creation_time` em UTC; repetidos do Drive |
| `converter_cfr.py` | VFR para 30 constante, só o que precisa | conferir quadros e duração depois; GPU; nunca sobrescrever |
| `sincronizar.py` | offset entre os celulares por correlação | só clipes sobrepostos; confiança; relógios diferentes |
| `transcrever.py` | WhisperX por palavra, frases, silêncios, engolidos | modelo carregado uma vez; GPU; retranscrição sem contexto; `PYTHONIOENCODING=utf-8`; modelos já no cache (se o download falhar por symlink, `snapshot_download(local_dir=...)` para `FERR\modelos\`) |
| `notas.py` | notas de edição faladas | tolerar variações; nota sem fechamento |
| `visual.py` | cenas, notas técnicas, rostos, folhas de contato | decodificar em resolução reduzida (4K é lento); cache |
| `musica.py` | BPM, batidas, seções | tempo em segundos do arquivo da música |

Na primeira vez que a etapa rodar num evento, escreva os scripts que faltam em `FERR\scripts\`, teste, faça o commit e anote o uso aqui. Nos próximos eventos, reaproveite.

## Passo a passo
1. Status e pendências (`estado.py . status`). Diga quantos aprendizados estão abertos.
2. **Inventário:** mostre uma tabela curta, com os clipes por celular, a duração total e os alertas. Conversões (VFR, HDR) só com o "sim", dizendo o tamanho estimado.
3. Sincronia, se houver sobreposição.
4. Transcrição, silêncios e notas, em segundo plano.
5. Visual e música, se couber.
6. Grave os blocos no estado.

## Resumo no chat
Curto:
- clipes e duração por celular, e o que foi convertido;
- sincronias, com a confiança;
- quanto de fala foi transcrita;
- as notas encontradas, com o texto curto de cada uma;
- os alertas.

Marque `preparar` como `aguardando_aprovacao`. Com o ok, marque `concluido` e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa. Conversões são cópias em `_CLAUDE\midia\`.
- Fale com a pessoa em português, de forma curta.
