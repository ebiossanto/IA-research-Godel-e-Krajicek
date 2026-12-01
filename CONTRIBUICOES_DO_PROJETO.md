# CONTRIBUIÇÕES DO PROJETO — Gödel · Krajíček · Sistemas Complexos

**Data:** 19/11/2026 · **Última atualização:** 28/11/2026 (docs 34/35 +
integrações de 6 fontes externas + rotina pequalnp) · **Autor:** Euzebio
Soares (ebiossanto) · **Status:** síntese das descobertas e contribuições do
projeto para as áreas estudadas. **Documento vivo** — atualizar a cada nova
entrega.

> **Taxonomia (AGENTS.md §2):** **(A)** = literatura · **(P)** = próprio ·
> **(C)** = conjectura/programa · **retr** = retraído.
> **"RECOMENDADO" = aprovado em rodadas internas de crítica estruturada
> (referee hostile; logs `*_referee.md`) — NÃO é peer review nem validação
> da comunidade.** Nenhum item deste documento é lower bound; nenhuma
> afirmação de `P≠NP`/`NP≠coNP`; a ponte L2→L3 está **aberta**
> (`krajicek_ddp/RELATORIO_CONSOLIDADO.md` §9.1). Auditoria externa pendente:
> `krajicek_ddp/AUDITORIA_EXTERNA_DDRES_G-N.md`.

**Índice canônico:** [`INDICE.md`](INDICE.md) · **histórico:**
[`EVOLUCAO_PROJETO.md`](EVOLUCAO_PROJETO.md) · **plano:**
[`PLANO_PESQUISA_E_DESENVOLVIMENTO.md`](PLANO_PESQUISA_E_DESENVOLVIMENTO.md)

---

## 1. Complexidade de provas (campo central)

| # | Contribuição | Tipo | Estado |
|---|---|---|---|
| 1.1 | **`DD_Res ∈ P` com refutação pura ≤ \|π\|** — algoritmo construtivo que devolve um lado tautológico com **FDP ótima `p(t)=t`** para Resolução; lemas de recorte + pureza autocontidos (3000/3000 exp.) | **(P)** | RECOMENDADO — **auditoria externa pendente** |
| 1.2 | **Lacuna *verbatim*** na prova do Teorema 4 (v4) / Teorema 3 (v5) de Krajíček, arXiv:2506.20221 — confirmada em **ambas** as versões (LMCS 22(2:14)) | **(P)** | Enviada ao autor; **resposta parcial recebida 12/10/2026** |
| 1.3 | **Texto exato de `Res(k)` recuperado** (Garlík CCC 2024 §2 ↔ [K19] ch5.7 ↔ Kra01 Def 1.1) + **correção de atribuição** ("Lema 4.1" é nosso, não de Krajíček) | **(A)+(P)** | Feito (19/11) — destravou a frente C2 |
| 1.4 | **Contraexemplo à projeção por subconjunto** sob a promessa fraca de C2.2 (15 linhas, verificado por máquina): bloqueio real de **retenção parcial** de blocos — candidato anterior **retraído** | **(P)** | r2 RECOMENDADO |
| 1.5 | **Teorema Nec**: família alternante + π polinomial + lado difícil para `Res(k)` ⟹ **π necessariamente impuro** → via LP do reductio **retraída** | **(P)** | 19/11 — retração honesta |
| 1.6 | **Ponte prova→fractal (D4′) — linha completa v1→r6 (6 rodadas)**: v1 D_H **separa** por **regime de crescimento** (4/4 IC95) e **refutou** "prova dura = mais fractal"; v2/r2 mínimos canônicos + TOST; r3 métrica **pré-registrada**; r4 **diagnóstico do bootstrap** (viés de bloco fixo medido); r5 **`saltos` confirmado 3/3 Bonferroni** + método percentil-estratificado **selecionado por calibração** (tipo-I 0,075; incidência 33%→4,4%); r6 estratos **exatos** do `relinc` + **boxdim 6/6** + Cochran **sem tendência** (4 rodadas) + MDE 0,014–0,042 — inferência **consolidada** | **(P)+(C)** | N1+N2, referees r1–r6 — primeira linha de medição fractal de refutações `Res(k)`/τ reais com método e régua calibrados |
| 1.7 | **Primeiras refutações reais da família `τ(g)ᵦ` medidas** (DRAT via Cadical195) | **(P)** | N2 (19/11) |
| 1.8 | **`Log(M[G]) = Log(M)`** no forcing de Kra95/98 → **`(F-b')` refutado**; errata 9.4.2; **obstrução ZFC** (`T_PV`+falsificador+`(F-sent)` é falso → correção `2.1→(F-sent)` é alvo de reductio) | **(P)** | RECOMENDADO |
| 1.9 | **τ k↑ (doc 34): `minref_deep` estende o minref para n>6** — **H_t1 CONFIRMADA 118/132 = 89,4%**; H_t2 **REFUTADA (0/2)** pela regra com leitura dupla obrigatória (contrastes inconclusivos, MDE 0,53/0,59); **0 asserts em 396**; médias minref **planas** (6,95/6,71/6,82) vs **drat crescente** (8,74/10,18/11,31) → **lacuna 1,79→3,47→4,49 = (P) descritivo, candidata (C) não-claim**; fronteira %exato 100/89/42 | **(P)+(C)** | EXECUTADO (26/11) — R1 aprovado com 4 condições de redação |
| 1.10 | **Séries em b (doc 35): H_b2 CONFIRMADA — minref(lex b) ANTI-PERSISTENTE** para σ fixo (D=−0,243 [−0,365;−0,109] percentil + BCa concordante, dirn=−1, n=16, 14/16 σ's no sinal) — 3ª rodada da série `saltos`; **H_b3 candidata (C)**: D_minref −0,23 vs D_drat **+0,80** (polaridades opostas, sem verbo); **0 asserts em 904** | **(P)+(C)** | EXECUTADO (27/11) — R1 aprovado com 4 condições (escopo: σ's sem minref≥8 = 16/32) |
| 1.11 | **Cross-check externo (fraco) da tese "instância domina tamanho de prova":** `corr(cláusulas, DRAT)=0,96` em n=30 instâncias Tseitin de órbitas (repo irmão `caos_lyapunov/`) — **contexto (A)-nc com caveat do referee B2** (6 tamanhos de CNF, relação quase tautológica); **`corr(grau)=0,00` é estrutural, NÃO é evidência** (o certificado nunca entra na medição) | **(A)-nc** | REFEREE r1 (28/11) — não citar como apoio do doc 34 |

---

## 2. Aritmética limitada / prova de teorias

| # | Contribuição | Tipo | Estado |
|---|---|---|---|
| 2.1 | **Teorema K**: coleção interna impossível; `T_PV+BB+(S2)(S3)(S4)` **inconsistente** | **(P)** | RECOMENDADO |
| 2.2 | **`T_PV+(S4) ⊢ ∀rφ(r)`** — `¬φ` internamente insatisfatível; **C.3 negativa incondicional** | **(P)** | RECOMENDADO |
| 2.3 | **K-FP′**: ponto fixo padrão existe; `(Hjoint)` falsa em todo modelo | **(P)** | RECOMENDADO |
| 2.4 | **Canto adversarial M.0–M.5**: `m` sempre não-padrão; **`C_{N_s} ≡ ⊥`** (condicional a `q` total — **Q1 respondido pelo autor**: `i₀` = comprimento ∈ `Log(M')` → leitura (A)) | **(P)** | RECOMENDADO + autoridade do autor |
| 2.5 | **Refutação interna de `{C_{N_s}}` reduzida a `EF ⊢ Taut(α)`**; dicotomia honesta (C1′) | **(P)** | RECOMENDADO |
| 2.6 | **Fonte Σ₁ para limites inferiores** — candidatas **A** = `Con_T(f(n))` (Pudlák ch.VIII **Thm 6.2.3**/§7.2.2: hierarquia de velocidade real) e **B** = `i-RFN` ∀Σ^b_i (**KP90** Lemma 1.3/Thm 5.1 — texto integral obtido do autor) | **(A)+(C)** | Varredura executada (19/11); pendências A1/A2/A5 |
| 2.7 | **Três correções aos enunciados** do artigo-alvo (nº de rodadas; classe Σ₂ᵖ; totalidade sem BB) | **(P)** | Verificado |

---

## 3. Hierarquias de reflexão / slow consistency (linha Beklemishev–Freund–Pakhomov)

| # | Contribuição | Tipo | Estado |
|---|---|---|---|
| 3.1 | **Framework do Espectro de Reflexão**: déficit de cobertura **δ**, ganho **𝒢** (telescoping `δ_{T₀}−δ_{T_m}=Σ𝒢`), rank **ρ_b**, transição de ramo **RBT** — nível intermediário observável entre inclusão de teorias e PPR de geradores | **(P)** | Núcleo do Eixo 1; **δ/RBT = candidatos a novidade** (busca inicial; profundização pendente) |
| 3.2 | **Monotonicidade** `δ_S ≤ δ_T` (T⊆S) · **Lema 3** `Φ_T^{w*} ↔ Con(T)` · **Teorema 4** reflexão dá `δ_T=1→δ_T'=0` (ganho unitário) | **(P)** | Provados; Lema 3 e Teo. 4 **formalizados em Lean (0 sorry)** |
| 3.3 | **RCS** (separação slow vs fast com Φ fixa): confirmada e **robusta 4/4** (κ, razão, \|W\|) — primeiro observável que separa progressões lentas/rápidas; **ponte empírica** slow consistency ↔ geradores | **(C)→N2** | Verificado no modelo finito (Caixa PPR) |
| 3.4 | **Obstrução estrutural**: `min_lex` **não preserva redução** → o salto `T≼_int S ⟹ g_T≼_ppr g_S` é bloqueado — explica por que o programa PPR precisa de δ | **(P)** | Provado (Fase 3/4) |
| 3.5 | Posicionamento de **ρ_b vs Pakhomov–Walsh** (reflection rank ordinal): **distintos** (nós = primeiro nível com δ=0) | **(A)/(P)** | Busca inicial |

---

## 4. Interpretabilidade vs. geradores (programa `g_T` de Krajíček)

| # | Contribuição | Tipo | Estado |
|---|---|---|---|
| 4.1 | **≼_ppr formalizado** com τ-fórmulas corrigidas; **pré-ordem** (Lemas 7.1–7.2); **transferência de hardness** (Prop 8.1/Cor 8.2) | **(P)** | Provados |
| 4.2 | **Q2.1 decidido**: instância *full-range* é **inócua** — moral: `(τ,q)` é só metade da hipótese; a outra é a fonte | **(P)** | RECOMENDADO |
| 4.3 | Instância `(Q)\|_{Σ₁}` com `τ_n` total e cutoff de testemunha corrigida | **(P)** | RECOMENDADO (Q2.2) |

---

## 5. Resultados negativos e retrações (contribuições de delimitação)

1. **Retrações transparentes da tese inicial** (D1–D6: barreira de
   interpretabilidade, escala exponencial `s_P≥2^{c|T_α|n}`, T\*, observação
   b(n)) — banners + motivações preservados (`INDICE.md` §DESCARTADOS).
2. **Via LP do reductio fechada** (19/11): candidato `(γ, REF_t)` **não
   alterna** para t poli (0/92 γ-insat; só o lado SAT) + **Teorema Nec**.
3. **SemΣ₁ "pronta"** na literatura para o transfer (Q2.4): a hierarquia de
   velocidade dá famílias **Π₁-ish** (`Con_T`), não Σ₁ com testemunhas
   curtas — fronteira precisa do que falta (candidatas A/B em §2.6).
4. **Contagem ≠ lower bound** (D4) e **prova ingênua rejeitada** — lições
   incorporadas ao método.
5. **Contraexemplo à promessa fraca de C2.2** (§1.4) — fecha o caminho
   "ingênuo" da projeção.

---

## 6. Metodologia (contribuição transversal)

1. **Triangulação obrigatória**: Simbólico (Z3/SymPy) → Numérico
   (Julia/Python) → Formal (Lean 4); **validação sintética obrigatória** antes
   de medir (pegou5 bugs no encoder de19/11; fronteira exata REF_5/REF_6).
2. **Taxonomia (A)/(P)/(C) + referee hostile por entrega + níveis
   Ten-Proofs N0–N4** (não executado = `pending`) — ~15 rodadas internas,
   várias produzindo **contraexemplos e teoremas** em vez de "✓" prematuros.
3. **Formalização Lean com escopo honesto**: núcleo proposicional provado
   (`delta_mono`, `theorem4_strict`, `rcs_exists`, `lemma3_con` — verificado
   por `#print axioms`, sem `sorryAx`); **nunca** reivindicado como prova de
   p-time/NP≠coNP; 2 `sorry`s permanentes documentados em `DDP.lean`.
4. **Engagement científico real**: carta com errata a **Jan Krajíček** →
   **resposta do autor** (Q1 fechado);2 avaliações externas respondidas
   ponto-a-ponto; pacote de auditoria pronto.
5. **Retrações como resultado de primeira classe** — o que não funciona fica
   documentado e fechado, não escondido.
6. **Integração de fontes externas com proveniência + referee próprio**
   (28/11): 6 repositórios/linhas externos extraídos com SHAs, classificação
   (A)/(P)/(C) e log `*_referee.md` — `motor_fractal_rea/`,
   `lab_sistemas_complexos/`, `transicao_dupla/` (corrigiu o D1),
   `espectro_limiares/`, `openai_math/`, `caos_lyapunov/` (3 repos; achado
   do referee: correlação estruturalmente cega = **prova de que o referee
   próprio pega claim alheio**).
7. **Rotina diária pequalnp** (`pequalnp/varredura.py`, AGENTS §4): diff
   versionado com evidências em `daily/` + classificação por eixo —
   28/11 pegou Note 2 publicado e `L-pcx-176/183/472` (bounds de linhas
   em parity-resolution p/ PHP(5,4) = atividade viva mais próxima do
   minref).

---

## 7. Fronteira — o que **NÃO** é claim

- **Nenhum** lower bound; **nenhuma** afirmação de `P≠NP`/`NP≠coNP`;
  ponte **L2→L3 aberta**.
- PPR/RBT/RCS = programa experimental **no modelo finito escolhido**
  (não evidência para geradores de provas reais).
- `DD_Res∈P`, Teorema K, L.1, M.2 etc. = argumentos **próprios
  condicionais**, RECOMENDADO (interno) — **auditoria externa = próximo
  passo de credibilidade**.
- Resultados D1–D6 do Eixo 1 permanecem **retraídos**.
- MathOverflow: rascunho **não publicado** sem confirmação do autor.

---

## 8. Maior alavanca de valor (hoje)

> **Externa:** (i) auditoria de `DD_Res∈P` + frentes G–N (dossiê pronto
> desde 12/10 — **prioridade nº 1 inalterada**); ~~(ii) follow-up Q2–Q4 a
> Krajíček~~ **✅ (ii) RESOLVIDO 01/12: o autor respondeu Q2–Q4 em 30/11
> (`CARTA_RESPOSTA_Q2Q4_RECEBIDA.md`) — **decidido 01/12: só e-mail de
> agradecimento** (`CARTA_AGRADENCIMENTO_ENCERRAMENTO.md`, envio manual
> pendente; Q1 `τ_N` segue interna)**. É o que
> transforma "RECOMENDADO" em credibilidade de campo — e é o horizonte
> **H0/H1** do `PLANO_PESQUISA_E_DESENVOLVIMENTO.md`.
>
> **Interna (semanas):** continuação da linha D4′ (H_b3 pré-registrada,
> série em código Gray, nota da cancelação em média — ver
> `35_SERIES_EM_B.md` §pendências) e N3 (lift §2.4 + Level-2).
>
> **Documental (fechada em 28/11):** lacunas INDICE/EVOLUCAO cobertas
> (v6.47 + Fase 14); **resta** sincronizar este documento e o
> `PLANO_...` (era o gap P3 #12).

---

*Documento vivo — atualizar a cada nova entrega. Gerado em 19/11/2026 a partir
de `INDICE.md` v6.24, `EVOLUCAO_PROJETO.md` (Fases 1–13.8) e os relatórios de
referee das frentes C2/DD_P/Frontier; **atualizado em 28/11/2026** (Fases
14 + docs 34/35 + integrações `INDICE` v6.47).* — **Estado das
credibilidades (28/11): N4 externo = 0 de todas as frentes; única
validação externa parcial = resposta de Krajíček (Q1).**
