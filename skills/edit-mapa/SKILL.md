---
name: edit-mapa
description: "Planeja o visual e o som de uma peça antes de executar: onde entra cobertura (imagens do evento sobre a fala), punches e zooms de ênfase, palavras de destaque na legenda, nome na tela de quem fala, textos, abertura, encerramento e momentos de efeito sonoro. Só planeja: entrega uma lista numerada e marcadores no Shotcut. Use em /edit-mapa <peça>, depois da edit-cortes."
---

# edit-mapa

A etapa que mais decide a qualidade da peça. Planeja tudo o que vai acontecer na tela e no som, em volta da fala ou da música, e a pessoa aprova antes de executar. Aqui mudar é barato; depois, um plano fraco custa uma rodada inteira.

**Não aplica nada:** câmera, legendas e som executam o mapa.

- **Lê:**
  - a peça: cortes aprovados e marcadores;
  - o briefing, as notas de edição e os materiais (pessoas, logo);
  - `visual` (cenas e notas técnicas da cobertura);
  - o perfil.
- **Escreve:**
  - `pecas.<id>.mapa`, com os itens `mp01`… e `base: {cortes: <versão>}`;
  - `_CLAUDE\mapa_<id>.md`, a versão legível;
  - marcadores `[mapa]` num `.mlt` novo.
- **Próximo passo:** `/edit-camera <peça>`

Se `<peça>.cortes` não estiver `concluido`, pare.

## 1. A fala no tempo da peça
Um script converte a transcrição para o tempo da peça, pelos segmentos. Ele gera um texto com uma frase por linha:
- o timecode da peça e o segmento;
- as notas;
- no fim de cada segmento, o tempo exato do corte.

O tempo das palavras de um trecho sai só sob demanda.

## 2. Trechos
- **Gancho:** os primeiros ~3 s no reel (1–2 frases) e os primeiros ~30 s no YouTube. Planeje frase a frase, com mais força.
- **Corpo** e **fechamento** (onde a mensagem conclui, com a chamada para ação, se houver).
- A densidade é do perfil. O gancho é mais denso.
- O que não veio do briefing, confirme numa mensagem curta, já com a proposta: "Gancho até 0:03, fechamento a partir de 0:35. Confere?"

## 3. O que pode entrar
| Tipo | O que é | Quem executa |
|---|---|---|
| `cobertura` | imagem do evento sobre a fala (a voz continua) | câmera |
| `punch` | zoom seco na palavra de ápice | câmera |
| `zoom` | aproximação com intenção, fora da base automática | câmera |
| `enquadramento` | onde fica o rosto no vertical, quando não é óbvio (duas pessoas, palco) | câmera |
| `destaque` | palavra de destaque na legenda | legendas |
| `nome` | nome e cargo de quem fala, na primeira vez | legendas |
| `texto` | texto na tela: pergunta da entrevista, número, título | legendas |
| `abertura` | como começa: gancho, título, logo do evento | câmera e legendas |
| `encerramento` | como termina: logo, chamada, aplauso | câmera, legendas e som |
| `som` | momento de efeito sonoro, ou de a música subir | som |

## 4. Critérios
- **O conteúdo decide.** Cada item nasce do que está sendo dito: a cobertura mostra o que a fala cita ("a plateia lotou" → a plateia), e o punch cai na palavra que carrega a ideia. Nada de encher.
- **Cobertura:**
  - entra para mostrar o que a fala cita, para esconder um jump cut ruim (um `[hesitação]`, um corte com pouca mudança) ou para dar respiro numa fala longa;
  - dura 1,5–4 s no reel e 2–6 s no YouTube;
  - não cubra o rosto no gancho nem na frase de impacto: o rosto é o que segura;
  - escolha pelo `visual` (nítida, sem tremor), indicando a cena.
- **Punch:** só nas frases fortes. A frequência está no perfil. Nunca dois seguidos.
- **Destaque na legenda:** uma palavra por frase forte, às vezes duas: números, nomes, a palavra do ápice. Se tudo é destaque, nada é.
- **Nome na tela:** na primeira aparição de cada pessoa, com a grafia e o cargo dos materiais. Entra depois que ela começou a falar, fica 3–4 s e não fica sobre a legenda.
- **Som:** poucos efeitos, só nos momentos fortes. Liste o momento e a intenção ("impacto leve no punch de 'dobrou'"); a etapa de som escolhe o arquivo.
- **Abertura e encerramento:**
  - a peça começa no gancho, sem vinheta longa; no máximo, o logo do evento discreto;
  - termina limpa: a última frase e 0,5–1 s de respiro, ou logo e chamada, se o briefing pedir.
- **Variedade:** não repita a mesma fórmula (todo punch igual, toda cobertura do mesmo lugar).
- **Câmera e textos conversam:** marque onde o texto vai ficar (embaixo, no terço superior), para a câmera não pôr o rosto atrás dele.
- **Notas de edição** sobre o visual têm prioridade: faça como foi pedido e complete só o que faltar.
- **Asset que falta** (um logo de patrocinador, uma foto): peça à pessoa, não improvise com algo genérico. Liste `Materiais\` antes: o arquivo pode já estar lá com outro nome.

## 5. Formato da lista
Uma linha por item, numerada, no tempo da peça:
- `mp03 · 00:07,4 · punch · "dobrou" · forte · som: impacto leve`
- `mp04 · 00:09,0–00:12,5 · cobertura · cena v021-c03 (plateia de pé) · cobre o jump cut do s004`
- `mp05 · 00:01,2–00:05,0 · nome · Ana Souza, CEO da Empresa X · terço superior`

Planeje o gancho primeiro e com detalhe. Num YouTube longo, dá para aprovar por trecho, começando pelo gancho.

Antes de mostrar, releia o gancho:
- Cada item nasce desta fala, ou serviria para qualquer vídeo?
- A energia combina com aquele ponto?
- Estou repetindo a mesma fórmula?

## Entrega
Um `.mlt` com os cortes iguais, versão nova, e os marcadores `[mapa] mp03 punch "dobrou"` nos tempos dos itens, mais o `_CLAUDE\mapa_<id>.md`. Sem MP4: o mapa se revisa lendo.

## Revisão
Por número: "mp04 tira", "mp07 outra cobertura, com o palco", "põe punch em 'nunca'". Ao gravar de novo, preserve o status do que já foi aprovado. Anote os aprendizados.

## Aprovação
Marque `concluido`: o mapa trava sobre a versão do corte que ele leu. Diga quantos aprendizados ficaram anotados e sugira `/clear` e `/editar`.

## Perfil
Leia `estilo-camera.md` (frequência do punch), `estilo-legendas.md` (destaques), `estilo-som.md` (densidade de efeitos) e `identidade.md`, em `FERR\perfis\<perfil>\`.

## Regras comuns
Antes de começar, leia `../editar/regras-comuns.md`, ao lado desta skill (uma vez por sessão).

## Regras
- Nunca mova, renomeie ou apague arquivos da pessoa.
- Fale com a pessoa em português, de forma curta.
