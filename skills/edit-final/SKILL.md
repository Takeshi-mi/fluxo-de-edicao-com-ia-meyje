---
name: edit-final
description: "Renderiza a versão final de uma peça (reel 9:16 ou YouTube 16:9) com as configurações certas para Instagram e YouTube, confere a entrega (loudness, resolução, quadros, área segura, nomes, legenda) e entrega com versão nova, mais o .srt, as capas candidatas e uma versão sem música para o Edits quando fizer sentido. Use em /edit-final <peça>, depois da edit-som."
---

# edit-final

Gera o arquivo que vai para o ar e confere a entrega antes de dizer que está pronto.

- **Lê:** a peça inteira (estado), o último `.mlt` e o perfil (loudness).
- **Escreve:**
  - `Renders\<id>_final_vNN.mp4`;
  - os extras: `_sem_musica.mp4`, `.srt` e `_capa_1..3.jpg`;
  - o checklist em `_CLAUDE\final_<id>.md`;
  - `pecas.<id>.final`.
- **Fim da peça.** Depois, o próximo passo é outra peça (`/editar`).

Se `<peça>.som` não estiver `concluido` (ou `nao_precisa`), pare.

## 1. Qual projeto renderizar
A pessoa pode ter feito o retoque fino no Shotcut.
- Se o último `.mlt` da peça foi alterado depois da entrega (o hash mudou), **renderize a versão dela**, que é a que ela aprovou, e não uma nova gerada do estado.
- Na dúvida, pergunte: "Você mexeu no `r01_som_v02.mlt`. Renderizo a sua versão?"

## 2. Configurações
Ponto de partida. Na primeira entrega, confira as recomendações atuais do Instagram e do YouTube e atualize esta tabela.

| | Reel 9:16 | YouTube 16:9 |
|---|---|---|
| Resolução | 1080x1920 | 1920x1080; 3840x2160 se o bruto for 4K e a pessoa quiser |
| fps | a do projeto (30) | a do projeto |
| Vídeo | H.264 High, yuv420p, crf ~18, preset slow | idem (crf ~16 em 4K) |
| Áudio | AAC 48 kHz, 256 kbps | idem |
| Loudness | −14 LUFS integrado, pico real ≤ −1 dBTP (perfil) | idem |
| Extras | versão sem música, se a pessoa vai usar música em alta no Edits | `.srt`; 3 capas candidatas |

- Renderize pelo melt do Shotcut, o mesmo motor da revisão, em segundo plano. Use `movflags=+faststart` para o arquivo começar a tocar antes de baixar inteiro.
- **Loudness:** meça no arquivo renderizado (FFmpeg `ebur128`). Se estiver fora do alvo por mais de 1 LU, corrija só o áudio (FFmpeg com `-c:v copy` e o ganho calculado, com limitador de pico), sem renderizar o vídeo de novo. O resultado é uma versão nova.
- **Versão sem música:** o mesmo `.mlt` com a trilha A2 muda.
- **Capas:** 3 quadros candidatos (o rosto em expressão forte, um momento-chave do mapa), na resolução da peça.

## 3. Checklist de entrega (conferir e mostrar)
- [ ] duração, resolução, fps e número de quadros batem com o projeto
- [ ] loudness e pico real dentro do alvo
- [ ] sem quadro preto no começo ou no fim, e sem flash de 1 quadro entre os cortes
- [ ] legenda e textos dentro da área segura, sem cobrir o rosto (3 quadros: começo, meio, fim)
- [ ] nomes com a grafia dos materiais
- [ ] sem estalo nas junções de áudio (ouvir 2–3 junções, ou procurar picos curtos por script)
- [ ] pendências da peça resolvidas
- [ ] `.srt` no tempo do vídeo final (YouTube)

Item que falhar: corrija, ou mostre e pergunte. Não entregue com um item vermelho sem avisar.

## Entrega
- Os arquivos vão para `Renders\`, com versão nova, nunca sobrescrevendo.
- Diga onde estão. Passar para o celular (para o Edits ou para postar) é com a pessoa: Drive, cabo, o que ela usar.
- Marque `<peça>.final` como `concluido`.
- Pergunte uma vez o que ela mudou no Edits depois: é o melhor aprendizado para o fluxo.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `final.py` | render final pelo melt com as configurações do formato; versão sem música; capas | renderizar o `.mlt` da pessoa quando ela mexeu; faststart; versão nova |
| `conferir.py` | checklist: ffprobe, `ebur128`, quadros pretos (`blackdetect`), quadros de conferência | contar quadros, não só duração |

Na primeira vez, escreva os scripts que faltam, teste, faça o commit e anote o uso aqui.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa. Nunca sobrescreva um render.
- Fale com a pessoa em português, de forma curta.
