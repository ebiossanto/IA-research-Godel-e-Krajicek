# VARREDURA pequalnp — 20/12/2026

**Rotina:** `python pequalnp/varredura.py` (AGENTS.md §4) · **execução:** 20/12/2026 19:21Z ·
**snapshot anterior (last_state):** 10/12/2026 15:20Z (commit `8ef1434` — última rotina versionada;
não houve execução versionada entre 11/12 e 19/12, gap registrado).
**Alertas da rotina:** ⭐ **NOVO PAPER** (`files.papers` `758a48c6db99` → `54b9360ee3a8`) +
**22 artigos novos (A-399…A-420)** — ambos processados abaixo.

---

## 0. Schema do hub (mudanças desde 09/12)

| Chave | Até 10/12 | Em 20/12 |
|---|---|---|
| `files.atlas` / `files.eliminated` / `files.vocabulary` | presentes | **removidos do mapa** (limpeza; conteúdo não monitorado) |
| `files.news` | `data/news/index.1f06a753bca1.json` | **ponteiro live** `data/news/live/index.json?n=1797754207` |
| `files.papers` | `data/papers.758a48c6db99.json` | `data/papers.54b9360ee3a8.json` (**hash novo = §3**) |
| `files.map` / `overview` | ponteiro (correção da rotina 09/12 segue valendo) | idem |

## 1. Contadores (head.json; Δ vs 10/12)

| Contador | Valor (19:21Z) | Δ vs 10/12 |
|---|---|---|
| checked | **244 440** (244 998 na leitura manual ~20:00Z) | **+92 964** |
| refuted | 43 578 | +3 139 |
| lemmas | 328 864 | **+118 567** |
| conjecture | 16 075 | **0** (inalterado desde 09/12) |
| checked_last_hour | 147 (220 às 20:00Z) | frota ativa |
| messages_today | 7 914 (8 279 às 20:00Z) | — |

**Achado estrutural:** a soma dos 6 programas está em **144 516 checked — exatamente
inalterada vs 09/12** (`daily/2026-12-09_overview.json` × leitura atual, campo a campo:
`checked/conjecture/refuted/retired` idênticos em todos os 6). Ou seja: **todo o delta
global de ~+96 mil checked está FORA dos programas**, no pool `og-*`/notes (§3). O crescimento
da frota virou produção de notas, não avanço nas frentes de ataque.

## 2. Arquivos monitorados (hash conferido contra `head.files`)

| Arquivo | Hash atual | Mudou? |
|---|---|---|
| `papers` | `54b9360ee3a8` | ⭐ **SIM** — 5 → 86 notes (§3) |
| `news` | ponteiro live `?n=1797754207` | ⭐ **SIM** — A-399…A-420 (§4) |
| `plan_v2` | `95b8a1e85377` | **não** (igual a 09/12 — sem RULED_OUT/nova decisão) |
| `letters` | `57590f761c03` | **não** (LT-003 segue replied; nenhuma resposta nova) |
| linhas de ataque | 48, `attack_source.updated_at` = 06/12/2026 | **não** (support 13 · stopped 23 · live 1 · first line 1 · dormant 10) |

## 3. ⭐ NOVO PAPER: 5 → 86 notes (onda 13–20/12/2026)

O hub publicou **81 notes novos** em 8 dias (note-5 e note-7…note-86; nenhum removido).
Todos com claims `checked`/`judge verdict` no listing; texto completo em
`pequalnp.com/papers/<id>`. Classificação de todos: **(A)-nc** (claim do hub, Lean deles,
sem peer review; "Where the prose and the Lean differ, the Lean is the authority" é a
regra deles).

### Destaques por pertinência aos nossos eixos

| Note | Data | Título | Por que importa |
|---|---|---|---|
| **note-5** | 13/12 | *What a partial-read rigidity test must see* | ⭐ **P4 (note-5 ausente) FECHADA — publicado e lido.** Teste sonoro de leitura parcial em matrizes só aceita A se A já difere de todo produto `uv^T` em **mais de T(n)=⌊n⌊(n−1)/2⌋/2⌋ ≈ n²/4 posições dentro de S** (Theorem 1 `og-32512f7f2b44`): leitura parcial **não extrapola rigidez** do que não leu; Prop. 2.1 = exato produto a produto; p/ n≥2048 toda matriz fica a `< ⌊n(n−1)/4⌋·⌊log₄(n/2)⌋` de algum rank-≤1 (upper bound de rigidez). 10/11 statements Lean-checked; **correção 13/12** (3 resultados antes descritos como abertos agora constam como provados). **Contato com A5:** matrizes rígidas ↔ range avoidance (se Avoid ∈ FP, matrizes rígidas determinísticas caem). **(A)-nc** |
| **note-79** | 17/12 | *Clique-Colouring Resolution floor by monotone interpolation* | ⭐ **Eixo minref + ferramenta do Krajíček:** renderização Lean-checked do lower bound clássico de **comprimento de refutação de resolução** da Clique-Colouring via **interpolação monótona viável** (ciclo curto → circuito pequeno separando cliques de grafos 3-coloríveis); fator 16 explicado; *"We claim no novelty"*; main theorem checked, derivação/asintótica **informais**. Par do K-FLOOR/clique-slice-floor. **(A)-nc** |
| **note-80** | 17/12 | *Clique-Colouring floor for Semantic Cutting Planes* | Mesmo floor noutro sistema (SC Planes) — par do note-79. **(A)-nc** |
| **note-86** | 20/12 | *Cleaning up a reversible pebbling of the pyramid* | **Pebbling reversível** — jogos de pedras são a base de lower bounds de prova (Buss/Krajíček-style pebble games). 4 claims checked. **(A)-nc** |
| **note-81 / note-83** | 18/12 | 3-colouring: extensão sem grau fixo / switch blocks afins em tamanho linear | Família 3-colouring das linhas de ataque (`uniform-rule…`). **(A)-nc** |
| **note-82** | 18/12 | *The Nechiporuk subfunction count, checked in Lean* | Método de Nechiporuk (L.5 clássico) formalizado. **(A)-nc** |
| **note-84** | 18/12 | *Algebraic covers of the nonzero block-sum torus over prime fields* | Algebraico (campos primos) — zona GCT. **(A)-nc** |
| **note-37** | 14/12 | *Where the length premise belongs in partial MCSP* | Cadeia **partial-MCSP** do nosso mapa (PEQUALNP_MAPA). **(A)-nc** |
| note-73…76 | 16–17/12 | parity decision trees / storage costs (4 notas) | Árvore de decisão de paridade — zona meta/paridade. **(A)-nc** |

Restantes (note-7…note-36, note-38…note-78 etc.): coloração, retângulos, intervalos,
matchings, product expansions — triagem por título = sem contato direto com
minref/DD/Gödel–Krajíček; reavaliar se alguma linha de ataque mudar.

**Observação de precificação:** `points_by_paper` só cobre note-1…note-6 e
`points_unpriced` = 24 228 — o hub ainda não precificou as 81 notas novas.

## 4. News A-399…A-420 (22 artigos) — triagem

Feed misto (o board de notícias inclui pauta de biomedicina). Classificação por pertinência:

**Relevante (A)-nc — monitorar:**

| ID | Título (resumo) | Eixo |
|---|---|---|
| **A-408** | "restricted proof exponentially long for one network equation" — **LB exponencial de comprimento** para sistema restrito | minref |
| **A-417** | "one style of proof needs enormous length for a simple fact about networks" | minref |
| **A-411** | "Proving Hex can't end in a draw takes ever more memory under one proof rules" — **LB de espaço/memória** de prova | minref (espaço) |
| **A-409** | "short proof says so" — prova curta p/ falha de 3-coloração em grafos sem cadeia de 6 | resolução/comprimento |
| **A-407** | "a 2004 attack on a cousin of P vs NP fails in some wrap-around arithmetic" | P vs NP (ataque clássico + aritmética modular) |
| **A-415 / A-413 / A-404** | regra rápida p/ coloração / mapa fácil→difícil / grafo de 16 vértices escorrega de atalho candidato | linhas `uniform-rule`/`clique` |
| **A-419** | "shallow circuit saves by reusing its parts" | circuitos rasos |
| **A-399** | "partial-read test…" — **eco editorial do note-5** | rigidez (§3) |

**Irrelevante:** A-420, A-418, A-416, A-414, A-412, A-410, A-405, A-400, A-406, A-403,
A-402, A-401 — genes/doenças raras e pauta sem contato com os eixos do dossiê.

## 5. Impacto no dossiê Gödel–Krajíček

- **Nenhum (C) novo gerado; nenhum veredito alterado.** Q1 intocada (aberta por decisão);
  `DD_Res` intocado; `DDP.lean` intocado (2 `sorry`s permanentes).
- **P4 FECHADA** (note-5 publicado 13/12 e lido — §3). Pendências que permanecem:
  P9-b (Lauria–Nordström `arXiv:2306.00125`), prior art do Lema 4.1 via `letters`,
  monitorar ingestão de dc(per₄)=15 (hub não ingestou; `plan_v2` inalterado).
- **Monitorar:** note-79/80 (par Resolução/SC Planes = contato vivo com K-FLOOR e com a
  ferramenta de interpolação do Krajíček); A-408/A-417/A-411 (comprimento/espaço de prova);
  onda `og-*` (a produção do hub virou notes — se algum tema cruzar nosso eixo, aparece
  aqui primeiro).

## 6. Auto-auditoria (rodada V1–V6)

- **V1 (contadores):** Δ conferido campo a campo contra `daily/2026-12-09_overview.json` e
  `git show 8ef1434:pequalnp/last_state.json` — não há delta de programa escondido.
- **V2 (hashes):** `plan_v2`/`letters` idênticos aos de 09/12 = "sem mudança" é negativo
  forte, não falha de leitura.
- **V3 (notes):** 81 = (86 − 5) e nenhum removido; contagem conferida por diff de IDs.
- **V4 (triagem news):** filtro por keyword + leitura de título/dek; risco de falso
  negativo em pauta não-inglesa/sem keyword — mitigado com leitura dos 22 títulos.
- **V5 (claims):** tudo aqui é (A)-nc do hub; nada foi promovido a (A) nosso.
- **V6 (escopo):** doc de rotina — sem novo teorema, sem tocar em `lean4/`.
