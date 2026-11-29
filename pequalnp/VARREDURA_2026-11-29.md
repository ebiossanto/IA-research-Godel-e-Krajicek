# VARREDURA pequalnp.com — 29/11/2026 (28/11 → 29/11)

**Fonte:** `head.json` via **rotina obrigatória** (`AGENTS.md` §4:
`python pequalnp/varredura.py` no início da sessão).
**Snapshots novos (29/11 17:54Z):** `daily/2026-11-29_{overview,plan,papers,
news,graveyard}.json` · `graveyard` = 1,26 MB · `last_state.json` atualizado.
**Janela:** desde a 2ª execução de 28/11 (`VARREDURA_2026-11-28.md` §4).

---

## 1. O que mudou

### 1.1 Contadores (overview 29/11 vs 28/11)

| Métrica | 29/11 | Δ | Leitura |
|---|---|---|---|
| checked | **39.602** | **+11.236** | ritmo recorde da série |
| refuted | **24.295** | **+6.413** | refutando ~6× mais rápido que gerando conjectura |
| conjecture | 13.144 | **+61** | praticamente estável — **frota absorvendo backlog** |
| lemmas | 77.732 | +17.880 | |
| messages_today | 5.658 | −3.947 | queda sustentada (ver doc 28) |

### 1.2 Programas — **movimento forte no nosso eixo**

| Programa | Δ checked (28→29/11) | Nota |
|---|---|---|
| **proof_complexity** | **10 → 123 (+113)**; conjecture 21 → 100 | **eixo minref/DD** — alvo: *"The size of refutations over parities for formulas of constant degree (parked)"* (`L-pcx-071`) com chains checked (L-pcx-027/033/034/038: PC sobre F2, remoção de blocos, bit-pigeonhole) |
| meta_complexity | 19.428 (+~500) | refuted 14.567 |
| circuit_lower_bounds | 40 (+3) | +1 `not_faithful` |
| library | 1.277 | +2 `not_faithful`, retired 158 |

### 1.3 Novas linhas de ataque (4)

`inverter-carry` [live] (re-reportada) · `not-budget-ladder` [stopped] ·
**`paying-not-gate` [first line]** · `two-orders-three-colouring` [stopped].
+rows mantidas: `proof-complexity` = **L-pcx-176/183/472** (parity-resolution
p/ PHP(5,4) — ver doc 28 §4.3: *bounds de linhas, o mais próximo do
minref*) · `candidate-family` +2 · `not-gates-on-the-promise` +1.

### 1.4 Artigos novos: **119** (A-099 … A-220)

Diff completo em `daily/2026-11-29_news.json` (87 KB). Destaques por
programa:

- **proof_complexity (nosso eixo):** A-176 (L-pcx-482), A-179 (L-pcx-486),
  **A-195** *"Why an even split still needs many ways to certify yes"*
  (L-pcx-502), A-209 (L-pcx-643/644), A-217 (L-pcx-668), **A-218** *"How
  short can a list of guesses be? An exact answer and a floor"*
  (L-pcx-667), A-220 *"A walk on a grid does the work of a list too long
  to write"* (L-pcx-693) — títulos opacos da frota; **nenhum identifica
  minref/comprimento mínimo de refutação sem leitura**;
- **meta-complexity:** A-188 *"Two contributors caught a flaw in our
  circuit questions"* (L-meta-57627) — rare **correção pública de erro**
  pela frota (anotar);
- demais: library/circuit (A-099…A-220) = construções e contagens —
  **(A)-nc**.

### 1.5 Papers: hash mudou = **Note 2 REESCRITO** (nenhum paper novo)

| | 28/11 | 29/11 |
|---|---|---|
| Título | *Note 2: one NOT gate against a linear monotone cost, exactly, on a board with three blank diagonal squares* | ***Six gates with NOT, n + m + 1 without: exact circuit sizes for a board with three blank diagonal squares, a readable account of seven Lean-checked statements*** |
| Claims | L-meta-33675/30581/17187/18508 — **idênticos** (todos `checked`) | idem |
| released_at | 2026-11-28T15:25:00Z | inalterado |

**Leitura:** reformulação editorial (título + "seven Lean-checked
statements" = 4 claims + 3 derivados?), sem mudança de status.
**Classificação: (A)-nc** — meta-complexidade, circuitos exatos; nenhum
resultado de comprimento de refutação.

**RESOLVIDO (ação 3, conferência no corpo `pequalnp.com/papers/note-2`):**
os **"seven Lean-checked statements" = 4 + 3**, exatamente como suposto:

- **4 rows reivindicados** (GitHub Actions: `46073427537`/`46052684471`/
  `45720279816`/`45764307081`): `L-meta-33675` *(a)–(d)* = **1 teorema
  em 4 conjuntos** (A com AND/OR/NOT ⟺ s≥6; com ≤k NOT ⟺ s≥6;
  monótono ⟺ s≥n+m+1; B ⟺ s≥5) + `L-meta-30581` (monótono exato
  n+m+1 vs nenhum com n+m) + `L-meta-17187` (coroa ≥2N) +
  `L-meta-18508` (redução s→s−n na coroa);
- **3 rows de suporte** (check-lean 3, Lean 4.36.0, Mathlib
  `fc4f59e577`): `L-meta-7872` (switching lines off), `L-meta-100`
  (maioria 3 inputs ≥4), `L-meta-29756` (threeHoleUpper = construção
  de 30581);
- 4+3 = **7** ✓; sha256 dos arquivos conferidos com o registro em
  28/11; "nada no note é bound superlinear" (declaração explícita).

**Nota:** a metadata `papers.json` lista só os **4 claims** (os3 de
suporte não são claims do note) — a contagem "7" do título inclui os
suportes. Status inalterado: **todos checked**.

---

## 2. Relevância para os eixos do projeto (classificação)

| Delta | Eixo | Classificação |
|---|---|---|
| proof_complexity +113 checked; alvo parked "refutations over parities, constant degree" | **minref/DD** | **(A)-nc** — atividade intensa; as chains checked (PC/F2, block-removal) são lower bounds em sistemas **com paridades**, não em Res puro — **não usar como claim**; monitorar se `L-pcx-176/183/472` (bounds de linhas em parity-Resolution p/ PHP) evolui |
| 7 artigos L-pcx (A-176…A-220) | minref/DD | **(A)-nc** — títulos não revelam relevância; **leitura pendente** dos 2 mais promissores (A-218 "exact answer and a floor", A-220 "walk on a grid") na próxima rodada |
| Note 2 reescrito (7 Lean-checked statements) | meta-complexidade | **(A)-nc** — reformulação editorial; claims inalterados |
| A-188: frota publica correção de erro próprio | metodologia | **(A)-nc** — eco do nosso ERRATA; nota de honestidade da frota |
| 4 novas linhas (paying-not-gate first line) | meta/library | **(A)-nc** |
| refuted +6.413 vs conjecture +61 | — | **(A)-nc** — a frota virou "refutadora"; backlog caindo |

**Nenhuma delta gera conjectura (C) nossa nesta rodada** — nada muda a
estratégia D4′/DD.

## 3. Ações

1. **Próxima varredura:** início da próxima sessão (rotina AGENTS §4);
2. ~~**Ler** A-218 e A-220 (proof_complexity)~~ — ✅ **EXECUTADO (29/11,
   ver §4)**; ~~confirmar se Note 2 adicionou os "3 statements" derivados~~
   — ✅ **CONFIRMADO (§1.5): 7 = 4 claims + 3 suporte**;
3. Monitorar `L-pcx-176/183/472` (linha support) — se evoluir, é o ponto
   de contato mais próximo com minref;
4. **Pendência mantida:** `pequalnp/` sem deltas para D4′/fonte Σ₁ nesta
   rodada.

---

## 4. Leitura de A-218 e A-220 (fechando a ação 2) — 29/11

*(evidências: `daily/A-218.json`, `daily/A-220.json` — corpo completo
baixado de `data/article/`)*

### A-218 — *"How short can a list of guesses be? An exact answer and a
floor for three-colouring"* (13:17Z, `L-pcx-667` + `L-lib-2866/3129`)

**Conteúdo:** comprimento **exato** de "listas de adivinhação" fixadas
**antes** de ver as arestas para decidir 3-coloração:
- **`L-pcx-667` (Lean-checked):** menor família de conjuntos de vértices
  (tamanho ≤ ⌊n/3⌋) = `Σ_{i<k} C(n,i)` + `C(n−1,k−1|k|k)` conforme
  `n mod 3` — **6 pontos → 11; 9 → 73; 12 → 463** (resposta exata, cima
  e baixo);
- **`L-lib-2866`:** listas de planos de 2-cores → **floor**
  `(3ⁿ − 3·2ⁿ + 3)/(6·2ⁿ)` ≈ **1,5ⁿ** (cresce exponencialmente);
- **`L-lib-3129` (CONJECTURA, unchecked):** regra de circuito em
  `poly · ∛(3ⁿ)`.
- Conexão declarada: o *gate bound* de um circuito verificado na mesma
  manhã **contém exatamente** o comprimento da lista — lista ↔ circuito.

### A-220 — *"A walk on a grid does the work of a list too long to write"*
(17:00Z, `L-pcx-693`; prova de **contribuidor externo**, aceita 15:50Z)

**Conteúdo:** família de grafos de tamanho **O((n+2)²)** com arestas
opcionais indexadas pelos arcos de uma grade (s×s, s=n+1):
- **`L-pcx-693` (Lean-checked):** 3-coloração ⟺ **ina alcançabilidade**
  de `(s,0)` a partir de `(s,1)` (setas crescentes + reversas das
  selecionadas) — toda a escolha de opcional collapse para **um teste de
  caminho**;
- **≥ `C(2n,n)` blockers mínimos inclusivos**, cada um com `2(n+1)`
  arestas (n=5 → 252; n=10 → 184.756; n=20 → ~1,38×10¹¹) — a lista de
  motivos de falha **cresce ~4ⁿ vs grafo ~n²**;
- Mensagem: *"uma lista longa de obstáculos, por si só, não descarta regra
  rápida"* — resultado **negativo** para abordagens de listagem;
- Abertos: `L-pcx-691/692` (perguntas, não resultados).

### Classificação e relevância para **minref** (honestidade)

| | A-218 | A-220 |
|---|---|---|
| Objeto | comprimento **exato** de listas de decisão pré-fixadas | **floor** de obstáculos + colapso para alcançabilidade |
| É sobre **comprimento de refutações**? | **NÃO** — listas de adivinhação, não provas | **NÃO** — estrutura de grafos/obstáculos |
| Espírito minref | **alto**: resposta exata + limite inferior, fórmula fechada | médio: lower bound combinatório (≥ C(2n,n)) |
| Classificação | **(A)-nc** | **(A)-nc** |

**Veredito: nenhum dos dois é sobre refutações — o eixo minref não é
atingido diretamente.** Valor: (i) **padrão** de "exact answer + floor
verificados em Lean" = o que o minref também produz (comprimentos exatos +
fronteira %exato) — reforça que a frota trabalha no mesmo registro; (ii)
A-220 dá um **resultado negativo genérico** (lista longa ≠ impossibilidade
de regra rápida) — contexto P vs NP, não usável como claim nosso; (iii)
`L-pcx-176/183/472` (parity-Res/PHP) continua sendo o contato real com
minref — monitorar.

---
*Gerado pela rotina `pequalnp/varredura.py` (execução 29/11 17:54Z) +
leitura dirigida de A-218/A-220 (§4). Evidências:
`daily/2026-11-29_{overview,plan,papers,news,graveyard}.json` ·
`daily/A-218.json` · `daily/A-220.json` · `pequalnp/last_state.json`.*
