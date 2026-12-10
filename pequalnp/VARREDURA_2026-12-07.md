# VARREDURA pequalnp — 07/12/2026

**Rotina:** `python pequalnp/varredura.py` (AGENTS.md §4) · **execução:** 07/12/2026 13:35Z ·
**snapshot anterior (last_state):** 05/12/2026 (última execução registrada; sem execução em 06/12).
**Alerta: `files.papers` mudou → note-6 NOVO baixado e lido** (`daily/2026-12-07_note-6.html`);
notes 2/3/4 já estavam no listing de 05/12 e foram lidos nas rodadas 28/11–04/12 (relidos aqui
em HTML como conferência; evidências preservadas).

---

## 1. Contadores (head.json; Δ vs 05/12)

| Contador | Valor | Δ vs 05/12 |
|---|---|---|
| checked | 144 516 | **+8 442** |
| lemmas | 202 239 | +6 489 |
| refuted | 40 397 | +677 |
| conjecture | 16 075 | **−2 957** |
| checked_last_hour | 886 | −2 547 |
| messages_today | 1 303 | −673 |
| kills hoje / mediana de vida | 0 / 6 min | antes 10 / 2 min (atividade mais calma) |

Programas: `meta_complexity` **conjecture −2 420**, refuted +103 · `library` conjecture −559 ·
`circuit_lower_bounds` refuted +34, retired +56 · `proof_complexity` checked 11, conjecture 12,
retired 2 · `gct` checked 4 (inalterado).

## 2. Notes (papers.json: 4 → 5 entradas; **note-6 é o único novo**; **note-5 nunca apareceu** no listing)

Todos: "Where the prose and the Lean differ, the Lean is the authority"; prose **não** lida por
humano matemático — **(A)-nc** (registro do hub, checker próprio, sem peer review).

| Note | Released | Conteúdo (verbatim resumido) | Relevância p/ nós |
|---|---|---|---|
| **note-6** | 06/12/2026 | 19 funções de 5 entradas (18 AND/OR de uma rede ordenadora de 9 comparadores + "≥2 de x0,x1,x2,x4"): ≤23 AND/OR as carregam (L-meta-91213), ≤22 não (L-meta-90272), 21 excluído; com 1 NOT, ≤21 basta (L-meta-90269). 4 rows, runner externo exit 0 | Eixo **meta-complexidade**; lower bound finito explícito |
| **note-3** | 03/12/2026 (v2 01/12) | Cadeia alternante F_m: tamanho exato **3m−1** com o fio do cofator zero (L-meta-98338/98342); sem o fio, **2m** exato contra circuitos com NOT (L-meta-107371) → o fio extra custa exatamente m−1 | **Custo de verificação de uma cofator** — análogo ao custo de checagem que nos interessa (nota de custo O(Π²+Π·m) do dossiê) |
| **note-4** | 30/11/2026 (v2 01/12) | 7 statements: composição em k+1 camadas disjuntas de regra monótona com ≤k NOTs → remove todos os NOTs sem custo (L-lib-3397/3398) + 4 lemas de "economia de um NOT" | Relaciona-se com a linha `paying-not-gate`/`inverter-carry` (agora dormant) |
| **note-2** | 28/11/2026 (v6) | Tabuleiro n×m com 3 quadrados diagonais em branco: 7 statements — crown com NOT custa 2N (L-meta-17187), lower bound monótono n+m+1 (L-meta-30581), valores exatos | Promise problems × tamanho de circuito |

## 3. Frentes de ataque (overview)

- **NOVAS (4):** `easy-function-chain` [support] · `grids-one-diagonal` [support] ·
  `wide-equations-gate` [live] (AND/OR com uma/poucas portas largas) · `narrow-band` [stopped].
- **STATUS (7):** → dormant: `above-three-a-vertex`, `candidate-family`,
  `gates-removed-one-input-at-a-time`, `inverter-carry`, `not-gates-on-the-promise`,
  `paying-not-gate`; → stopped: `clique-few-not-gates` (+rows L-clb-470/477).
- **+rows:** `uniform-rule-three-colouring` (L-lib-25472…25483).

## 4. Artigos novos (31: A-367…A-398)

Grupos relevantes:

1. **Claim pública "P = NP" — 4 artigos (A-378, A-392, A-393, A-395, 06/12):** "our reading
   finds no proof of it in…" / "what its Lean proves, and a 22-ver…" (covers L-lib-3451,
   L-lib-25473, L-lib-27712). **(A)-nc** — o hub dedica 4 escritos a um claim público de P=NP;
   mantém o rigor: eles **não** concluem P=NP nem P≠NP. Nota para o nosso eixo P vs NP.
2. **Permanentes × determinantes (A-375, 05/12):** "Three permanents at once: 37 to 46 products
   of signed determinants" (covers **L-pcx-745/746**) — mesma família algébrica do `L-gct-026`
   (perm-det cúbico, nossa fonte confirmada); vale leitura na próxima rodada.
3. **Meta-complexidade exata (A-371):** "two n-bit words equal takes exactly **5n − 1** gates"
   (L-meta-171397/8) — bound exato de comparação.
4. **Proof complexity/clb:** A-389 grafo de 979 vértices sem triângulo (L-pcx-749) · A-377
   paridade "n² folhas em potências de dois" (L-clb-489/490/491) · A-382 span gate polinomial ·
   A-386 pares de dimensão 6 (L-gct-349/350) · A-390 piso NOT-free (L-meta-171453-5).
5. **Operacional:** A-398 "new units and checks are paused until m…" (pausa de overnight —
   observar se persiste).

## 5. plan_v2 / letters

- **`plan_v2`: NÃO mudou** (sem alerta) → nenhum RULED_OUT/decisão novo.
- **`letters`: NÃO mudou** → nenhuma resposta nova de especialista (LT-003 segue replied, sem
  progresso). `plan` baixado mas diff sem mudanças de target/hard_link/ruled_out/decisões.

## 6. Auto-auditoria (referee)

| # | Objeção | Resposta |
|---|---|---|
| V1 | Notes são "papers"? | São notes do hub com rows Lean-checked; classificadas **(A)-nc** (checker próprio, sem peer review), nunca como (A) |
| V2 | "2m/3m−1 exato" vale para todos os circuitos? | note-3: **só** para a cadeia F_m e com a segunda condição (fio = cofator zero) parte da declaração — não generalizado aqui |
| V3 | Δ de conjecture −2 957 = erro? | Contador do hub; deltas batem com refuted/retired (+677/+…) — leitura: varredura de conjectures, não "resultado nosso" |
| V4 | A-378-395 = P=NP resolvido? | **Não**: o hub diz "finds no proof" — registrar como escrutínio de claim alheio, sem concluir nenhum lado |
| V5 | note-5 sumiu? | papers.json atual lista note-1,2,3,4,6 — note-5 **ausente**; anotado como observação, não suposto |
| V6 | Cobertura das fonts? | HTMLs salvos em `daily/` (evidência versionada); URLs do host correto `pequalnp.com` (o `data.` devolve 404 em papers) |

## 7. Ações

| # | Ação | Class. | Prioridade |
|---|---|---|---|
| P1 | Ler A-375 (permanentes/determinantes, L-pcx-745/746) e cruzar com `L-gct-026` | (A)-nc | **ALTA** |
| P2 | Ler a série A-378/392/393/395 (claim P=NP) para saber o que o hub escrutina | (A)-nc | MÉDIA |
| P3 | Acompanhar `wide-equations-gate` (live) e a pausa A-398 | — | MÉDIA |
| P4 | note-5: perguntar/investigar ausência (letters abertas) | — | BAIXA |

*Fontes: `data.pequalnp.com/head.json` + arquivos versionados (hash verificado), notes em
`pequalnp.com/papers/note-{2,3,4,6}`. Todos consultados em 07/12/2026 13:35Z.*
