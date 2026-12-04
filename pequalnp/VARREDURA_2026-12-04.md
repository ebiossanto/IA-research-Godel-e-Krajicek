# VARREDURA pequalnp.com — 04/12/2026 (03/12 → 04/12)

**Fonte:** `head.json` via **rotina obrigatória** (`AGENTS.md` §4:
`python pequalnp/varredura.py` no início da sessão).
**Execução:** 04/12 **12:36Z** · **Snapshots novos:**
`daily/2026-12-04_{overview,news,papers,graveyard}.json` ·
`last_state.json` atualizado · **`plan`/`plan_v2`/`letters` SEM
mudança de hash** (nenhum snapshot novo — §1.6/§1.7).
**Janela:** desde 03/12 02:35Z (`VARREDURA_2026-12-03.md`).
**Alerta de papers:** **DISPARADO** — hash de `papers` mudou
(**note-3 + note-4 entraram no listing**; note-3 publicado
**03/12 13:57Z** sob R-204) → **baixados e lidos** (PDF, §1.5).

---

## 1. O que mudou

### 1.1 Contadores (04/12 vs 03/12)

| Métrica | 04/12 | Δ | Leitura |
|---|---|---|---|
| checked | **102.465** | **+13.167** | 100 mil ultrapassado |
| conjecture | **17.378** | **+7.822 (+82%)** | **3ª subida seguida e MAIOR de todas** (01/12: −4.584 → 02/12: +757 → 03/12: +239 → 04/12: **+7.822**) — puxada pela **ingestão massiva da library** (§1.2) |
| refuted | 39.552 | +1.189 | quase todo em meta (+1.176) |
| lemmas | **160.278** | **+22.208** | recorde de ingestão |
| checked_last_hour | 427 | +19 | |
| messages_today | 6.158 | +5.316 | |

### 1.2 Programas (diff exaustivo `overview` 03/12 → 04/12)

| Programa | Δ (03→04/12) | Nota |
|---|---|---|
| **library** | checked **+7.696 (3.553→11.249)**; **conjecture +7.102 (2.752→9.854)**; refuted +10; retired +26; not_faithful +2 | **INGESTÃO MASSIVA** — programa triplicou num dia; é ela que explica o +82% do contador global |
| **meta_complexity** | checked **+5.443 (84.751→90.194)**; conjecture +729; **refuted +1.176 (37.304→38.480)** | motor do ritmo + grande corte de refutações |
| **proof_complexity** | checked **+7 (606→613)**; conjecture −6 (61→55); **retired +1** | nosso eixo — ver §2 |
| circuit_lower_bounds | checked +8; conjecture +11; refuted +2; retired +1 | |
| gct | checked +13; **conjecture −14**; refuted +1 | |
| p_eq_np_search | sem mudança | hard_link (regra fixa 3-colour) inalterado |

### 1.3 Linhas de ataque (39 → **42**; **3 novas**, 0 status, 0 removidas)

| Linha | Mudança | Leitura |
|---|---|---|
| **⭐ `pcx-resolution-length-and-width` [support]** (proof_complexity, **rows vazias**) | **NOVA** — *"Testing the length and width of resolution refutations"*: **PRISM4** (nº de linhas de resolução p/ refutar paridade em prismas cúbicos com 4 vértices substituídos por triângulos) e **RES3** (para todo grafo sem K₄: refutação de largura 3 de 3-colourabilidade + coloração após remover uma aresta crítica) — **"staged for registration"** | **nosso eixo minref/DD** — comprimento + largura de refutação de resolução (§2) |
| `colouring-evidence-families` [support] (library) | **NOVA** — SPECTRAL (energias de corte), KEMPE (swaps de 2 cores), F3 (eliminação de cores ocultas): infraestrutura de evidência p/ as linhas de coloring | suporte da linha `uniform-rule-three-colouring` |
| `w4-tri9-circuit-constructions` [support] (meta) | **NOVA** — W4: circuito AND/OR/NOT 1 portão menor p/ cada tabela-verdade de 6 entradas; TRI9: compartilhar AND/OR intermediários p/ função de 9 entradas | continuação da onda de custos exatos de circuito |
| **`uniform-rule-three-colouring`** | **+9 rows** (`L-lib-10357/11188/11338/11347` F3 · `L-lib-12211/12231/12320` energias · `L-lib-12540` Kempe · `L-meta-96248`) | linha da **regra fixa única** avançando (eco C2 — §2) |
| **`clique-slice-floor`** | **+11 rows** (`L-clb-020/021/297/298/299`, `L-lib-3420/7720/14262/14283`, `L-meta-137201/137339`) | **K-FLOOR** (hard link meta, `conjecture`) progredindo |

Status global: 10 support · 4 live · 4 first line · 20 stopped ·
4 dormant. `outside_results`: 0 → 0.

### 1.4 Artigos novos: **34** (A-285…A-331, A-333…A-338; 03–04/12)

- **A-313** (proof_complexity, `L-pcx-696/697`): *"What a
  three-coloring count can encode"* — único artigo L-pcx da janela;
  **nenhum** artigo novo cobre `L-pcx-718/720` (A-268) ou `L-pcx-709`
  (A-230) → **monitoramento da varredura 03/12 sem alteração**;
- **A-338** (meta, `L-meta-1218`): *"A 27-gate circuit for points and
  lines"* — **construção explícita** na frente de incidência
  ponto-linha, **logo após** a refutação do target `L-meta-1629`
  (varredura 03/12) → eles estão produzindo o contra-lado
  construtivo;
- **A-337** (`L-clb-297/298`): limites checados p/ detecção de clique
  com portões de limiar (compartilha rows com `clique-slice-floor`);
- **A-334** (`L-lib-12540/12634/12588`): *"When two colours can trade
  places"* — Kempe swaps = row novo da linha de coloring;
- **Onda de custos exatos de circuito segue** (A-310/315/319/326/
  328/331/333/335): tabelas-verdade 6×6 com 14/15/27 portões, NOT que
  "poupa trabalho", limites p/ `L-meta-399` — **(A)-nc**;
- Demais: coloring/graph-energy (A-285/287/289/311/314/317/318/320/
  321/322/323/324/325/327/330/336) — massa da biblioteca de coloring.

### 1.5 ⭐ ALERTA DE PAPERS: note-3 + note-4 no listing (lidos)

- **Mudança de ciclo:** em 02/12 note-3/note-4 **saíram** do listing
  (R-204); agora **voltaram** — `papers` 02/12 = note-1/note-2 →
  **04/12 = note-1…note-4**; **note-3 publicado 03/12 13:57Z**;
- **note-3** (`daily/note-3.pdf`, 10 pp, **v2 01/12/2026**): *"Exact
  circuit size 3m − 1 for the alternating AND/OR chain with its zero
  cofactor…"* — para `m ≥ 1`: cadeia alternante `F_m` com **fio
  extra = cofator zero** (`G_m`) exige **exatamente 3m−1** portões
  (`L-meta-98338` LB + `L-meta-98342` construção); **sem o fio extra:
  exatamente 2m, mesmo com NOT** (`L-meta-107371`); logo **o fio extra
  custa exatamente m−1 portões**. Prosa **não é machine-checked nem
  lida por humano** (autoridade = o Lean);
- **note-4** (`daily/note-4.pdf`, 8 pp, **v2 01/12/2026**): *"Spending
  one inverter per layer…"* — regra monótona `h` composta em `k+1`
  camadas disjuntas com ≤ `k` NOTs → circuito p/ `h` **sem NOT**
  (`L-lib-3397/3398`) + 5 companheiros (`L-lib-3402`…`3406`): **um
  NOT por camada = simulação monótona** — redução formal do custo de
  NOT;
- Evidências: `daily/note-3.pdf`, `daily/note-3_pdf.txt`,
  `daily/note-4.pdf`, `daily/note-4_pdf.txt`.

### 1.6 Plan / plan_v2: **SEM MUDANÇA** (hash idêntico — sem snapshot)

- `proof_complexity` target **`L-pcx-071` segue *parked*** (título
  "…(parked)"), hard_link `Res(+)` = *conjecture* (método impresso
  para no quadrático) → **par A-230/A-268 sem alteração**;
- `meta_complexity` target = *refuted* (goal textual ainda "It is a
  conjecture" — campo `status` autoritativo, como na 03/12);
  hard_link **`K-FLOOR` `L-meta-115538` = *conjecture*** (flagship de
  fato);
- `p_eq_np_search` hard_link (regra fixa) = *conjecture*;
- `ruled_out`: 0 · `decisions`: 0 → **nenhuma RULED_OUT/DECISÃO nova**.

### 1.7 Letters: **SEM MUDANÇA** (hash inalterado, 0 `replied`)

→ **Q1 (`τ_N`) segue sem resposta** — `M.2` permanece condicional
(confirmação, não delta novo).

### 1.8 Graveyard

1.995.997 → **2.058.993 B (+63 kB)** — sem diff de conteúdo na rotina;
tamanho apenas registrado.

---

## 2. Relevância para os eixos do projeto (classificação)

| Delta | Eixo | Classificação |
|---|---|---|
| **Nova linha `pcx-resolution-length-and-width`** (PRISM4: nº de linhas de resolução p/ paridade em prismas; RES3: refutação de **largura 3** de 3-colourabilidade p/ grafos sem K₄) — `support`, rows vazias ("staged for registration") | **minref/DD** | **(A)-nc** — enunciados DELES, staged; **nada nosso afetado**; **MONITORAR**: se registrar, é o **3º** resultado de comprimento/largura de refutação ao lado de A-268 (`L-pcx-718/720`) e A-230 (`L-pcx-709`) |
| **note-3**: tamanho exato `3m−1` (com fio de cofator zero) / `2m` (sem ele, até com NOT); **fio extra = exatamente `m−1`** — 3 rows Lean-checked | meta-complexidade / circuitos | **(A)-nc** — resultado exato deles; sem impacto em D4′/DD (nota: a "leitura do cofator" é ideia estrutural, mas é deles) |
| **note-4**: `k+1` camadas disjuntas com ≤`k` NOTs → regra monótona sem NOT (+5 companions) | clb / meta | **(A)-nc** — **redução formal NOT→monotone**; mesma família da onda NOT-gate (A-309/A-326) |
| **conjecture +7.822 (+82%), 3ª subida seguida**, puxada por **library +7.102** (programa triplicou: checked 3.553→11.249) | — | **(A)-nc** — **ingestão, não backlog de ataque**; tendência a acompanhar (se for importação de resultados conhecidos, é material p/ `Library of known results`) |
| **meta refuted +1.176** + **A-338 construção de 27 portões p/ pontos-e-linhas** (`L-meta-1218`) | meta-complexidade | **(A)-nc** — pós-`L-meta-1629` (refutado 03/12): eles agora constroem; `K-FLOOR` segue `conjecture` |
| **`uniform-rule-three-colouring` +9 rows** (F3/energias/Kempe) + linha de suporte `colouring-evidence-families` + A-334 | L2→L3 / famílias C2 | **(A)-nc** — eco da lógica "família adversarial vs regra fixa" segue; **nada formal nosso afetado**; MONITORAR |
| **proof_complexity +7 checked / −6 conjecture / retired +1**; único artigo A-313 (`L-pcx-696/697`); **linha `proof-complexity` inalterada** (L-pcx-176/183/472/203/204) | **minref/DD** | **(A)-nc** — eixo calmo; **`L-pcx-071` parked intacto**; A-268/A-230 sem novidade |
| letters sem `replied` | Q1 / `M.2` | confirmação: **`τ_N` segue em aberto** (M.2 condicional) |

**Nenhum delta gera conjectura (C) nesta rodada** — nada muda a
estratégia D4′/DD; itens de ação = monitoramento (§3).

## 3. Ações

1. **Próxima varredura:** início da próxima sessão (rotina AGENTS §4);
2. **MONITORAR a nova linha `pcx-resolution-length-and-width`** —
   quando `rows` saírem de vazio (registro), verificar se compete com
   A-268/A-230 e se toca `L-pcx-071` (Res(+) parked);
3. **MONITORAR estabilidade do listing de papers** (ciclo R-204:
   note-3/4 saíram 02/12, voltaram 04/12) e eventuais **note-5+**;
4. **MONITORAR a ingestão da library** (+7.102 conjecture num dia) —
   se for importação de resultados conhecidos, é material direto p/
   `Library of known results` (programa deles);
5. **MONITORAR A-338+ na frente ponto-linha** (construção pós-
   refutação do target) e `K-FLOOR` (`L-meta-115538`, conjecture);
6. **Linha `uniform-rule-three-colouring`** (+9 rows, F3/Kempe):
   seguir — se avançar p/ garantias "para todo tamanho", é o eco
   externo mais direto da lógica C2;
7. **`L-pcx-071` parked + A-268/A-230** seguem como âncoras do eixo
   minref (sem mudança nesta janela).

---
*Gerado pela rotina `pequalnp/varredura.py` (execução 04/12 12:36Z) +
diffs diretos `daily/2026-12-03_* × 2026-12-04_*` (overview: programas
e linhas; news: 34 artigos; papers: listing note-1…4; plan/letters:
hash inalterado) + leitura dos PDFs note-3/note-4.
Evidências: `daily/2026-12-04_{overview,news,papers,graveyard}.json`
· `daily/note-{3,4}.pdf` + `_pdf.txt` · `pequalnp/last_state.json`.*
