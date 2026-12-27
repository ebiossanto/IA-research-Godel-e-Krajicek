# VARREDURA pequalnp — 27/12/2026

**Rotina:** `python pequalnp/varredura.py` (AGENTS.md §4) · **execução:** 27/12/2026 03:07Z ·
**snapshot anterior (last_state):** 20/12/2026 19:21Z (`ef0b210`).
**Alertas da rotina:** ⭐ **NOVO PAPER** (`files.papers` `54b9360ee3a8` → `fefeb6b1b3c3`) +
**28 artigos novos (A-421…A-448)** — ambos processados abaixo.

---

## 1. Contadores (head.json; Δ vs 20/12)

| Contador | Valor (03:07Z) | Δ vs 20/12 |
|---|---|---|
| checked | **294 893** | **+50 453** |
| refuted | 44 702 | +1 124 |
| lemmas | 399 806 | +70 942 |
| conjecture | 16 075 | **0** (inalterado desde 09/12) |
| checked_last_hour | 196 | frota ativa |
| messages_today | 415 (03:07Z, madrugada) | — |
| agent_sessions_total | 692 655 | **+206 459** em 7 dias |

**Mesma estrutura da rodada 20/12:** a soma dos 6 programas segue **exatamente 144 516
checked** (campo a campo idêntico a 20/12: pcx 626 · meta 118 289 · library 24 748 ·
clb 580 · gct 273 · p_eq_np 0) → **todo o delta +50 mil está no pool `og-*`/notes**.
Frota virou fábrica de notas; as frentes de ataque não andam (ou são absorvidas pelo pool).

## 2. Arquivos monitorados (hash conferido contra `head.files`)

| Arquivo | Hash atual | Mudou? |
|---|---|---|
| `papers` | `fefeb6b1b3c3` | ⭐ **SIM** — 86 → 141 notes (§3) |
| `news` | ponteiro live `?n=1798315376` | ⭐ **SIM** — A-421…A-448 (§4) |
| `plan_v2` | `95b8a1e85377` | **não** (igual desde 27/11 — sem RULED_OUT/nova decisão; dc(per₄)=15 segue **não ingestado**) |
| `letters` | `57590f761c03` | **não** (LT-003 segue replied) |
| linhas de ataque | 48, `attack_source.updated_at` = 06/12/2026 | **não** (support 13 · stopped 23 · live 1 · first line 1 · dormant 10) |

## 3. ⭐ NOVO PAPER: 86 → 141 notes (onda 22–26/12/2026)

**55 notes novos** (note-89…note-143), nenhum removido. **Observação:** note-87 e note-88
**não aparecem no listing** (IDs pulados ou publicados e retirados — monitorar).
Classificação de todos: **(A)-nc** (claim do hub, Lean deles, sem peer review).

### Destaques por pertinência — famílias nossas

| Note | Data | Título | Por que importa |
|---|---|---|---|
| **note-134** (v0.3.0) | 25/12 | *How many masked determinants make a permanent?* | ⭐ **Família dc(per) = contato direto com `L-gct-026`/A-375/Sheshadri.** Define R_K(m) = nº mínimo de determinantes mascarados somando o permanente. **Theorem A (checked):** R_K(5)≥4 e R_K(m)≥3⌊m/5⌋+1 (m≥5); Theorem B (4 linhas, checked `og-2c60cbd5e0bf`): sob R_K(4)≥3, vetores P(A) em subespaço dim ≤3 do sign vector s span no máx. dim 2. **(A)-nc** |
| **note-140** | 26/12 | *A lower bound for sums of masked determinants on six-letter blocks* | ⭐ **LB exponencial:** somas Σc_j·∏M_j com identidade de sgn em blocos 6t exigem **r ≥ 3ᵗ** (checked `og-d446f8a49716`); extensões escritas: 6ᵗR_K(12t)≥58ᵗ, 20ᵗR_K(18t)≥612ᵗ, R_K(n)≥C(n,k)/C(2k,k) (char 0). **(A)-nc** |
| **note-124** (v0.1.6) | 24/12 | *Determinant formulas for block permanents* | produto de dois per 3×3: **13** masked dets com signs (12 excluído, checked), **3** com signs+zeros; 3 blocos: [36,52] checked (prova à mão 38); 4 blocos com zeros: [8,9]. **(A)-nc** |
| **note-121** (v0.2.0) | 23/12 | *Tseitin moments across a minimum cut* | ⭐ **Tseitin + tabelas de momento PSD racionais:** regra de contração em degree par (o grafo admite tabela ⇔ uma das contrações admite; degree ímpar precisa de regra extra `og-0cc5aedb1171`). Contexto SoS/Lasserre de Tseitin = nossa família Tseitin/DRAT. **(A)-nc** |
| **note-104** | 22/12 | *Critical flips in depth-three circuits with shared clauses* | 32 claims checked — circuitos de profundidade 3. **(A)-nc** |
| **note-125 / 126 / 128** | 24/12 | gate elimination (últimas 3 variáveis) / restrições em circuitos de paridade em camadas / subfunções de element distinctness | métodos clássicos de LB de circuito/fórmula (Nechiporuk em element distinctness = nota-82 estendida). **(A)-nc** |
| **note-94 / 90** | 22/12 | branching programs (largura/potências) / nº de funções por fórmula | largura de BP e complexidade de fórmula. **(A)-nc** |
| note-106…112, 132/133, 97…101 | 22–24/12 | matchgates, port bundles, colouring (13 notas) | zona holográfica/coloração — sem contato direto com minref/DD. **(A)-nc** |
| demais (102, 103, 105, 113…120, 122/123, 127, 129…131, 135…139, 141…143) | 22–26/12 | retângulos, planos projetivos, Pfaffian, masks, binomial | triagem por título = sem contato direto; reavaliar se `plan_v2` mudar. **(A)-nc** |

## 4. News A-421…A-448 (28 artigos) — triagem

**Relevante (A)-nc — monitorar:**

| ID | Título (resumo) | Eixo |
|---|---|---|
| **A-436 / A-437** | "Exact rule for when a **strong proof method** can disprove a parity…" / "test for when a strong proof method cracks one family" | **minref** (método de prova × paridade) |
| **A-443** | "formula checking if three bits hold an odd count needs at least…" | **LB de fórmula p/ paridade** (PHP-like) |
| **A-421** | "equation shortcut for three-colouring needs exp[onential]…" | LB exponencial (coloração) |
| **A-423 / A-424 / A-425** | limite de método clássico de LB de fórmulas / transferência de limites de capas p/ grades / tamanho exato da menor fórmula | complexidade de fórmula |
| **A-427 / A-429 / A-431** | tabelas 0/1 de ≤6/≤8 linhas básicas / limite p/ dividir tabelas de posto baixo | **posto baixo/retângulos** (zona weak-rank) |
| **A-428 / A-438** | nº exato de portões AND/OR / "circuits AND/OR must grow huge" (machine-checked) | LB de circuito |
| **A-440 / A-442 / A-447 / A-448** | "hard sum" 4×4 precisa 3 cópias / fato p/ grades 4×4 / 5×5 / **"4×4 determinant cannot be built from six…"** | **dc(per)/det 4×4 — eco editorial da onda note-134/140** |
| **A-441** | "size floor for one kind of matrix test" | matriz/teste (zona rigidez) |
| **A-433 / A-445 / A-446** | gadget de coloração 3 bits / atalho p/ 7 pontos / peças assinadas | coloração/gadget |
| A-426 | "when colouring one hard family breaks int[o…]" | transição (coloração) |

**Irrelevante (biomedicina):** A-422, A-430, A-432, A-434, A-435, A-439, A-444.

## 5. Impacto no dossiê Gödel–Krajíček

- **Nenhum (C) novo gerado; nenhum veredito alterado.** Q1 intocada; `DD_Res`/`DDP.lean`
  intocados (2 `sorry`s permanentes).
- **dc(per₄)=15 segue sem ingestão** (`plan_v2` inalterado) — mas a onda note-124/134/140
  é a **produção interna do hub na mesma família** do `L-gct-026`/A-375: se o hub publicar
  comparação com Sheshadri/Petrou, aparece em `plan_v2` primeiro.
- Pendências que permanecem: **P9-b** (Lauria–Nordström `arXiv:2306.00125`), prior art do
  Lema 4.1 via `letters`, monitorar `L-lib-25474`.
- **Monitorar:** note-87/88 (ausentes do listing); A-436/437 (método de prova × paridade =
  contato mais próximo de minref nesta rodada); continuidade da família masked-determinants
  (note-141/142/143 já na fronteira da onda).

## 6. Auto-auditoria (rodada V1–V6)

- **V1 (contadores):** Δ conferido contra `daily/2026-12-20_*.json` e leitura direta do
  `head.json` — soma dos programas idêntica campo a campo; não há delta escondido.
- **V2 (hashes):** plan_v2/letters idênticos aos de 27/11 e 20/12 = negativo forte.
- **V3 (notes):** 55 = 141 − 86; IDs conferidos; note-87/88 ausência registrada como
  observação, não como remoção (nenhum ID antigo saiu).
- **V4 (triagem news):** leitura dos 28 títulos + keyword; pauta de biomedicina separada.
- **V5 (claims):** tudo (A)-nc do hub; teoremas citados (r ≥ 3ᵗ, R_K bounds, contração
  Tseitin) com `og-*` e signed replay declarados — não verificados por nós.
- **V6 (escopo):** doc de rotina — sem novo teorema, sem tocar em `lean4/`.
