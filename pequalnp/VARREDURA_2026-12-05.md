# VARREDURA pequalnp.com — 05/12/2026 (04/12 → 05/12)

**Fonte:** `head.json` via **rotina obrigatória** (`AGENTS.md` §4:
`python pequalnp/varredura.py` no início da sessão).
**Execução:** 05/12 **17:28Z** · **Snapshots novos:**
`daily/2026-12-05_{overview,papers,news,graveyard}.json` ·
`last_state.json` atualizado · **`plan`/`plan_v2`/`letters` SEM
mudança de hash** (nenhum snapshot novo — §1.6/§1.7).
**Janela:** desde 04/12 12:36Z (`VARREDURA_2026-12-04.md`).
**Alerta de papers:** **DISPARADO — falso positivo útil**: nenhuma
publicação nova; o hash mudou porque o **note-1 trocou de org**
(`brilliant-hq/pequalnp-proofs` → **`open-goat/pequalnp-proofs`**,
§1.5).

---

## 1. O que mudou

### 1.1 Contadores (05/12 vs 04/12)

| Métrica | 05/12 | Δ | Leitura |
|---|---|---|---|
| checked | **136.074** | **+33.609** | **RECORDE absoluto** (supera +22.609 de 02/12); 100→136 mil em 2 dias |
| conjecture | **19.032** | +1.654 | 4ª subida seguida, mas **library −4.848 absorveu** a ingestão de ontem |
| refuted | 39.720 | +168 | calmo |
| lemmas | **195.750** | **+35.472** | recorde de ingestão (2º dia seguido) |
| checked_last_hour | **3.433** | **+3.006** | **RECORDE** de taxa |
| messages_today | 1.976 | −4.182 | |

### 1.2 Programas (diff exaustivo `overview` 04/12 → 05/12)

| Programa | Δ | Nota |
|---|---|---|
| **meta_complexity** | checked **+25.610 (90.194→115.804)**; **conjecture +6.449**; refuted +110; surplus +22 | motor do recorde |
| **library** | checked +7.882 (11.249→19.131); **conjecture −4.848 (9.854→5.006)**; **not_faithful −23**; refuted +58; retired +6 | **absorção da ingestão de 04/12** — backlog da library caindo |
| **circuit_lower_bounds** | checked **+112 (143→255)**; conjecture +54; retired +9 | frente NOT-gate/clone ativa (§1.4) |
| **proof_complexity** | checked +2 (613→615); conjecture −2 | nosso eixo calmo — mas **artigos de comprimento** (§1.4) |
| gct | checked +3; conjecture +1; retired +4 | |

### 1.3 Linhas de ataque (42 → **44**; 2 novas, **2 status**, 0 removidas)

| Linha | Mudança | Leitura |
|---|---|---|
| **⭐ `clique-few-not-gates` [first line]** (clb, 9 rows) | **NOVA** — clique contra circuitos com poucos NOTs: `L-clb-393/394` (**conjectures**) dizem que p/ `N=q^d` vértices, circuitos com ~`(2−3/d)·log2 N` NOTs precisam de **mais que qualquer potência fixa** de `N` portões; checado: `L-clb-241` (remoção de NOT por metade de cadeia), `L-clb-246` (LB de clique c/ T NOTs via packing), `L-meta-115547`, `L-lib-3476` | **eco direto do K-FLOOR** (hard link `L-meta-115538`) — ver §2 |
| **`certificate-link` [support]** (library, 2 rows) | **NOVA** — certificado de solver **replayado pelo checker**: "fórmula sem solução ⇒ afirmação sobre circuitos" (`L-lib-24453/24454`); limitação declarada: o menor certificado real **excede o limite de arquivo** | ponte certificado→LB de circuito; eco do nosso `gk_drat_extraction` |
| **`clique-slice-floor` first line → support** | why novo: em 04/12 mostraram **no paper** que num slice um NOT é trocado por passo de contagem; **"o floor é a própria questão em outra forma"** — fica como *target* e o trabalho migrou p/ `clique-few-not-gates` | **`K-FLOOR` `L-meta-115538` segue `conjecture`** |
| `w4-tri9-circuit-constructions` support → **stopped** | +2 rows antes de parar | frente de tabelas-verdade encerrada |
| **`uniform-rule-three-colouring`** | **+6 rows** (`L-lib-24247/24248/24451/24460/24464/24471`) + **why novo**: **auditoria deles** mostrou que a lista de "métodos refutados" só refutava **refutações**; agora testam **deciders**; a 1ª regra de troca foi **morta por grafo de 8 vértices achado pelos próprios scripts**; "regra exata em todo tamanho" = **conjecture** | **eco C2** (regra fixa morre na fronteira) — §2 |
| `colouring-evidence-families` | +1 (`L-lib-24452`) | |
| `pcx-resolution-length-and-width` | **inalterada** (rows ainda vazias = staged) | §3 ação 6 |

Status global: 11 support · 4 live · 4 first line · 21 stopped ·
4 dormant.

### 1.4 Artigos novos: **31** (A-332…A-366; 04/12 13:29 → 05/12 16:35)

- **⭐ A-354 (proof_complexity + meta)** *"Five pigeons, four holes:
  how long must the proof be?"* — **comprimento de refutações** da
  fórmula unary-PH em **4 sistemas**; em um deles a menor refutação
  está **caixada entre 101 e 109 linhas** (`L-pcx-722/724/726/727` +
  `L-meta-9693`). Juntamente com o `why` da linha `proof-complexity`
  (**`L-pcx-472` ≥ 93 / `L-pcx-183` ≤ 157** linhas em Res(⊕)) → **2
  brackets de comprimento vivos = eixo minref**;
- **⭐ A-357** *"Counting to four with bits that only count to two"*
  (`L-pcx-709` = **row do A-230**) — refutações de **baixo grau** sobre
  F₂ (álgebra {0,1}) para Tseitin mod 4, **qualquer tamanho de grafo**
  = a **parede da comparação** (grau × tamanho) avançando — par natural
  do parked `L-pcx-071`;
- **A-356** (`L-pcx-707/708`): testemunha de "não" ≤ **10 vértices**
  (ótimo: 9 não serve) em grafos com dois quase-cortes · **A-366**
  (`L-pcx-702`): blow-ups do 8-cycle² — 6 vértices coloríveis, 7 não;
- **⭐ A-363** (`L-clb-393/394/246`): clique com ~`(2−3/d)log2 N` NOTs
  exige **mais que qualquer polinômio fixo** de `N` — artigo da nova
  linha (§1.3); **A-347** (`L-meta-115547`): NOT→monotone com menos
  vértices (mesma família de note-4/A-309); **A-349** (`L-clb-252`):
  passo de contagem p/ junção — "a própria junção ainda não foi
  checada";
- **Onda coloring** (A-340/341/342/343/344/345/346/350/351/352/353/
  361/364): swaps de Kempe, **sistema de refutação com simetria de
  cores checado sound** (A-350), colorações = alturas inteiras (A-353),
  Petersen-parity-lift de 353 vértices (A-340) — massa da frente
  `uniform-rule`;
- Onda NOT-gate/truth-tables continua (A-303/304/308/339: 18 portões,
  "um único NOT corta o custo de ler uma tabela"); **A-358**: meta
  passa de **98.000 rows checadas**; A-365 = gct (`L-gct-343`).

### 1.5 Papers: alerta = **rename de org, sem paper novo**

- Listing **inalterado em conteúdo**: note-1…note-4 (note-3 segue o
  mais recente, publicado 03/12);
- Única diff: URL do note-1 **`brilliant-hq/pequalnp-proofs` →
  `open-goat/pequalnp-proofs`** (GitHub redireciona);
- **Nossos artefatos**: só `pequalnp/papers.json` (mapa de referência)
  ainda cita `brilliant-hq` — atualização **opcional** (§3 ação 5);
  snapshots `daily/` preservam o histórico como evidência.

### 1.6 Plan / plan_v2: **SEM MUDANÇA** (hash idêntico)

- `proof_complexity` target **`L-pcx-071` segue *parked***, hard_link
  `Res(+)` *conjecture* → **par A-230/A-268 sem alteração formal**
  (A-357 = avanço de conteúdo na row do A-230);
- `meta_complexity` target *refuted*, **`K-FLOOR` `L-meta-115538` =
  *conjecture*** (agora ecoado pela nova linha `clique-few-not-gates`);
- `p_eq_np_search` hard_link (regra fixa) = *conjecture*;
- `ruled_out`: 0 · `decisions`: 0.

### 1.7 Letters: **SEM MUDANÇA** (sem snapshot; 0 `replied`)

→ **Q1 (`τ_N`) segue sem resposta** — `M.2` permanece condicional.

### 1.8 Graveyard

2.058.993 → **2.067.663 B (+9 kB)**.

---

## 2. Relevância para os eixos do projeto (classificação)

| Delta | Eixo | Classificação |
|---|---|---|
| **A-354**: bracket **[101,109]** da menor refutação de unary-PH em 1 sistema + **`L-pcx-472` ≥93 / `L-pcx-183` ≤157** em Res(⊕) | **minref/DD** | **(A)-nc** — **2 brackets de COMPRIMENTO de refutação** (o resultado mais próximo de minref desta janela); MONITORAR os 4 rows `L-pcx-722/724/726/727` |
| **A-357** (`L-pcx-709`, row do A-230): grau baixo F₂ p/ Tseitin mod 4 em **tamanho arbitrário** | **minref/DD** | **(A)-nc** — avanço da **parede da comparação** (grau ≠ tamanho); par do parked `L-pcx-071`; MONITORAR |
| **Nova linha `clique-few-not-gates`** + A-363: clique c/ ~(2−3/d)log2 NOTs > qualquer potência de N (`L-clb-393/394` = **conjectures**) + `clique-slice-floor` → support (K-FLOOR "é a questão em outra forma") | meta-complexidade / **K-FLOOR** | **(A)-nc** — **eco direto do nosso hard link `L-meta-115538`** (segue `conjecture`): eles estão atacando o piso pela via NOT-gate; MONITORAR se `L-clb-393/394` viram checked |
| **`uniform-rule` +6 rows** + **auditoria deles**: refutados ≠ deciders; regra de troca morta em 8 vértices; regra exata = conjecture | L2→L3 / famílias C2 | **(A)-nc** — **eco C2** mais explícito até agora (eles descobriram a mesma armadilha "método refutado não refuta deciders"); nada nosso afetado; MONITORAR |
| **`certificate-link`**: certificado replayado p/ LB de circuito (limitado por tamanho de arquivo) | meta / certificados | **(A)-nc** — paralelo ao nosso `gk_drat_extraction`; sem impacto formal |
| **A-347/A-349/A-363**: reduções NOT→monotone e contagem p/ clique | clb | **(A)-nc** — continuação da família note-4/A-309 |
| **proof_complexity +2 checked / −2 conjecture**; linha `proof-complexity` inalterada; **`pcx-resolution-length-and-width` staged (rows vazias)** | **minref/DD** | **(A)-nc** — eixo formal calmo; `L-pcx-071` parked intacto |
| papers: rename `brilliant-hq`→`open-goat`, sem paper novo | — | **(A)-nc** — só `pequalnp/papers.json` desatualizado (opcional) |
| letters sem `replied` | Q1 / `M.2` | **`τ_N` segue em aberto** (M.2 condicional) |

**Nenhum delta gera conjectura (C) nesta rodada** — nada muda a
estratégia D4′/DD; itens de ação = monitoramento (§3).

## 3. Ações

1. **Próxima varredura:** início da próxima sessão (rotina AGENTS §4);
2. **MONITORAR `clique-few-not-gates`** — `L-clb-393/394` (conjectures
   do piso c/ poucos NOTs) são o **eco K-FLOOR** mais direto; se
   virarem `checked`, avaliar impacto em `L-meta-115538`;
3. **MONITORAR os brackets de comprimento**: A-354 (`L-pcx-722/724/
   726/727`, [101,109]) e a linha `proof-complexity` (`L-pcx-472`
   ≥93 / `L-pcx-183` ≤157) — se estreitarem, é material p/ eixo
   minref; **A-357** (`L-pcx-709`) = parede grau×tamanho;
4. **MONITORAR `uniform-rule-three-colouring`** — auditoria deles
   (deciders vs refutações) + regra morta em 8 vértices = eco C2;
5. **Opcional:** atualizar `pequalnp/papers.json` (referência) para
   `open-goat/pequalnp-proofs` (redirect garante; snapshots mantidos);
6. **`pcx-resolution-length-and-width`**: registrar rows quando sair
   de staged (3º resultado de comprimento/largura junto de A-268/A-230);
7. **Letters/Q1**: seguir aguardando resposta de Krajíček (`τ_N`).

---
*Gerado pela rotina `pequalnp/varredura.py` (execução 05/12 17:28Z) +
diffs diretos `daily/2026-12-04_* × 2026-12-05_*` (overview: programas
e linhas; news: 31 artigos + deks; papers: rename de org;
plan/letters: hash inalterado).
Evidências: `daily/2026-12-05_{overview,papers,news,graveyard}.json`
· `pequalnp/last_state.json`.*
