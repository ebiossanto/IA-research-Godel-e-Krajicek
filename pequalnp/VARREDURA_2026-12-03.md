# VARREDURA pequalnp.com — 03/12/2026 (02/12 → 03/12)

**Fonte:** `head.json` via **rotina obrigatória** (`AGENTS.md` §4:
`python pequalnp/varredura.py` no início da sessão).
**Execução:** 03/12 **02:35Z** · **Snapshots novos:**
`daily/2026-12-03_{overview,plan,papers,news,graveyard}.json` ·
`last_state.json` atualizado.
**Janela:** desde 02/12 03:57Z (`VARREDURA_2026-12-02.md`).
**Alerta de papers:** **nenhum** (hash inalterado — note-3/note-4
continuam fora do listing; ver §5).

---

## 1. O que mudou

### 1.1 Contadores (03/12 vs 02/12)

| Métrica | 03/12 | Δ | Leitura |
|---|---|---|---|
| checked | **89.298** | **+6.896** | ritmo normaliza após 2º recorde (+22.609) |
| conjecture | **9.556** | **+239** | **2ª subida seguida** (02/12: +757) — backlog voltando a crescer |
| refuted | 38.363 | +140 | queda forte de refutações vs +5.358 |
| lemmas | 138.070 | +7.339 | |
| checked_last_hour | 408 | +35 | |
| messages_today | 842 | +464 | |

### 1.2 Programas (diff exaustivo `overview` 02/12 → 03/12)

| Programa | Δ (02→03/12) | Nota |
|---|---|---|
| **meta_complexity** | checked **+6.602**; conjecture +372; refuted +78; retired +13 | motor do ritmo · **target REFUTADO (§1.5)** |
| **proof_complexity** | checked **+53 (553→606)**; conjecture **−47 (108→61)**; **retired +13** | **nosso eixo — ver §2** |
| library | checked +232; conjecture −117; refuted +61; **retired +27**; surplus +4 | |
| circuit_lower_bounds | checked +8; **conjecture +32**; refuted +1; retired +7 | |
| gct | checked +1; conjecture −1 | |
| p_eq_np_search | sem mudança nos counts | hard_link (regra fixa 3-colour) inalterado |

### 1.3 Linhas de ataque (39 → 39; 0 novas, 0 status, 0 removidas)

| Linha | Rows adicionados | Leitura |
|---|---|---|
| **`uniform-rule-three-colouring`** | **+9** (`L-lib-7483/7484/7485/7508/7515/7517/7518/7519/7522`) | linha da **regra fixa única** p/ 3-colourabilidade avançando (eco da lógica C2 — famílias vs regra fixa; §2) |
| **`clique-slice-floor`** | **+5** (`L-clb-235/241/244`, `L-lib-7503/7516`) | linha do **K-FLOOR** (hard link meta) progredindo |

`outside_results`: 0 → 0 · `attack_source` commit novo, conteúdo idêntico.

### 1.4 Artigos novos: **10** (A-278…A-284, A-305…A-309; 02–03/12)

- **⭐ A-305 + A-306 (linha uniform-rule / coloring):**
  - **A-305** (library): *uma lista de 254 regras disse "sim" num grafo
    de 9 pontos; outra de 54 regras disse "não" num de 8* — Lean
    checou o que cada resposta **garante em todo tamanho positivo**;
  - **A-306** (meta): *um teste livre de ordem reconhece
    3-colourabilidade até 6 vértices; toda lista do mesmo idioma
    FALHA em algum ponto até 7* — **padrão "regra fixa morre na
    fronteira"** exatamente como o hard_link `p_eq_np_search`;
- **A-309** (clb): *redução checada: circuito p/ clique com ≤T NOT
  gera circuito AND/OR em menos vértices com ≤T+3 portões* —
  redução de tamanho de instância = **(A)-nc**;
- **Onda de NOT-gate / tabelas de lookup exatas** (A-278/279/281/283/
  307/284): mínimos exatos 6×6/5×5/8-vértices com e sem 1 NOT
  (ex.: 14→13, 11→7 portões) — **(A)-nc**;
- **A-282** (library): duas regras checadas p/ agrupar estados cíclicos
  — **(A)-nc**.

### 1.5 ⭐ Target do `meta_complexity`: `L-meta-1629` **conjecture → REFUTADO**

- **Alvo:** *"Em plano de ordem q, circuitos AND/OR de 2 entradas que
  decidem incidência ponto-linha precisam de mais portões que um
  múltiplo fixo do número de pontos, em planos grandes"* — era o
  **target principal** do programa meta;
- **Status 02/12:** `conjecture` → **03/12:** `refuted`;
- **Hard link `K-FLOOR` (`L-meta-115538`) segue `conjecture`** — com
  o target morto, vira o **flagship de fato** do programa;
- **Meta do goal no `plan.json` ainda diz "It is a conjecture"** —
  campo `goal` desatualizado; **`status` é o autoritativo**;
- Classificação: **(A)-nc** (refutação deles, sem detalhe de causa no
  feed — monitorar se aparece artigo/corpo explicando o contraexemplo).

### 1.6 Plan (demais campos)

- `kills`: today 0 → 0 · median_life 6 → 6 min;
- **`proof_complexity` target/hard_link INALTERADOS** → alvo
  **`L-pcx-071` segue *parked*** (nenhuma mudança no par A-230/A-268);
- `p_eq_np_search` hard_link (regra fixa) inalterado;
- `meta_complexity` hard_link `K-FLOOR` inalterado (conjecture).

### 1.7 Papers / letters / graveyard

- **papers: SEM MUDANÇA** (sem alerta no run; hash igual ao de 02/12 =
  note-1/note-2 apenas) — note-3/note-4 seguem fora do listing
  (monitoramento R-204 iniciado em 02/12 continua);
- **letters: sem mudança** (0→0; nenhum `replied` novo);
- graveyard: 1,99 → 2,00 MB.

---

## 2. Relevância para os eixos do projeto (classificação)

| Delta | Eixo | Classificação |
|---|---|---|
| **proof_complexity +53 checked (553→606) / −47 conjecture / retired +13**; `L-pcx-071` parked inalterado | **minref/DD** | **(A)-nc** — conversão ativa de conjectures; `retired +13` sem IDs no feed → **monitorar se `L-pcx-718/720` (A-268) ou `L-pcx-709` (A-230) foram afetados** |
| **`L-meta-1629` refutado** (incidência ponto-linha × LB de circuitos) | meta-complexidade | **(A)-nc** — flagship deles morto; deslocamento para `K-FLOOR`; monitorar causa |
| **`uniform-rule-three-colouring` +9 rows + A-305/A-306** (regra fixa morre em 7 vértices; garantias em todo tamanho) | **L2→L3 / famílias C2** | **(A)-nc** — eco exato da lógica "família adversarial vs regra fixa" (C2/N2); **nada formal nosso afetado**; MONITORAR a linha |
| A-309 redução clique (T NOT → T+3 AND/OR, menos vértices) | clb | **(A)-nc** |
| Onda NOT-gate (6 artigos de mínimos exatos) | meta/clb | **(A)-nc** |
| conjecture **+239** (2ª subida seguida) vs checked +6.896 | — | **(A)-nc** — tendência nas próximas varreduras |

**Nenhum delta gera conjectura (C) nesta rodada** — nada muda a
estratégia D4′/DD; itens de ação = monitoramento (§3).

## 3. Ações

1. **Próxima varredura:** início da próxima sessão (rotina AGENTS §4);
2. **MONITORAR `proof_complexity` `retired +13`** — checar se
   `L-pcx-718`/`L-pcx-720` (A-268) ou `L-pcx-709` (A-230) saíram de
   circulação; `L-pcx-071` parked segue como âncora;
3. **MONITORAR causa da refutação de `L-meta-1629`** (artigo/corpo
   explicando o contraexemplo) e a virada de `K-FLOOR` para flagship;
4. **Linha `uniform-rule-three-colouring`** (+9 rows, A-305/A-306):
   se avançarem para garantias formais "para todo tamanho" é o eco
   externo mais direto da lógica C2 — seguir;
5. **Papers:** checar na próxima varredura se note-3/note-4 voltam
   (R-204) — local preservado.

---
*Gerado pela rotina `pequalnp/varredura.py` (execução 03/12 02:35Z) +
diffs diretos `daily/2026-12-02_* × 2026-12-03_*` (plan: target;
overview: attack/counts; news: letters + deks dos 10 artigos).
Evidências: `daily/2026-12-03_{overview,plan,papers,news,graveyard}.json`
· `pequalnp/last_state.json`.*
