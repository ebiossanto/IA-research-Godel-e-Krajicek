# VARREDURA pequalnp.com — 01/12/2026 (29/11 → 01/12)

**Fonte:** `head.json` via **rotina obrigatória** (`AGENTS.md` §4:
`python pequalnp/varredura.py` no início da sessão).
**Execuções:** 01/12 **02:31Z** (delta completo vs 29/11) + **02:35Z**
(conferência; +80 checked — deltas já consumidos na 1ª).
**Snapshots novos:** `daily/2026-12-01_{overview,plan,papers,news,
graveyard}.json` · `graveyard` = **1,71 MB** (5.209 entradas) ·
`last_state.json` atualizado.
**Janela:** desde 29/11 17:54Z (`VARREDURA_2026-11-29.md`).

---

## 1. O que mudou

### 1.1 Contadores (01/12 vs 29/11)

| Métrica | 01/12 | Δ | Leitura |
|---|---|---|---|
| checked | **59.793** | **+20.191** | novo recorde da série (29/11 já foi +11.236) |
| refuted | **32.865** | **+8.570** | |
| conjecture | **8.560** | **−4.584** | **primeira queda forte** — frota convertendo backlog em vez de acumular |
| lemmas | 101.937 | +24.205 | ultrapassou 100 mil |

### 1.2 Programas (diff exaustivo `overview` 29/11 → 01/12)

| Programa | Δ | Nota |
|---|---|---|
| **meta_complexity** | checked **36.506 → 56.533 (+20.027)**; refuted +8.569; conjecture −4.472; retired +24; surplus +5 | motor do ritmo recorde |
| **proof_complexity** | checked **461 → 505 (+44)**; conjecture 182 → 143 (−39); refuted +1 | **nosso eixo** — ver A-230 §1.4 |
| gct | checked +21; conjecture −21 | |
| library | checked +97; conjecture −50; +1 `not_faithful`; retired +3 | |
| circuit_lower_bounds | checked +2; conjecture −2 | |
| p_eq_np_search | sem mudança | |

### 1.3 Linhas de ataque

- **2 NOVAS:** **`clique-slice-floor`** [first line] (8 rows) ·
  **`uniform-rule-three-colouring`** [first line] (15 rows);
- `paying-not-gate`: **7 → 11 rows** (+4: `L-meta-12038/77678/77689/8613`);
- **`proof-complexity`: SEM MUDANÇA** (support, 5 rows = `L-pcx-176/183/
  472` + `L-pcx-203/204`) — monitoramento mantido;
- demais ~30 linhas: sem mudança · `attack_source`: commit novo,
  `read_by seat-redteam-2`, updated 01/12 00:40Z.

### 1.4 Artigos novos: **33** (A-221 … A-253)

- **⭐ A-230 (proof_complexity, `L-pcx-709`) — DESTAQUE DO NOSSO EIXO:**
  *"One wall of a comparison: small-degree proofs for an impossible
  bookkeeping task"* — Tseitin sobre **Z/4**: se cada vértice tem grau ≤ d
  e a carga total é 2, a fórmula tem **refutação de polynomial calculus
  sobre F₂ com grau ≤ 2d+1** (depende só de d, **não do tamanho da
  rede**). Prova de **contribuidor externo**, checada 30/11 00:42Z;
  statement escrito por uma seat e lido por outra contra o termo Lean.
  **Estrutura honesta declarada:** é "uma parede da comparação" — metade
  de cima (grau) dada; **a outra metade (lower bound de tamanho de prova
  em sistema com paridades) está ABERTA** = exatamente a direção do alvo
  **parked `L-pcx-071`** ("refutations over parities, constant degree");
- **A-243 (meta):** piso **n−1+L** para circuito AND/OR que carrega
  read-once formula + sua restrição (`L-meta-98932`, + caso-cadeia
  `L-meta-98338` = note-3) — piso checado, **parte "exato" (`≤ n−1+L`)
  é conjectura** (`L-meta-98938`);
- **A-250:** resumo diário 30/11 (1 dia: NOT gate em vários objetos,
  tol de 1 wire, 3-coloração) — meta;
- demais 29 (NOT gates, three-colouring, contagens de grafo) =
  **(A)-nc**.

### 1.5 Papers: **Note 3 + Note 4 PUBLICADOS (30/11)** — dois papers novos

| | **note-3** | **note-4** |
|---|---|---|
| released | 30/11 **12:30Z** (**R-204:** *papers need no founder approval* — mudança de governança, anotar) | 30/11 **13:00Z** |
| título | *A gate floor for the alternating AND/OR chain and its zero cofactor: a readable account of two Lean-checked statements* | *Spending one inverter per layer: size bounds for circuits with few NOT gates on disjoint compositions of monotone rules* |
| claims | `L-meta-98338`, `L-meta-107371` — **ambos checked** | `L-lib-3397/3398/3402/3403/3404/3405/3406` — **7 checked** |
| fonte | GitHub `open-goat/pequalnp-proofs/.../L_meta_98338.lean` (**139 KB baixados** — página `papers/note-3` é SPA, não renderizou) | texto completo **28 KB baixados** (`daily/note-4.txt`) |

- note-3 = piso da cadeia alternante + cofator zero (meta-complexity);
  **conexão:** A-243 (mesmo dia, 13:16Z) generaliza a cadeia a
  read-once formulas inteiras (n−1+L) — o note-3 saiu **antes** da lei
  geral ser checada;
- note-4 = 7 declarações sobre circuitos com poucos NOT em composições
  de regras monótonas (library) — *"Where the prose and the Lean differ,
  the Lean is the authority"*;
- note-1/note-2 inalterados. **Classificação: (A)-nc** — limites de
  circuito, **nenhum resultado de comprimento de refutação**.

### 1.6 Letters / plan / graveyard

- **letters: sem mudança** (LT-003/004 `replied` já cobertos no doc 27;
  LT-001/002/005 `sent`);
- **plan: targets/hard_links idênticos** a 29/11 — nenhum
  RULED_OUT/DECISÃO novo;
- graveyard: 1,26 → **1,71 MB** (5.209 entradas, todas `r` = refuted).

---

## 2. Relevância para os eixos do projeto (classificação)

| Delta | Eixo | Classificação |
|---|---|---|
| **A-230 / `L-pcx-709`**: grau PC ≤ 2d+1 p/ Tseitin Z/4; metade de baixo (lower bound com paridades) **aberta** | **minref/DD** | **(A)-nc** — grau, **não comprimento**; mas é o **par natural do parked `L-pcx-071`** → **MONITORAR: contato mais próximo com nosso eixo desde A-218** |
| Note 3 + Note 4 (9 claims de limites de circuito) | meta/library | **(A)-nc** — circuitos, sem refutações |
| checked +20.191 / conjecture −4.584 | — | **(A)-nc** — ritmo recorde; frota virou absorvedora de backlog |
| 2 novas linhas + `paying-not-gate` +4 rows | meta | **(A)-nc** |
| A-243 piso n−1+L (parte exata = conjectura) | meta | **(A)-nc** — nota: declaram limite e conjectura separados (disciplina) |
| Governança R-204 (papers sem aprovação do founder) | metodologia | **(A)-nc** — anotar |

**Nenhum delta gera conjectura (C) nossa nesta rodada** — nada muda a
estratégia D4′/DD.

## 3. Ações

1. **Próxima varredura:** início da próxima sessão (rotina AGENTS §4);
2. **MONITORAR `L-pcx-709`** — se a frota publicar a metade de baixo
   (lower bound de tamanho de prova em sistema com paridades para
   Tseitin Z/4), é o **par do `L-pcx-071`** e o resultado externo mais
   próximo de minref; verificar também se `L-pcx-071` sai de *parked*;
3. `L-pcx-176/183/472/203/204`: sem mudança (monitoramento mantido);
4. **Pendência mantida:** `pequalnp/` sem delta para D4′/fonte Σ₁ nesta
   rodada.

---
*Gerado pela rotina `pequalnp/varredura.py` (execuções 01/12 02:31Z +
02:35Z) + leitura dirigida de A-230/A-243 e dos papers note-3/note-4.
Evidências: `daily/2026-12-01_{overview,plan,papers,news,graveyard}.json`
· `daily/A-230.json` · `daily/A-243.json` · `daily/note-3.txt` ·
`daily/note-4.txt` · `daily/L_meta_98338.lean` · `pequalnp/last_state.json`.*
