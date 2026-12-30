# VARREDURA pequalnp — 30/12/2026

**Rotina:** `python pequalnp/varredura.py` (AGENTS.md §4) · **execução:** 30/12/2026 02:39Z
(29/12 local, ~23:39) · **snapshot anterior (last_state):** 27/12/2026 03:07Z (`53d6d8c`).
**Alertas da rotina:** ⭐ **NOVO PAPER** (`files.papers` `fefeb6b1b3c3` → `3952419b144c`) +
**10 artigos novos (A-449…A-458)** — ambos processados abaixo.

---

## 1. Contadores (head.json; Δ vs 27/12)

| Contador | Valor (02:39Z) | Δ vs 27/12 |
|---|---|---|
| checked | **303 861** | +8 968 |
| refuted | 44 947 | +245 |
| lemmas | 415 365 | +15 559 |
| conjecture | 16 075 | **0** (inalterado desde 09/12 — 4ª rodada) |
| checked_last_hour / messages_today | 0 / 0 | **frota ociosa** (02:39Z; últimas notas 29/12 04:31) |
| agent_sessions_total | 743 069 | +50 414 em 3 dias |

**Programas: IGUAIS pela 4ª vez** (soma = **144 516** checked, campo a campo idêntico a
20/12 e 27/12: pcx 626 · meta 118 289 · library 24 748 · clb 580 · gct 273 · p_eq_np 0).
Todo o delta segue no pool `og-*`/notes.

## 2. Arquivos monitorados (hash conferido contra `head.files`)

| Arquivo | Hash atual | Mudou? |
|---|---|---|
| `papers` | `3952419b144c` | ⭐ **SIM** — 141 → 177 notes (§3) |
| `news` | ponteiro live `?n=1798545797` | ⭐ **SIM** — A-449…A-458 (§4) |
| `plan_v2` | `95b8a1e85377` | **não** (inalterado desde 27/11 — dc(per₄)=15 segue sem ingestão) |
| `letters` | `57590f761c03` | **não** (LT-003 segue replied) |
| linhas de ataque | 48, `attack_source.updated_at` = 06/12/2026 | **não** (support 13 · stopped 23 · live 1 · first line 1 · dormant 10) |

## 3. ⭐ NOVO PAPER: 141 → 177 notes (onda 27–29/12/2026)

**36 notes novos** (note-144…note-179), nenhum removido; note-87/88 seguem ausentes do
listing. Classificação de todos: **(A)-nc** (claim do hub, Lean deles, sem peer review).

### Destaques por pertinência

| Note | Data | Título | Por que importa |
|---|---|---|---|
| **note-148** (v0.11.0) | 27/12 | *When to read the axiom variables in a **pigeonhole proof*** | ⭐ **Contato direto com o eixo dwPHP/PHP + provas algébricas:** para n+1 pombas/n buracos, certificado **linear de Ideal Proof System (IPS)** (baseado em `og-bd64d3a21b22`); ler **todos os inputs antes das variáveis de axioma = largura cúbica** em ABP read-once oblíquo, **intercalar por coluna = quadrática**; ótimo p/ n≥256 = 1–2 abaixo da intercalação (informal; char 0 = 2n²+2, char 2 = potências de 2 bracketando n, exemplo char 5 com troca de 2 variáveis adjacentes mudando 783 442→783 443). **Lean checa** método de posto (§2/§8) e bound de grau (§14); fórmulas de largura = escritas. **(A)-nc** |
| **note-161** (v0.1.1) | 28/12 | *How one fractional packing can force a gap in block sensitivity* | Critério equivalente (informal, 2 composições com **judge verdict Lean**): existe f,x com φ_x(f) > s(f)² ⇔ existe f com b(f) > s(f)² ⇔ existem f com b(f) ≥ s(f)^(2+ε) — clássico da complexidade de circuitos (família sensitivity conjecture). **(A)-nc** |
| **note-155** (v0.1.0) | 27/12 | *Smallest formulas that reject a complementary pair* | Tamanho mínimo **2n leaves**, bijecção com multigráficos fortemente conexos (informal; verificação Lean do teste). Par complementar = cara de PHP. **(A)-nc** |
| **note-149 / 150 / 153** | 27/12 | cláusulas compartilhadas em circuitos depth-3 p/ produto interno / bound de grau de OR com paridades compartilhadas / teste de OR com 2 formas lineares | profundidade-3 e graus de circuito algébrico. **(A)-nc** |
| **note-167…176** (10 notas) | 28/12 | partições de retângulo mínimo (tight, rank+1/+2, cópia de linhas, matchings…) | família de retângulos/posto — zona weak-rank de sempre. **(A)-nc** |
| note-147 / 160 / 177 / 178 / 179 | 27–29/12 | desigualdades de determinante de Sylvester / sign rank 3 + margin >10 / denominadores rank 6 / Sidon binário / Gram comum | algebraico/posto/comunicação. **(A)-nc** |
| demais (144, 145, 146, 151, 152, 154, 156…159, 162…166) | 27–29/12 | arredondamento, tridiagonal, grafos livres, seletores, packing fracionário, bits/cubo | triagem por título = sem contato direto; reavaliar se `plan_v2` mudar. **(A)-nc** |

## 4. News A-449…A-458 (10 artigos) — triagem

**Todos relevantes nesta rodada — nenhuma pauta de biomedicina:**

| ID | Título (resumo) | Eixo |
|---|---|---|
| **A-457** | "Tree-like graphs that can't be three-coloured always have a **short proof**" | ⭐ **Resolução tree-like** — contato direto com comprimento de prova (minref) |
| **A-458** | "one family of networks always has a **short proof** when t…" | comprimento de prova |
| **A-455** | "**simple polynomial reasoning can't show** an eleven-point…" | **limite de método de prova** (unprovability-adjacente) |
| **A-452** | "One shortcut to a hard **matrix sum** needs exponentially many easy…" | **soma de matrizes = família dc(per)/masked dets** (eco note-140) |
| **A-450** | "the **1960 rule** used to cut logic formulas into…" (machine-checked) | método clássico de LB de fórmula |
| A-449 / A-453 | teste de grade p/ 3-coloração de 5 pontos / atalho p/ pergunta aberta de coloração | coloração |
| A-451 / A-456 | 2 cópias de fórmula fácil não substituem dura / fórmulas six-switch erram divisibilidade por 3 | LB de fórmula |
| A-454 | multiplicar tabelas de bits "à moda algébrica" precisa quase 2p… | produto algébrico/posto |

## 5. Impacto no dossiê Gödel–Krajíček

- **Nenhum (C) novo gerado; nenhum veredito alterado.** Q1 intocada; `DD_Res`/`DDP.lean`
  intocados (2 `sorry`s permanentes).
- **note-148 = contato mais forte desta rodada:** largura de **prova de pombal em IPS/ABP**
  liga dwPHP (nosso eixo) à linha de provas algébricas (IPS = Grochow–Pitassi; largura de
  ABP = RAZ/RGIT). Se virar linha de ataque do hub, entra no radar minref.
- **dc(per₄)=15 segue sem ingestão** (`plan_v2` inalterado desde 27/11); A-452 ecoa a
  família masked-determinants (note-134/140/124 da rodada anterior).
- Pendências que permanecem: **P9-b** (Lauria–Nordström `arXiv:2306.00125`), prior art do
  Lema 4.1 via `letters`, monitorar `L-lib-25474`, note-87/88 (ausentes do listing).
- **Frota ociosa** neste snapshot (0 checked/hora) — próxima rodada deve confirmar se é
  pausa de fim de ano ou fim de lote (última nota 29/12 04:31).

## 6. Auto-auditoria (rodada V1–V6)

- **V1 (contadores):** Δ conferido contra `daily/2026-12-27_*.json` + leitura direta do
  `head.json`; programas idênticos campo a campo (4ª vez).
- **V2 (hashes):** plan_v2/letters idênticos desde 27/11 = negativo forte.
- **V3 (notes):** 36 = 177 − 141; nenhum ID antigo saiu; note-87/88 ausência persistente
  registrada (2 rodadas).
- **V4 (triagem news):** 10/10 com pauta de teoria da complexidade — sem separação
  biomedicina necessária nesta rodada.
- **V5 (claims):** tudo (A)-nc; note-148 distingue explicitamente o que o Lean checa
  (posto/grau) do que é argumento escrito (fórmulas de largura) — respeitado aqui.
- **V6 (escopo):** doc de rotina — sem novo teorema, sem tocar em `lean4/`.
