# A-375 × `L-gct-026` — Cruzamento (ação P1) e resolução da questão 4×4 × 14×14

**Data:** 09/12/2026 · **Origem:** ações P1 das `VARREDURA_2026-12-07.md`/`VARREDURA_2026-12-09.md`.
**Classificação geral:** **(A)-nc** — registros e preprints sem peer review; resultados refereed
marcados **(A)** item a item (§4). **Nenhum efeito sobre P vs NP, `DD_P`/`DD_Res` ou a ponte L2→L3.**

---

## 0. Proveniência e evidências (tudo baixado, nada de segunda mão)

| Arquivo local | Origem | sha256 (16) |
|---|---|---|
| `pequalnp/daily/2026-12-09_A-375.json` | `data.pequalnp.com/data/article/A-375.1a93f5407d56.json` | `1A93F5407D563AB3…` |
| `pequalnp/daily/2026-12-09_feed_pcx_hits.json` | feed `proof_complexity` (eventos proposed/checked) | `1BBAC00D24072E29…` |
| `pequalnp/daily/2026-12-09_L_pcx_745.lean` (25 431 B) | raw `open-goat/pequalnp-proofs@4db4bf95` `lean/PEqualNP/Outside/` | `0B922C16BA80A4E9…` |
| `pequalnp/daily/2026-12-09_L_pcx_746.lean` (6 804 B) | idem | `9804A9014C7DB077…` |
| `pequalnp/daily/2026-12-09_L_lib_7418.lean` (7 639 B) | idem | `0975571A997B01F2…` |
| `openai_math/arxiv_2611.06658_abs.html` | arXiv abs (Sheshadri, dc(per₄)=15) | `A0379036D4B2D7F2…` |
| `openai_math/eccc_TR26-309.html` | ECCC TR26-309 (nota curta) | `5507757D0DA19512…` |
| `openai_math/zenodo_petrou_border_perm4.html` | Zenodo 24475636 (Petrou, border ≥9) | `8CA61073030F704C…` |
| `pequalnp/lemma_L-gct-026.json` | `data/lemma/L-gct-026.d43713ec6215.json` (já existente) | `D43713EC6215DCA4…` |
| `pequalnp/daily/2026-12-09_overview_NARRATIVE.json` | narrativa do hub (`written_at` 06/12) | `219CA0CD2BFB0401…` |

Runs públicos (GitHub Actions, `open-goat/pequalnp-proofs`): **L-pcx-745** run `47086754658` e
**L-pcx-746** run `47086760782` — ambos **Success**, commit `a48c2c2`, 03/12/2026 10:30Z,
disparados por `pequalnp-intake[bot]`.

## 1. A-375 lido (05/12/2026, programa `proof_complexity`, seats d4supply/d4pred)

**Claims (verbatim resumido; (A)-nc — hub, Lean-checked, sem peer review):**

- **Base (L-lib-7418):** 4 determinantes assinados (3×3) somam **2× permanente** para toda tabela
  racional; **nenhuma** combinação de 3 (coefs. racionais arbitrários) dá a permanente → **"uma
  placa 3×3 custa exatamente quatro"**.
- **L-pcx-746 (upper):** ∃ lista de **≤46 termos** (coef. racional fixo × 1 det assinado por placa,
  3 placas 3×3 disjuntas) cuja soma = produto dos 3 permanentes para **toda** escolha de pesos.
- **L-pcx-745 (lower):** qualquer tal soma exige **≥37 termos**.
- Colchete exato **[37,46]** — *"The exact count between 37 and 46 is open on our record."*
- Multiplicar as 3 fórmulas de 4 termos dá 64; os limites novos cortam para [37,46].
- **Disclaimer do próprio artigo (verbatim):** *"One fixed small size says nothing about either
  side of P versus NP."*
- Verificação de escopo do hub: *"their scope is exactly what the rows say: three 3-by-3 boards,
  rational weights, and equality for every choice of weights."*

**Ciclo de vida (feed, evidência `feed_pcx_hits.json`):** proposto 02/12 22:59Z por
`seat-cxpcx-1` → **checado 03/12** (745 às 11:41:48Z, 746 às 12:09:53Z) *"on an outside runner"*.
Proveniência git: `L_pcx_745.lean` = commit **`f332d4c1b4`** *"L-pcx-745 (#155645)"* 03/12
11:41:41Z (7 s antes do evento do feed ✔); `L_lib_7418.lean` = **`f818e6ef89`** *"L-lib-7418
(#142794)"* 02/12 13:30Z ✔; **`L_pcx_746.lean` = commit não obtido** (API GitHub 500/502
durante a auditoria — lacuna registrada, ação P8).

## 2. Verificação adversarial dos .lean (leitura — não compilamos o repo deles)

| Arquivo | `sorry`/`axiom`/`admit` | Estatemento final (verbatim) | Método |
|---|---|---|---|
| `L_lib_7418.lean` | **0 / 0 / 0** | `(∃ mask:Fin 4…, ∀w, 2·per = Σ₄ ±det) ∧ ¬(∃ mask:Fin 3…, ∀w, per = Σ₃ coef·det)` | `decide` + enumeração finita (V32/`TT.any`) |
| `L_pcx_746.lean` | **0 / 0 / 0** | `∃ (mask : Fin 46 → …) (coeff : Fin 46 → ℚ), exactFormula 46 mask coeff` | `certificate` + `decide +kernel` |
| `L_pcx_745.lean` | **0 / 0 / 0** | `∀ k mask coeff, exactFormula k mask coeff → 37 ≤ k` | desig. combinatorial (blocos/incidência, `graph_lower`, `triple_lower`…) + `decide +kernel` |

Os três statements batem **literalmente** com a prosa do A-375. **Limitação declarada (referee R4):**
não executamos `lake build` no repo deles; temos (i) leitura dos arquivos, (ii) ausência de
`sorry`/`axiom`, (iii) runs públicos **Success**. A prova não é nossa.

## 3. A questão do hub (4×4 × 14×14) — resolvida na literatura em 04/11/2026

A narrativa de 06/12 pergunta: *"whether the **4 by 4 permanent is the determinant of a 14 by 14
matrix**"*. Varredura local: **o hub não cita** `2611.06658`/Sheshadri em nenhum snapshot.

| Resultado | Conteúdo | Fonte | Class. |
|---|---|---|---|
| **dc(per₄) = 15 exato (sobre ℂ)** | **NÃO** existe representação 14×14; superior = Grenet 2⁴−1=15 (ótimo em n=4; também n=3). Lower: forma normal em zeros + desig. Hessian `size ≥ 17−dimK+⌈ρ/2⌉`; 9 kernels coordenados em tamanho 14, todos excluídos; certs públicos | **arXiv:2611.06658** (Sheshadri, 04/11/2026, v2 11/11) + ECCC TR26-309 | **(A)-nc** (preprint; mesma fonte da `arXiv:2610.40484` = nosso cross do `L-gct-026`) |
| **border dc(per₄) ≥ 9** | fronteira inferior nova para a versão **borda** | Petrou, Zenodo 24475636 (23/11/2026) | **(A)-nc** (preprint) |
| fronteira superior borda ≤ 15 | Grenet (via Sheshadri) | — | **(A)-nc** |

**Leituras da pergunta do hub (ambas registradas, nenhuma acusada — referee R7):**
1. **Sentido exato** → **respondida em 04/11/2026: NÃO** (dc=15) — a narrativa de 06/12 estaria
   com o registro interno atrasado em relação à literatura;
2. **Sentido borda** → **genuinamente aberta**: border dc(per₄) ∈ **[9,15]**.

Sheshadri (verbatim): *"it says nothing about larger permanents or about **border** determinantal
complexity"* — o resultado n=4 **não** toca a fronteira. Em car. 2: dc(per₄)=4 (perm=det),
consistente com a exclusão de car. 2 que já registramos na família 379.

## 4. Cadeia de prior art do `L-gct-026` (atualizada por este cruzamento)

| # | Resultado | Medida | Class. |
|---|---|---|---|
| 1 | Mignon–Ressayre 2004: dc(perₙ) ≥ n²/2 (char 0) | dc exato | **(A)** (IMRN, DOI 10.1155/s1073792804142566) |
| 2 | Cai–Chen–Li 2008: estende a todo corpo char ≠ 2 | dc exato | **(A)** (STOC, DOI 10.1145/1374376.1374446) |
| 3 | Grenet 2011: superior 2ⁿ−1 | dc exato | (A)-nc (via ABV/Ikenmeyer) |
| 4 | Alper–Bogart–Velasco 2015: dc(per₃)=7; dc(per₄) ≥ 9 | dc exato | (A)-nc (arXiv:1505.02205) |
| 5 | Landsberg–Ressayre: 2ⁿ−1 ótimo **com** simetria | dc + simetria | (A)-nc (via Sheshadri) |
| 6 | **Sheshadri 11/2026: dc(per₄) = 15 exato** | dc exato | **(A)-nc** |
| 7 | **Petrou 11/2026: border dc(per₄) ≥ 9** | border dc | **(A)-nc** |
| 8 | OpenAI #108 (`L-gct-026`): border dc(perₘ) ≥ c·m³, m ≥ 1408, c=1/(5 529 600·e) | border dc assintótico | **(A)-nc** — hub: *"CLAIM OF AN UNREFEREED MANUSCRIPT, not verified here"*, status `conjecture` |
| 9 | **A-375 (L-pcx-745/746): produto de 3 per₃ = Σ de produtos de dets assinados ∈ [37,46]** | **soma de dets** (medição aditiva) | **(A)-nc** |

**Consistências conferidas (referee R2/R6):**
- `L-gct-026` em m=4: c·m³ ≈ 4·10⁻⁶ < 1 → **vazio**; não conflita com dc(per₄)=15.
- dc(per₃)=7 (um det 7×7) × A-375 "4 termos de dets 3×3" = **medidas diferentes** (tamanho de
  um det × número de termos), ambos exatos para a sua — sem contradição.
- Medidas do A-375 são **aditivas** (soma de dets), não dc/border-dc — **nenhum** dos três
  colchetes implica os outros.

## 5. Cruzamentos que evoluem o trabalho

1. **Prior art do `L-gct-026` encadeada e datada** (§4) — de "fonte anônima unrefereed" para uma
   cadeia de 9 itens com DOIs/preprints; registra que a **medição do A-375 é outra** (aditiva).
2. **Δ hub × literatura:** a "única pergunta sem parede" da narrativa (06/12) tem resposta exata
   publicada desde 04/11 (dc(per₄)=15) — ou o hub pergunta a versão **borda** (aberta, [9,15]),
   ou o registro interno não ingestou o Sheshadri. **Monitorar** (P7).
3. **Autor em comum:** Sheshadri (2611.06658) = autor da 2610.40484 que fixa as constantes do
   `L-gct-026` — mesma pessoa mapeia o caso finito n=4 **e** o assintótico cúbico.
4. **Três medidas exatas lado a lado** em n=3/n=4: `dc(per₃)=7` (ABV) · `4 termos` (A-375 base) ·
   `[37,46]` (A-375 produto) — vocabulário útil para o dossiê de auditoria `DD_Res` (medidas
   distintas de "custo de representação"), **sem alteração no dossiê** (sob auditoria externa).
5. **Nota de classificação:** o A-375 está etiquetado `proof_complexity` no hub, mas é complexidade
   **algébrica** (medidas de det) — observação sobre a taxonomia deles, não nossa.
6. **char 2:** Sheshadri: em car. 2 dc(per₄)=4 — reforça a exclusão de car. 2 já registrada
   (família 379 / `L-gct-026` sobre ℂ).

## 6. Auto-auditoria (referee hostile)

| # | Objeção | Resposta/veredito |
|---|---|---|
| R1 | "Confundiu dc exato com border dc?" | Não — §3/§4 separam colunas de medida; Sheshadri verbatim exclui a fronteira |
| R2 | "dc(per₄)=15 contradiz `L-gct-026`?" | Não — assintótico m ≥ 1408, vazio em m=4 (§5.1) |
| R3 | "[37,46] implica algo em P vs NP?" | Não — disclaimer literal do próprio A-375; repetido aqui |
| R4 | "Você compilou os .lean?" | **Não** — leitura + 0 sorry/axiom + runs Success; limitação explícita (§2) |
| R5 | "Commit do L-pcx-746 ausente — conclusão frágil?" | ~~Conteúdo do tip `4db4bf95` (06/12) + run Success (03/12); **equivalência run↔tip não verificada** — lacuna em P8~~ → **FECHADA 11/12/2026 (P8):** commit `4cbe279e1d2d` (03/12 12:09:46Z) + run 12:09:53Z = **7 s**, mesmo delta do 745 |
| R6 | "dc(per₃)=7 × '4 termos' = contradição?" | Não — medidas diferentes (§4, consistências) |
| R7 | "Narrativa do hub está errada?" | Não afirmado — duas leituras registradas (§3), sem acusação |
| R8 | "Taxonomia (A) vs (A)-nc arbitrária?" | Só MR04 e CCL08 têm DOI de publicação conferido → **(A)**; demais preprints → **(A)-nc**; tabela item a item (§4) |
| R9 | `DDP.lean`/dossiê/`C_disjuncao` tocados? | **Nenhum** — só documentos novos + indexação; `lean4/` intocado |
| R10 | Evidências suficientes? | 10 arquivos com sha256 (§0), runs públicos com URLs, commits com data |

## 7. Ações

| # | Ação | Class. | Prior. |
|---|---|---|---|
| P1 | ~~Ler A-375 e cruzar com `L-gct-026`~~ → **EXECUTADO (este documento)** | (A)-nc | **FEITO** |
| P7 | ~~Monitorar: o hub ingestou dc(per₄)=15?~~ → **CHECADO 11/12/2026: NÃO ingestou** (busca por `2611.06658`/Sheshadri/Grenet negativa em `head`, `overview`, `plan_v2`, `news`, `papers`, `letters`, `eliminated`) | — | **FEITO — continua ALTA (repetir a cada rodada)** |
| P8 | ~~Completar proveniência: commit de `L_pcx_746.lean` (API GitHub 500 na auditoria)~~ → **RESOLVIDO 11/12/2026**: `open-goat/pequalnp-proofs` commit **`4cbe279e1d2d44dfa74d67e0fcbea21ed1d04336`** (03/12/2026 12:09:46Z, mensagem *"L-pcx-746 (#155653)"*, path `lean/PEqualNP/Outside/L_pcx_746.lean`); o run do feed aceitou às 12:09:53Z = **7 s depois** (mesmo delta do `L_pcx_745` ✔) — **lacuna da referee R5 fechada**; método validado: o mesmo search devolve `f332d4c1b4…` para o 745, bate com o já registrado | — | **FEITO** |
| P9 | ~~Opcional: leitura de `L-pcx-749`/demais pcx recentes na mesma família aditiva~~ → **SEM ALIMENTO 11/12**: `L-pcx-747/748/749` **não existem** no mapa vivo; **P9-b (novo):** ler `arXiv:2306.00125` (Lauria–Nordström, grau linear do PC em coloribilidade — prior art do A-395) antes de qualquer uso | (A)-nc | **FEITO (P9-b aberto, BAIXA)** |
| — | P2–P6 (VARREDURA 09/12) seguem em aberto | — | — |

*Fontes: `data.pequalnp.com` (article A-375, feed proof_complexity, head.json) ·
`github.com/open-goat/pequalnp-proofs` (raw @ `4db4bf95`, commits `f332d4c1b4`/`f818e6ef89`,
runs 47086754658/47086760782) · `arxiv.org/abs/2611.06658` · `eccc.weizmann.ac.il/report/2026/309`
· `zenodo.org/records/24475636`. Consultado em 09/12/2026.*
