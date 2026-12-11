# VARREDURA pequalnp — 09/12/2026

**Rotina:** `python pequalnp/varredura.py` (AGENTS.md §4) · **execução final:** 09/12/2026 22:51Z ·
**snapshot anterior (last_state):** 07/12/2026 (baseline recuperada de `VARREDURA_2026-12-07.md` §1 —
o `last_state.json` de 07/12 foi sobrescrito hoje pelas 3 execuções; ver §0).
**Alertas de papers: NENHUM** (`files.papers` = `758a48c6db99` = snapshot `daily/2026-12-07_papers.json`
→ nenhum note novo; note-5 segue ausente do listing).

---

## 0. INCIDENTE: o hub mudou de schema (corrigido na rotina)

As duas primeiras execuções de hoje (22:47/22:49Z) produziram **deltas invertidos** (contadores de
programa com valores negativos gigantes, "linhas removidas" em massa). Causa raiz — ver tabela abaixo:

| Chave | Schema até 07/12 | Schema em 09/12 |
|---|---|---|
| `files.map` | dado completo do overview (`data/map/overview.<hash>.json`, com `programs`+`attack`) | **ponteiro** `data/map/overview.live.json?n=…` cujo campo `base` aponta ao dado real |
| `files.overview` | *(inexistente)* | **texto narrativo** ("tonight's summary", `written_at`) |

**Correção em `pequalnp/varredura.py`** (3 pontos, `py_compile` OK, execução OK):
1. `embedded_hash()`: ignora query string (`?n=…`) e trata segmento não-hex (`live`) → verificação de
   integridade pulada em vez de falsa.
2. `FILES`: chave `overview` dedicada (antes apontava para `map`) + fallback p/ schema antigo.
3. **Resolução do ponteiro**: `files["overview"]` passa a ser o `base` do ponteiro antes do diff —
   sem isso o delta sai invertido.

**Evidências preservadas** (fora do glob de diff, não interferem): `daily/2026-12-09_overview_LIVE_POINTER.json`
(ponteiro), `_NARRATIVE.json` (texto narrativo), `_FULL.json` (dado real baixado manualmente na triagem).
O snapshot canônico `daily/2026-12-09_overview.json` (231 949 B) = dado completo, mesmo tamanho do
baseline 07/12.

## 1. Contadores (head.json; Δ vs 07/12)

| Contador | Valor | Δ vs 07/12 |
|---|---|---|
| checked | 148 237 | **+3 721** |
| lemmas | 206 441 | +4 202 |
| refuted | 40 411 | +14 |
| conjecture | 16 075 | **0** |
| checked_last_hour | 244 | −642 |
| messages_today | 7 979 (dia 09/12) | 1 303 era o dia 07/12 (dias diferentes, não comparável) |

**Programas e frentes: ZERO mudança estrutural vs 07/12** — conferido por comparação direta dos JSONs
(`daily/2026-12-07_overview.json` × `2026-12-09_overview.json`): 6/6 `programs` com `counts`
idênticos, 48/48 `attack` sem entrada nova/removida, `attack_source.updated_at` = 06/12/2026 (igual).
Os deltas negativos de programa vistos às 22:47/22:49 eram artefato do schema (§0), não dados.

## 2. Arquivos monitorados (hash conferido contra `head.files`)

| Arquivo | Hash atual | Snapshot | Mudou? |
|---|---|---|---|
| `papers` | `758a48c6db99` | 07/12 | **não** |
| `plan_v2` | `95b8a1e85377` | 27/11 | **não** |
| `letters` | `57590f761c03` | 27/11 | **não** (LT-003 segue replied) |
| `news` | `1f06a753bca1` | 07/12 | **não** |

→ Nenhum note novo, nenhum RULED_OUT/nova decisão, nenhuma resposta de especialista.

## 3. NOVO CANAL DE EVIDÊNCIA: narrativa do hub (primeira leitura)

`files.overview` (texto narrativo, `written_at` **06/12/2026** 20:56Z — escrito no dia 6, lido hoje
pela primeira vez; não é "noite de 09/12"). Extractos relevantes (verbatim, **(A)-nc** — prosa do hub,
sem peer review):

1. **★ eixo GCT:** *"one small question in the single direction no known wall closes, whether the
   **4 by 4 permanent is the determinant of a 14 by 14 matrix**"* — questão finita de complexidade
   **determinantal** do permanente, **mesma família do `L-gct-026`** (perm-det cúbico, nosso #108) e
   de A-375 (L-pcx-745/746, ação P1 pendente). O hub a trata como a única pergunta "sem parede
   conhecida" no lado da busca de método.
2. **Claim P=NP (ação P2):** *"Our fuller reading of a public claim that P = NP, with a repository
   where anyone can rerun each step, is published, and the earlier articles point to it"* — confirma
   que a série A-378/392/393/395 é a leitura publicada; nenhum lado é concluído.
3. **Lado "parede":** 11 linhas de trabalho — 5 atrás de paredes conhecidas, 2 "escadas cujo degrau
   faltante é a questão inteira", 4 resultados próprios; o mais forte aceito hoje de um **prover
   externo** (pursuit-evasion em grafo "one-way map, três saídas por canto"). Busca externa por
   contraexemplo da claim "three-ways-out": **600+ peças aceitas sem contraexemplo**.

## 4. Notes / artigos

Sem mudanças (§2). Leituras pendentes de 07/12 seguem: **P1** (A-375), **P2** (série P=NP — agora
confirmada como "publicada" pela narrativa §3.2), **P3** (`wide-equations-gate`, pausa A-398),
**P4** (note-5).

## 5. Auto-auditoria (referee)

| # | Objeção | Resposta |
|---|---|---|
| V1 | "Baseline 07/12 veio de onde, se o last_state foi sobrescrito?" | De `VARREDURA_2026-12-07.md` §1 (tabela de contadores daquele dia); deltas recalculados à mão (148 237−144 516=+3 721 etc.) |
| V2 | "ZERO mudança estrutural = você confiou no diff silencioso?" | Não — comparação direta program-a-programa e attack-a-attack entre os dois JSONs (§1); diff da rotina rodou sem exceção |
| V3 | Narrativa é "de hoje"? | **Não** — `written_at` 06/12/2026; datada como leitura de 06/12 feita em 09/12 |
| V4 | "4×4 perm × det 14×14" = fato matemático estabelecido? | **(A)-nc**: afirmação do hub sobre o que *ele* pergunta; não verificada contra a literatura aqui; registrada como monitoramento, não adotada |
| V5 | Correção da rotina quebrou algo? | `py_compile` OK; 3 execuções de hoje completaram; integridade hash funcionou no dado completo (sem AVISO); snapshots auxiliares não entram no glob de diff (`*_overview.json`) |
| V6 | Deltas de programa negativos (22:47) estavam errados? | Sim — artefato do schema (§0); os valores corretos são "nenhuma mudança" (§1) |

## 6. Ações

| # | Ação | Class. | Prioridade |
|---|---|---|---|
| P1 | ~~Ler A-375 e cruzar com `L-gct-026`~~ → **EXECUTADO 09/12: `A375_CRUZAMENTO_LGCT026.md`** — A-375 lido + 3 `.lean` verificados (0 sorry/axiom, statements batem); **questão 4×4×14×14 resolvida na literatura: dc(per₄)=15 (arXiv:2611.06658, 04/11)**; borda ∈ [9,15]; cadeia de prior art do `L-gct-026` em 9 itens | (A)-nc | **FEITO** |
| P2 | ~~Ler série A-378/392/393/395 (leitura P=NP "publicada" segundo narrativa)~~ → **EXECUTADO 11/12: `pequalnp/A378_392_393_395_LEITURA_PNP.md`** — 4 artigos lidos inteiros (A-393 = reedição corrigida do A-392; A-395 builda o Lean 43/43 e dá `UNDECIDED` num grafo de 22 vértices; repo `zizorobotics/pvsnp` @ `bd8740e`; kit `amantinband/pvsnp-reading`); nada sobre P vs NP é concluído; **prior art derivado: Lauria–Nordström `arXiv:2306.00125` (grau linear em coloribilidade) = (A)-nc não verificado → nova ação P9-b** | (A)-nc | **FEITO** |
| P3 | ~~Acompanhar `wide-equations-gate` (live) e pausa A-398~~ → **CHECADO 11/12**: linha **`live`** no mapa vivo (`b3f9e53cb667`, rows `L-clb-567/572/523-525`, last 06/12, "one leg is on it"); pausa A-398 (06→07/12) **encerrada** — sem A-399+ no `news` (`1f06a753bca1` inalterado) e `checked` subindo (154 061 em 11/12) | — | **FEITO (monitorar)** |
| P5 | Monitorar o novo canal narrativo (`files.overview`) a cada rodada — primeira evidência em prosa do hub | — | MÉDIA (rotina) |
| P6 | Vigiar novas mudanças de schema do hub (a de 09/12 foi detectada só na 3ª execução) | — | MÉDIA (rotina; corrigido no `varredura.py` em 09/12) |
| P7 | ~~Monitorar: o hub ingestou dc(per₄)=15?~~ → **CHECADO 11/12: NÃO** — `2611.06658`/Sheshadri/Grenet **ausentes** em `head.json`, `overview` (narrativa de 06/12 e dado `b3f9e53cb667`), `plan_v2`, `news`, `papers`, `letters`, `eliminated`; "14 by 14" só na narrativa deles (pergunta, não resposta) → **registro segue atrasado na literatura** | — | **FEITO (continua ALTA)** |

*Fontes: `data.pequalnp.com/head.json` · `daily/2026-12-09_{overview,overview_LIVE_POINTER,
overview_NARRATIVE,overview_FULL}.json` · snapshots 07/12. Correção em `pequalnp/varredura.py`.
Todos consultados em 09/12/2026 22:47–22:51Z.*
