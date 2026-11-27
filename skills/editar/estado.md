# Estado do evento (`_CLAUDE\projeto.json`)

Este é o esquema de referência para o script de estado e para os scripts das etapas. O arquivo cresce a cada etapa. Os ids são estáveis (`v001`, `r01`, `s004`, `mp03`, `cam07`, `sfx02`): é por eles que a pessoa pede ajustes.

```json
{
  "projeto": "2026-11-21_NomeDoEvento",
  "perfil": "padrao",
  "etapas": { "iniciar": "concluido", "preparar": "concluido", "pecas": "aguardando_aprovacao" },
  "briefing": "_CLAUDE/briefing.md",
  "materiais": {
    "logo": "Materiais/logo.png",
    "pessoas": [ { "id": "pe01", "nome": "Ana Souza", "cargo": "CEO da Empresa X", "grafia_confirmada": true } ],
    "patrocinadores": [ "Materiais/patrocinadores/marca.png" ],
    "termos": [ "nomes próprios, marcas e termos técnicos para a transcrição" ]
  },
  "midia": {
    "fps_projeto": "30/1",
    "arquivos": [ {
      "id": "v001", "arquivo": "Brutos/20261121_101500.mp4", "celular": "S23+",
      "gravado_em": "2026-11-21T10:15:00", "duracao": 84.2,
      "largura": 3840, "altura": 2160, "rotacao": 0, "fps": "30/1", "vfr": false, "hdr": false,
      "usar": "Brutos/20261121_101500.mp4", "tipo": "fala"
    } ],
    "sync": [ { "a": "v001", "b": "v014", "offset": 12.48, "confianca": 0.93 } ]
  },
  "transcricao": {
    "modelo": "large-v3",
    "arquivos": { "v001": { "palavras": "_CLAUDE/transcricao/v001_palavras.json", "frases": "_CLAUDE/transcricao/v001_frases.txt" } },
    "silencios": "_CLAUDE/transcricao/silencios.json",
    "engolidos": [ { "video": "v001", "inicio": 31.2, "fim": 33.0, "texto": "retranscrito sem contexto" } ]
  },
  "notas_edicao": [ { "id": "n01", "video": "v001", "inicio": 48.1, "fim": 53.9, "texto": "…", "interpretacao": "…", "etapa": "pecas", "confianca": "alta" } ],
  "visual": { "cenas": "_CLAUDE/visual/cenas.json", "folhas": "_CLAUDE/visual/folhas/", "rostos": "_CLAUDE/visual/rostos/" },
  "musicas": [ { "id": "mu01", "arquivo": "Musica/faixa.mp3", "bpm": 122, "batidas": "_CLAUDE/musica/mu01_batidas.json" } ],
  "pecas": {
    "r01": {
      "titulo": "Ana sobre X", "formato": "9x16", "tipo": "fala",
      "duracao_alvo": 40, "deriva_de": null, "musica": null,
      "etapas": { "cortes": "concluido", "mapa": "aguardando_aprovacao", "camera": "pendente",
                  "legendas": "pendente", "som": "pendente", "final": "pendente" },
      "cortes": { "versao": 2, "segmentos": [ { "id": "s001", "video": "v001", "inicio": 3.10, "fim": 15.62, "texto": "começo da frase…" } ] },
      "marcadores": [ { "id": "m001", "video": "v001", "tempo": 48.3, "tipo": "duvida", "texto": "…" } ],
      "mapa": { "base": { "cortes": 2 }, "itens": [ { "id": "mp01", "tipo": "punch", "tempo_peca": 7.4, "palavra": "dobrou", "detalhe": "…", "status": "aprovado" } ] },
      "camera": { "base": { "cortes": 2, "mapa": 1 }, "movimentos": [], "cobertura": [] },
      "legendas": { "base": { "cortes": 2 }, "formato": "hyperframes", "itens": [] },
      "som": { "base": { "cortes": 2, "camera": 1 }, "itens": [] },
      "entregas": [ { "etapa": "cortes", "versao": 1, "mlt": "Shotcut/r01_cortes_v01.mlt", "sha1": "…",
                      "revisao": "_CLAUDE/revisao/r01_cortes_v01.mp4", "em": "2026-11-21T18:00" } ]
    }
  },
  "pendencias": [ { "id": "p01", "peca": "r01", "etapa": "camera", "texto": "cam05 mais lento" } ]
}
```

- **Status de etapa:** `pendente`, `em_andamento`, `aguardando_aprovacao`, `aguardando_pessoa`, `concluido`, `nao_precisa`.
- **Tempos** de cortes, marcadores, cobertura e notas ficam no tempo do arquivo de origem (`usar`). Só o mapa guarda também o tempo da peça (`tempo_peca`), para a pessoa ler.
- **`base`:** cada bloco grava a versão das etapas de que partiu. Se a versão atual for maior, o status avisa que o bloco está desatualizado.

## O script de estado (`FERR\scripts\estado.py`)
É escrito na primeira vez da `edit-iniciar`, a partir deste esquema e dos comandos de `regras-comuns.md` §2.
- Grava de forma segura: escreve num arquivo temporário, troca pelo original e guarda o anterior em `_CLAUDE\projeto.json.bak`.
- A saída é curta, feita para o Claude ler.
- O `status` mostra:
  - as etapas do evento;
  - uma linha por peça (id, formato, tipo, etapa atual, versão do último `.mlt`);
  - as pendências;
  - o número de linhas `- [ ]` em `_CLAUDE\aprendizados.md`;
  - os alertas.
- Os alertas são:
  - bloco desatualizado (`base` menor que a versão atual);
  - `.mlt` entregue com hash diferente, ou seja, a pessoa mexeu e o Claude ainda não leu de volta;
  - arquivo citado no estado que sumiu;
  - etapa `em_andamento` há mais de um dia.
