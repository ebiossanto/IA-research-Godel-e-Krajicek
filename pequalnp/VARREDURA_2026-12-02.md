# VARREDURA pequalnp.com — 02/12/2026 (01/12 → 02/12)

**Fonte:** `head.json` via **rotina obrigatória** (`AGENTS.md` §4:
`python pequalnp/varredura.py` no início da sessão).
**Execução:** 02/12 **03:57Z** · **Snapshots novos:**
`daily/2026-12-02_{overview,plan,papers,news,graveyard}.json` ·
`last_state.json` atualizado.
**Janela:** desde 01/12 02:35Z (`VARREDURA_2026-12-01.md`).
**Alerta do run:** `*** NOVO PAPER (hash de papers mudou) ***` — ver §4:
na verdade é uma **REMOÇÃO** (note-3/note-4 saíram do listing).

---

## 1. O que mudou

### 1.1 Contadores (02/12 vs 01/12)

| Métrica | 02/12 | Δ | Leitura |
|---|---|---|---|
| checked | **82.402** | **+22.609** | 2º recorde seguido (01/12: +20.191) |
| refuted | **38.223** | **+5.358** | líquido refutador |
| conjecture | **9.317** | **+757** | **1ª SUBIDA desde 29/11** (após −4.584 e fortes quedas) — frota gerou backlog mais rápido do que converteu |
| lemmas | 130.731 | +28.794 | |
| checked_last_hour | 373 | −831 | queda de ritmo horário |

### 1.2 Programas (diff exaustivo `overview` 01/12 → 02/12)

| Programa | Δ (01→02/12) | Nota |
|---|---|---|
| **meta_complexity** | checked **+21.616**; refuted +4.473; conjecture **−1.211**; retired +18; surplus +6; in_work −2 | motor do ritmo |
| **proof_complexity** | checked **+48 (505→553)**; conjecture **−35 (143→108)**; refuted +1; **retired +3** | **nosso eixo — ver §3** |
| library | checked +938; conjecture +2.011; refuted +883; **not_faithful +42**; retired +5; in_work −2 | 42 entradas marcadas **não-fiéis** = disciplina de fidelidade |
| gct | checked +4; conjecture −4 | |
| circuit_lower_bounds | checked +3; conjecture −4; refuted +1 | |
| p_eq_np_search | sem mudança nos counts | — mas **hard link mudou** (§2) |

### 1.3 Linhas de ataque

**SEM MUDANÇA — diff exaustivo 39 → 39 linhas** (0 novas, 0 status,
0 rows). `attack_source`: commit `cbe30a0` → `d0662ce`
(updated 02/12 00:57Z, `read_by seat-redteam-2`) — commit novo,
conteúdo idêntico.

### 1.4 Artigos novos: **17** (A-254 … A-277, todos 01/12)

- **⭐ A-268 (proof_complexity) — DESTAQUE DO NOSSO EIXO** (corpo
  baixado: `daily/A-268.json`): *"More than 300 lines, at most 1,294:
  contributors fence in a proof's length for one 27-point graph"* —
  **duas linhas checadas 01/12** bracketam o comprimento da menor
  refutação de um grafo **não-3-colourable de 27 vértices/53 arestas**:
  **`L-pcx-718`: existe refutação ≤ 1.294 linhas** · **`L-pcx-720`:
  nenhuma ≤ 300 linhas** → menor refutação ∈ **(300, 1.294]**. Sistema:
  **cada linha é uma disjunção de equações lineares sobre F₂**
  (sistema de paridades — mesma família do parked `L-pcx-071`);
  proofs de **contribuidores externos**, checadas no checker.
  Transparência declarada: **1 grafo, 1 sistema, lacuna ≈1.000 linhas**;
  segunda parte ("equal side": resumo/tidy-rule, 4 tamanhos, 3
  domésticos + 1 que estourou) = **computed, NOT checked**.
- Demais 16 (A-254/255/256/257/258/259/260/261/262/263/264/265/268′/
  271/273/274/277): onda de **lower bounds de circuito com NOT gates**
  (clique, edge detection, lookup tables, regras de dois pontos) +
  checagens meta rápidas = **(A)-nc**.
- **Lacuna no feed:** 6 IDs da faixa (A-266, 269, 270, 272, 275, 276)
  não aparecem no diff — rollover ou remoção do feed; monitorar.

### 1.5 Papers: **REMOÇÃO de note-3 e note-4** (o alerta "NOVO PAPER" = hash mudou p/ MENOS)

| Snapshot | hash | conteúdo |
|---|---|---|
| 29/11 | `7BBE6CA7…` | note-2, note-1 |
| **01/12** | **`61922DEC…`** | **note-3, note-4, note-2, note-1 (4 papers)** |
| **02/12** | **`7BBE6CA7…` (= 29/11)** | **só note-2, note-1** |

- **Re-fetch manual (02/12, após o run) confirma no servidor:**
  `head.json` aponta `data/papers.7bbe6ca76f6d.json` → **note-3/note-4
  NÃO estão mais no listing** (publicados 30/11 12:30Z/13:00Z;
  presentes até 01/12);
- **Evidência local preservada:** `daily/2026-12-01_papers.json`
  (3.289 B), `daily/note-3.txt`, `daily/note-4.txt`,
  `daily/L_meta_98338.lean` (139 KB), `daily/note2_corpo_*.html`;
- **Leitura:** possível reversão da governança **R-204** ("papers need
  no founder approval", anotada na varredura 12-01) ou reorganização
  de endpoint — **não especular**: registrar os dois fatos
  (publicados 30/11 ✅ · ausentes do listing 02/12 ✅) e monitorar.

### 1.6 Plan (diff `plan.json` 01 → 02/12): **2 hard links novos**

1. **`meta_complexity` hard_link:** `L-meta-3754` (least lift-fixed
   circuits, conjecture) → **`L-meta-115538` "K-FLOOR"**: *para algum
   tamanho de clique k(v) e camada l(v), todo circuito AND/OR do slice
   de clique na camada l(v) excede v^c portões, para todo c, com
   infinitos tamanhos* — **o novo alvo duro do programa meta**
   (alinha com a onda de artigos de clique A-254/259/260);
2. **`p_eq_np_search` hard_link:** `L-alg-005` (retired — bit PHP
   R(lin) restateado; antecessor `L-alg-004` refutado pelo checker) →
   **"One fixed rule for three-colourability at every size"**: uma
   **regra fixa única** que decide 3-colourabilidade para todo grafo —
   *"em nossas corridas de computador (computed, sem checker), toda
   regra testada falha numa família de grafos construída para
   derrotá-la: regras que só adicionam fatos sobre poucos vértices
   erram quebras de paridade codificadas como grafos"*;
3. `kills`: today 0 → 0 · median_life 5 → 6 min · targets dos 6
   programas inalterados (**`L-pcx-071` segue parked**).

### 1.7 Letters / graveyard

- **letters: sem mudança** (LT-001/002/005 `sent`; LT-003/004
  `replied` já registrados nos docs 27/12-01);
- graveyard: 1,71 → **1,99 MB** (5.209+ entradas, todas `r`).

---

## 2. Relevância para os eixos do projeto (classificação)

| Delta | Eixo | Classificação |
|---|---|---|
| **A-268 / `L-pcx-718`+`L-pcx-720`**: bracket **(300, 1.294]** do comprimento da menor refutação, **sistema de paridades**, 1 grafo 27-pt, checado | **minref/DD** | **(A)-nc** — **contato MAIS próximo com minref até agora**: resultado de COMPRIMENTO (não só grau como A-230), em instância concreta com limite inferior+superior = a SEMÂNTICA `lb`/`minref` do `minref_deep`; par estrutural do parked `L-pcx-071` → **MONITORAR** |
| **Hard link `K-FLOOR` (`L-meta-115538`)**: lower bound superpolynomial p/ slice de clique | meta | **(A)-nc** — novo flagship deles; monitorar |
| **Hard link p_eq_np_search: regra fixa p/ 3-colourabilidade** (computed, não checado) | **L2→L3 / P vs NP** | **(A)-nc** — a linha de busca deles virou "regra única vs famílias adversariais"; ecoa a lógica de famílias geradoras (C2) mas nada formal checado |
| **Remoção de note-3/note-4** do listing | metodologia | **(A)-nc** — governança (R-204); evidências locais preservadas; monitorar reversão |
| conjecture **+757** (1ª subida) vs refuted +5.358 | — | **(A)-nc** — ver tendência nas próximas varreduras |
| library **not_faithful +42** | metodologia | **(A)-nc** — marcador de fidelidade de formalização (eco do nosso protocolo de fidelidade da auditoria) |
| 16 artigos NOT-gate/clique | meta/clb | **(A)-nc** |

**Nenhum delta gera conjectura (C) nesta rodada** — nada muda a
estratégia D4′/DD; o único item de ação é o monitoramento de A-268.

## 3. Ações

1. **Próxima varredura:** início da próxima sessão (rotina AGENTS §4);
2. **MONITORAR `L-pcx-718`/`L-pcx-720` (A-268)** — se publicarem
   versão geral (família de grafos) ou apertarem a lacuna
   (300↔1.294), é o resultado externo de **comprimento** mais próximo
   de minref; checar também se `L-pcx-709` (A-230, grau) avança na
   metade de baixo e se `L-pcx-071` sai de *parked*;
3. Acompanhar **`K-FLOOR`** (hard link meta) e a **regra fixa de
   3-colourabilidade** (hard link p_eq_np_search);
4. **Papers:** verificar na próxima varredura se note-3/note-4 voltam
   ao listing (reversão R-204 vs glitch) — local já preservado;
5. Feed: 6 IDs faltantes (A-266/269/270/272/275/276) — observar.

---
*Gerado pela rotina `pequalnp/varredura.py` (execução 02/12 03:57Z) +
diffs diretos `daily/2026-12-01_* × 2026-12-02_*` + re-fetch manual do
listing de papers + leitura dirigida de A-268. Evidências:
`daily/2026-12-02_{overview,plan,papers,news,graveyard}.json` ·
`daily/A-268.json` · `daily/2026-12-01_papers.json` (registro da
remoção) · `pequalnp/last_state.json`.*
