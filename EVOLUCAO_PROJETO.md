# Evolução do Projeto: Gödel–Krajíček

**Documento vivo:** atualizado a cada novo passo.
**Projeto:** IA-research-Godel-e-Krajicek
**Autor:** Euzebio Soares
**Data da primeira versão:** Setembro 2026
**Última atualização:** 28/11/2026 (Fase 14 — integração caos_lyapunov/; antes: 19/11/2026 â Fase 13 — reanálise + restauração do ambiente; Fases 12–13 registradas abaixo)

---

## Propósito deste documento

Registrar, de forma honesta e cronológica:

1. a ideia original;
2. as pesquisas e provas que conseguimos;
3. o que está em aberto;
4. onde mudamos de rumo e o porquê.

---

## Fase 1 — Ideia original (agosto/setembro 2026)

### O que queríamos fazer

Conectar três programas:

- **Gödel (1931):** incompletude de teorias formais;
- **Krajíček (2004–2025):** geradores de complexidade de provas;
- **Beklemishev (2003–2024):** hierarquia ordinal de reflexão.

### A tese informal

> "A força proof-theoretic de uma teoria T determina a hardness do gerador g_T, e uma hierarquia ordinal de reflexão induz uma escala exponencial de comprimentos de prova."

### Status desta fase

**DESCARTADA.** Motivos:

1. Krajíček (2023/2025) já constrói g_T corretamente — não era novo;
2. a observação b(n)→ω(1) já está no rodapé 3 do paper dele;
3. as tabelas exponenciais (2^Ω(n), 2^{2^Ω(n)}, …) não tinham derivação;
4. a prova do "Teorema 1" confundia enumeração exponencial com tempo polinomial;
5. "hard para sistemas que interpretam T" não é afirmado por Krajíček — hardness universal é problema aberto.

---

## Fase 2 — Auditoria e reclassificação (22/09/2026)

### O que aconteceu

Uma auditoria rigorosa (`AUDITORIA_RIGOROSA_GODEL_KRAJICEK.md`) reconstruiu os Teoremas 4, 5 e 6 e os rejeitou:

| Resultado antigo | Veredito |
|------------------|----------|
| Teorema 4: s_P ≥ 2^{c\|T_α\|n} | **REJEITADO** — contagem ≠ lower bound |
| Teorema 5: cortes estritos C(α) | **NÃO PROVADO** — falta ponte teorias↔sistemas |
| Teorema 6: gerador universal T_* | **NÃO PROVADO** — T_* não é r.e. |
| Conjectura FP-K como "nova" | **REBAIXADA** — originalidade não certificada |

### Mudança de rumo

Em vez de tentar provar uma escala exponencial, passamos a estudar a **ordem operacional** de geradores:

$$T \preceq_{int} S \stackrel{?}{\Longrightarrow} g_T \preceq_{ppr} g_S$$

---

## Fase 3 — Programa PPR (22/09/2026)

### O que fizemos (`08_PROGRAMA_...`)

1. **Corrigimos** a tautologia associada: em vez de ⋀[C_n(x)=g(x)], usamos as τ-fórmulas de range-avoidance τ(g_n)_b (compatível com Krajíček);
2. **Definimos** formalmente ≼_ppr (PPR-1 tamanho, PPR-2 semântica, PPR-3 provas);
3. **Provamos** que ≼_ppr é pré-ordem (Lemas 7.1–7.2);
4. **Provamos** a transferência de hardness (Prop 8.1, Cor 8.2).

### O caso concreto T₀=PA, T₁=PA+RFN(PA)

| Afirmação | Estado |
|-----------|--------|
| T₀ ⊆ T₁ | PROVADO |
| T₀ ≼_int T₁ | PROVADO |
| A_{T₀} ⊆ A_{T₁} (provas curtas) | PROVADO |
| w₀^{T₁} ≥_lex w₀^{T₀} | PROVADO (local) |
| g_{T₀} ≼_ppr g_{T₁} | **ABERTO** |
| g_{T₀} ⋠_ppr g_{T₁} | **ABERTO** |

### Resultado metodológico novo (§33 do 08)

$$\text{Inclusão de teorias} \Rightarrow \text{monotonicidade do predicado de prova}$$

mas

$$\text{monotonicidade do predicado} \nRightarrow \text{PPR do gerador}$$

**Razão:** o operador $A_T \mapsto \min_{lex}(\neg A_T)$ não preserva redução polinomial.

---

## Fase 4 — Espectro de Reflexão (22/09/2026, núcleo atual)

### Por que mudamos de rumo

O salto direto T ≼_int S ⟹ g_T ≼_ppr g_S era **bloqueado estruturalmente** (min_lex não preserva redução). Precisávamos de um **nível intermediário** observável.

### A ideia nova (`09_EVOLUCAO_...`)

Separar dois orçamentos no gerador:

- **a(n):** orçamento de descrição (tamanho de Φ);
- **b(n):** orçamento de prova (comprimento da prova procurada);

produzindo a família **g_T^{a,b}**.

Isso permite definir:

1. **Déficit de cobertura diagonal** δ_T(Φ,b) — quantas obrigações verdadeiras estão sem prova dentro do orçamento;
2. **Ganho de reflexão** 𝒢_Γ(T,Φ,b) = δ_T − δ_{T+RFN(T)} ≥ 0;
3. **Rank de cobertura** ρ_b(Φ;H) = min{α : δ_{T_α}(Φ,b)=0};
4. **Transição de Ramo por Reflexão (RBT):** mudança discreta no ramo escolhido pelo gerador após um passo de reflexão.

### Provas obtidas nesta fase

| # | Resultado | Status |
|---|-----------|--------|
| Prop. 1 | \|g_T^{a,b}(u)\| = \|u\|+1 (alongamento) | **PROVADO** |
| Teo. 2 | δ_S(Φ,b) ≤ δ_T(Φ,b) se T ⊆ S (monotonicidade) | **PROVADO** |
| §10 | Telescoping: δ_{T_0} − δ_{T_m} = Σ 𝒢 | **PROVADO** |
| Lema 3 | Φ_T^{w*} ↔ Con(T) (obrigação codifica consistência) | **PROVADO** (sob formalização) |
| Teo. 4 | δ_T=1, δ_{T'}=0 (ressposta estrita à reflexão) | **PROVADO** (sob hipóteses) |
| Cor. | 𝒢_{Π_1}(T,Φ_T,b)=1 (ganho unitário) | **PROVADO** (corolário) |

### O que isso melhora

A antiga FP-K usava "força de diagonalização" (vago). Agora:

$$\text{recuperação} \iff \delta_{T_\alpha}(\Phi,b)=0$$

e a pergunta slow vs. fast torna-se:

$$\delta_{S_\alpha}(\Phi,b) \stackrel{?}{=} \delta_{F_\alpha}(\Phi,b)$$

---

## Fase 5 — Varredura bibliográfica e experimento (22/09/2026)

### Busca δ vs. Pudlák/Krajíček

| Conceito | Encontrado? | Detalhe |
|----------|-------------|---------|
| δ (déficit de cobertura) | **NÃO** | Krajíček: τ pontuais; Pudlák: comprimento de provas de princípios fixos — não contam obrigações não cobertas com orçamento b |
| RBT (transição de ramo) | **NÃO** | Nome proposto; "missing reflection" (Kra11) é conceito próximo mas diferente |
| ρ_b (rank de cobertura) | **PRÓXIMO: Pakhomov–Walsh "reflection rank"** | DIFERENTES: eles = ordinal de prova; nós = primeiro nível com δ=0 |

**Status:** δ e RBT são **candidatos a novidade** (busca especializada pendente). ρ_b precisa de posicionamento explícito vs. Pakhomov–Walsh.

### Perguntas geradas pela varredura

1. Freund–Pakhomov: PA prova polinomialmente Con(PA+Con*(PA))↾n — **isso aparece em δ?**
2. Henk–Pakhomov: 3 variantes com ε₀, ω, 2 passos — **assinatura em δ?**

### Experimento criado

**`10_EXPERIMENTO_GERADORES_FINITOS.md`:**
- Setup: T₀=PA, T₁=PA+RFN_{Π₁}(PA) truncada em L
- Enumeração n=8..16, b∈{4,...,64}
- Tabelas: imagens, δ, 𝒢, RBT, candidatos R
- Pseudocódigo Python-like
- Critérios de sucesso/refutação

---

## Fase 6 — Experimento 10 EXECUTADO (22/09/2026)

### Script: `experimento_10.py` (simulação estrutural)

**Setup:** |Φ|=12, r=4, W^true=16, w*=00 (4 obrigações ∞ em T₀), s_{T₁}(Con)=20

### Resultados (tabelas §4 preenchidas)

| Pergunta | Resultado |
|----------|-----------|
| δ diminui T₀→T₁? | **SIM** — 𝒢=4 para b≥20 |
| RBT ocorre? | **SIM** — 5/9 valores b (b≥20): `0000 → ALL_COV` |
| Candidato R? | **SIM — `suffix0`** (s‖'0') passa PPR-2 em n=12,14,16 |
| δ decresce com b? | **SIM** — [16,16,16,5,4,4,4,4,4] |
| Teo. 4 (δ₀=1,δ₁=0)? | **Parcial** — δ₀=4(=n_wstar), δ₁=0 para b≥20 |

### Verificações teóricas executadas

- 𝒢 ≥ 0 sempre ✓
- δ_{T₁} ≤ δ_{T₀} (Teo. 2) ✓
- δ_{T₀} não-crescente em b ✓

### Ressalva

Simulação estrutural (complexidades de prova fixadas), não busca real em PA.
Captura mecânica (δ, RBT, PPR) fielmente; não certifica PA real.

---

## Fase 7 — PPR-3 + reimplementação real + nota (22/09/2026)

### 7.1 PPR-3 para suffix0 (`11_PPR3_THETA_SUFFIX0.md` + `ppr3_suffix0.py`)

- Θ de enumeração: **OK** mas cota O(2^n) (fraca)
- **DESCOBERTA: suffix0 VÁCUO** — |R(b)|=n+2 vs |rng|=n+1 ⇒ PPR-2 trivial
- **suffix0 ABANDONADO** como R final; R real deve operar em índices/obrigações
- Θ polinomial (§3.2): proposto, CC-Θ **não provada**

### 7.2 Reimplementação com busca real (`reimplementacao_provas_reais.py`)

- Busca por **resolução proposicional** (não valores fixos)
- T0: axiomas de obrigações genéricas; Con não-unitário (indemonstrável)
- T1: T0 + axioma unitário Con (RFN proposicional)
- **Resultados (estáveis em max_steps 500–2000):**
  - δ_T0=4, δ_T1=0, **G=4**
  - **RBT=SIM** (w0: 0000 → ALL_COV)
  - Con em T0: False ✓; Con em T1: True ✓
  - G≥0 ✓; δ_T1≤δ_T0 ✓
- **Limite honesto:** proposicional, não PA aritmética

### 7.3 Nota de posicionamento (`12_NOTA_CURTA_POSICIONAMENTO_DELTA_RBT.md`)

- δ vs Pudlák (2020): complementar (falhas vs. sucessos) — não encontrada
- δ/RBT vs Krajíček: agregado/reflexão não aparecem — candidatos
- ρ_b vs Pakhomov–Walsh: **distintos** (finito-combinatório vs. ordinal)
- Ressalvas: busca inicial, proposicional, suffix0 vácuo

### 7.4 Mesclagem de conteúdo em 09 (§35–40)

Adicionado ao núcleo 09 o que era novo/correto no documento fornecido:
- **§35 Plano concreto PA→RFN** (metas formais δ_PA=1, δ_T1=0)
- **§36 Iteração** T_{k+1} com mesma família Φ
- **§37 Meta científica** (reflexão ↔ transição de cobertura)
- **§38 Tabela de classificação** de todos os objetos
- **§39 Veredicto**
- **§40 Referências** expandidas
- Status de correções §33 marcado como **PENDENTES**

---

## Fase 8 — Experimento 13: Slow vs Fast, RCS CONFIRMADA (22/09/2026)

### Setup
- **Φ fixa** (Φ_PA^{w*} ↔ Con(PA)), mesma para ambas hierarquias
- Rápida F_α: +2σ/pass (Con); Lenta S_α: +1σ/pass (Con_s < Con)
- |W|=16, w* = 4 obrigações κ=2; genéricas κ∈{0,1}
- Script: `slow_vs_fast_delta.py`

### Resultado

| α=1, b≥3 | δ_F | δ_S | Diferença |
|-----------|-----|-----|-----------|
| | **0** | **4** | **−4** |

- **3/30 pares (α,b) com δ_F ≠ δ_S**
- Rápida cobre tudo em α=1; lenta ainda com w* descoberto (κ=2>σ=1)
- Lenta alcança em α=2

### VEREDITO

\[\boxed{\text{RCS CONFIRMADA no modelo (slow vs fast, Φ fixa)} }\]

- **Nomeável:** primeiro observável de cobertura que separa progressões lentas/rápidas
- **Ponte:** slow consistency (FRW/Freund–Pakhomov) ↔ proof complexity generators (Krajíček) via δ
- **Ressalva:** modelo estrutural (σ,κ fixados), não PA real — formalização Lean/Isabelle pendente (PR15)

---

## Fase 9 — PR12+PR16+PR15+R_w+PR17+PR18+PR20+PR19+PR21 (22/09/2026, tarde)

### PR12 — Correções 01/06/03 APLICADAS

- `01_framework`: banner PR12; §4.4 paridade **REJEITADA**; tabela \(2^{\Omega(n)}\) riscada
- `06_paper2`: status → **HISTÓRICO**; §2.5 REJEITADO; §4 escala **REJEITADA**; resumo corrigido
- `03_meta`: Teoremas 7/8 → **SKETCH**; "Teorema 4 incondicional" removido
- 09 §33 status: **APLICADAS**

### PR16 — Extensão RCS (`16_...` + `slow_vs_fast_delta_ext.py`)

| Config | Pares δ_F≠δ_S | RCS |
|--------|---------------|-----|
| E0 base | 4/42 | SIM |
| E1 κ rich | **7/42** | SIM |
| E2 razão 3:1 | 4/42 | SIM |
| E3 \|W\|=64 | 4/42 | SIM |

**RCS ROBUSTA** em 4/4 — não artefato de κ/razão/|W|.

### PR15 — Lean esqueleto (`15_...` + `lean4/.../Core.lean`)

- Obligation, Theory, covered, delta: **definidos**
- ~~delta_mono, lemma3_con, theorem4, rcs_exists: sorry~~
  - **PR18:** delta_mono **PROVADO**; lemma3_con **axiom**
  - **PR21:** theorem4_strict e rcs_exists **PROVADOS sem sorry**
- example numérico: **native_decide**
- **NÃO certificação** até `lake build` + lemma3 axiom → prova

### 14 — R_w sobre ramos (`14_...`)

- suffix0 vácuo → **R sobre índice w**, não string b
- Candidato: identidade + sentinela ALL→w*
- **Design**; PPR-3 ABERTO

### PR17 — PPR-2 refinado + R_w testado (`17_...` + `test_Rw_ppr2.py`)

- Predicado PPR-2 original (14 §5) **falhou** em transições →ALL_COV
- **Refinado em 3 condições:** (A) R(w₀)∈uncov(T'), (B) w₀≠w₀' ∧ R(w₀)=w* (transição RBT), (C) w₀'=ALL_COV
- PPR-2-ramo ⟺ (A)∨(B)∨(C)
- **R_w identidade+sentinela PASSA PPR-2 em 3/3 cenários**

### PR18 — delta_mono fechado (`Core.lean`)

- `delta_mono`: **PROVA COMPLETA** (sem sorry) — auxiliares `covered_mono`, `length_filter_mono`
- `lemma3_con`: sorry → **`axiom lemma3_axiom`** documentado (pendente Foundation/pad-Prf)
- `theorem4_strict`: ganhou hipótese h6 (w* única obrigação true-não-coberta em T); fechado em PR21
- `rcs_exists`: avanço parcial (α=fastStep, b=fastStep+1); fechado em PR21
- Typo `obrigaçãootrue` → `obrigação true` corrigido

### PR20 — R_w em E0–E3 (`18_...` + `test_Rw_ppr2_E0E3.py`)

- Predicado (A)∨(B)∨(C) + R_w identidade+sentinela testados nas **4 configs** de RCS
- **PPR-2 slow→fast:** E0 4/4, E1 7/7, E2 4/4, E3 4/4 — **todos PASSAM**
- **PPR-2 genérico** (σ→σ+step): 65/65, 65/65, 95/95, 65/65 — **todos PASSAM**
- **Veredito: R_w VÁLIDO em todas as variações de κ/razão/\|W\|**

### PR19 — Θ sobre provas de ramos (`19_...` + `ppr3_ramos_theta.py`)

- Θ construído: decide (A)/(B)/(C) e emite certificado-alvo válido
- **CC-Θ VERIFICADO 32/32** (3 cenários PR17 + 4 configs E0–E3)
- **Cota polinomial:** \|Θ(π)\| = \|π\| + O(log \|W\|); máx ratio 1.11
- Condições: A=14, C=18, B=0 (RBT explícito a testar), FAIL=0
- **Sucessor legítimo de suffix0** (11: vácuo/exponencial → 19: não-vácuo/polinomial)

### PR21 — theorem4_strict e rcs_exists fechados (`Core.lean`)

- `theorem4_strict`: **PROVA COMPLETA** (sem sorry) — hipóteses h1–h8 (unicidade de w* em h8, h7 b≥κ+1)
- `rcs_exists`: **PROVA COMPLETA** (sem sorry) — hipóteses 2≤fastStep, 1≤slowStep; α=⌈κ/fastStep⌉, b=κ+1
- Auxiliares: `length_filter_sub`, `length_filter_strict`, `huncov_count`

### PR22 — `lake build` LIMPO (`Core.lean` + toolchain)

- Toolchain **Lean 4.34.0 + Lake 5.0.0** instalados (`lean-toolchain`, `lakefile.toml`)
- **Build limpo:** `delta_mono`, `theorem4_strict`, `rcs_exists`, `example native_decide` — **verificados pela máquina**
- **0 `sorry`**; único axioma: `lemma3_axiom` (pendente Foundation)
- Ajustes API Lean 4.34 core (sem Mathlib): `filter_cons_of_pos/neg`, `decide_eq_true_iff`, `Nat.ne_of_lt`, sem `set`/`by_contra`/`push_neg`

---

### PR23 — Condição (B) RBT explícita (`23_COND_B_RBT_EXPLICITO.md`)

- Cenário: W={0,1}⁴, **w*='1000'** (palavra completa), κ: 0xxx→0, w*→1, 1xxx\{w*}→2
- **RBT parcial** σ 0→1: w₀='1000'=w* → w₀'='1001' ≠ w* (sem ALL)
- **Resultado:** PPR-2 **20/20**; cond. **(B): 10 disparos** (6 puros + 4 B+C); CC-Θ **20/20**
- Causa raiz do B=0 anterior: prefixo '00' vs palavra completa + R identidade
- Script: `test_Rw_ppr2_RBT_B.py` (EXIT=0)

---

### PR24 — Foundation interface lemma3 + Generalização (C) (`24_FOUNDATION_LEMMA3_ALLCOV.md`)

- **lemma3:** axiom Bool → `Lemma3Hyp` (Prop) + **`lemma3_con` PROVADO** (bicondicional); 0 axiom no arquivo
- Hipóteses metamatemáticas explícitas (Prf/pad → instanciar com Foundation)
- **Generalização (C):** `allCovered ⇔ delta=0`; limiar **σ*=max κ, b*=max κ+1** PROVADO (Lean) + TESTADO (4 perfis, `test_allcov_threshold.py` EXIT=0)
- Theorems: `allCovered_of_sigma_max`, `delta_zero_of_sigma_max`, `cond_C_delta_zero`
- **`lake build` EXIT=0**; 0 sorry; 0 axiom

---

### PR25 — Foundation instância + Freund–Pakhomov (comprimento vs δ) (`25_FOUNDATION_INSTANCE_FP_DELTA.md`)

- **Foundation** clonado (c69c68c); `FoundationInstance.lean`: `lemma3Hyp` com `Con=T.Consistent ℕ`, `Prf=Bootstrapping.Proof`, `pad` local — **0 sorry**; open: sentença reificada Φw* (Gödel II), bridge↔Obligation
- **PR7** `fp_length_vs_delta.py` EXIT=0: H_identity OK; **H_FP-in-δ SIM (10 pares)** — separação poly/exp visível em δ (modelo estrutural); O7=miss (não cego)
- Papers: título FP corrigido para *Short Proofs for Slow Consistency*; variante **Con\*(PA)**
- Classificação: teorema FP = literatura; δ=#{w:s>b} = TEOREMA (PR24); captura em δ = **verificado no modelo**, PA real ABERTO

---

### PR26 — Revisão externa incorporada (`26_REVISAO_EXTERNA_PONTUAL.md`)

- Parecer externo **coincide** com auditoria 22/09 (PR12): T4–6, limite exponencial, barreira, originalidade absoluta
- **Só o pertinente:** banners REJEITADO em `00`/`02`; Q1→transferência Q; Fase 1 não publica barreira; novidade **provisória** em `05`/`support`/`paper2`; esqueleto Lean = **pseudocódigo**
- **Não redesenhamos** o programa (§12 da revisão = direção futura já alinhada a 08/09)
- Regra: independência ≠ não-demonstrabilidade ≠ dureza ≠ comprimento de prova
- Núcleo δ/𝒢/Lean finito **mantido**; PA real e Q **abertos**

---

### PR27 — Teorema Q + Gödel II rota A + bridge δ + MO (`27_TEOREMA_Q_GODEL2_BRIDGE_MO.md`)

- **Teorema Q** formalizado em Core (`TransferQ`, `transfer_lower_bound`): corolário condicional **TEOREMA**; existência de (τ_n,q) = **ABERTO (Q1)** — nenhum limite inferior antes disso
- **Bridge δ** (`wStarObl`, `wStarObl_not_covered`, `wStarObl_covered_of_sigma`, `delta_ge_one_of_true_uncovers`): Gödel II finito como κ=σ+1; `lake build` **EXIT=0**
- **Gödel II rota A** (`FoundationBridge/GodelSecond.lean`): `Φw* := T.consistent`; `phiW_iff_consistent` + `unprovable_phiW` (fonte; build Mathlib/Foundation **pendente**)
- **Rota B** (Φw* com padding w*) = **ABERTA** (definability + FGH pattern)
- **MathOverflow** `27_MATHOVERFLOW_PERGUNTA.md`: rascunho **como PERGUNTA** (EN, tag proof-theory) — **não publicado** sem confirmação do autor
- Regra mantida: sem (τ_n,q) concretos ⇒ sem limite inferior exponencial

---

## Fase 11 — Campanha DD_P: Krajíček 2025 (10–11/10/2026, rodadas A–M)

### 11.1 O problema atacado

**Jan Krajíček, *On NP∩coNP proof complexity generators*, arXiv:2506.20221**
(v4 Mar 2026; **v5/LMCS 22(2:14)2026**). O coração: **Problema 2.1** (extensão de
modelos com `Log(M*)=Log(M')`), cuja resposta afirmativa + hipótese (ST) ⟹
`NP ≠ coNP`, e cuja resposta **negativa** ⟹ `P ≠ NP` (rodapé 2).
**Numeração:** o Teorema 4 da v4 é o **Teorema 3** na v5/LMCS.

Equipe multidisciplinar em `krajicek_ddp/` (contexto centralizado, referee hostile
por frente, (A)=fonte/(P)=próprio/(C)=conjectura; todas as rodadas preservadas em
`*_referee.md`; relatório consolidado em `RELATORIO_CONSOLIDADO.md`).

### 11.2 Primeira onda (A–E, 10/10)

- **A** (`A_teoremas_exatos.md`): teoremas exatos extraídos (pps Cook–Reckhow,
  `DD_P`/`D_P`, Lema 1, (ST), Lema 2, Teorema 3/4, rodapé 2) + 3 correções aos
  enunciados informais.
- **B** (`lean4/Gothic_Generators/DDP.lean`): **compilando** (`lake build` exit 0) —
  totalidade de `DD_P` por indução, aluno–professor, `dd_solvable_in_m_rounds`;
  2 `sorry`s permanentes por natureza.
- **C** (`C_disjuncao_viavel.md`): **`DD_Res ∈ P`** com extração de refutação pura
  ≤ |π| (lema de recorte + lema da pureza); `D_Res ∈ P`; interpolação viável ⟹
  `DD_P ∈ P`; FI **falha** para strong pps (explica por que Pich–Santhanam é refutado);
  3000/3000 experimentos; heurísticas sintáticas falham em 9,6–52%.
- **D** (`D_geradores_consequencias.md`): NW ([8]) reconstruído — `DD_P` resolve
  exatamente a não-uniformidade do estudante; `(K)⟹(ST)`; Lema 2 de [11].
- **E** (`E_ataque_problema21.md`): a "versão fraca" do artigo é o formato do axioma
  `∀i<m (¬α_i)∈SAT`; decomposição E1–E5 (núcleo = E2 preservação + E4 parâmetros);
  **ponto frágil** `Log(M*)=Log(M')` ≠ `i_0 ∈ M*`.

### 11.3 Segunda onda (F–M, 10–11/10) — ver `RELATORIO_CONSOLIDADO.md` §6

| Frente | Resultado-chave (referee-processado) |
|---|---|
| **F** | Lacuna do passo (5) **verbatim em v4 e v5**; lema de suficiência finita; O1–O8 |
| **G1** | **`Log(M[G])=Log(M)`** ([Kra98 §4]) — **`(F-b')` refutado** (Thm 4.3); errata 9.4.2 |
| **G2** | **Obstrução ZFC**: `T_PV`+falsificador+`(F-sent)` é falso — correção `2.1→(F-sent)` é alvo de reductio |
| **H** | **Thm 1.1 "no-G"**: nenhum `G` do artigo sobrevive a G2 |
| **I** | Nenhum ultrapoder `ℕ^ω/U` modela `S`; nenhuma instância **padrão** de `(S2)–(S4)` com `P` sounde (B.1) |
| **J1** | **Teorema K**: coleção interna impossível; `T_PV+BB+(S2)(S3)(S4)` **inconsistente** (K.2) |
| **J2** | **K-FP′**: ponto fixo **padrão** existe; `(Hjoint)` falsa em todo modelo |
| **L** | **`T_PV+(S4) ⊢ ∀rφ(r)`** — `¬φ` **internamente insatisfatível** (L.1); **C.3 negativa incondicional** (L.3′); `α` não-padrão (L.3a); `φ` exemplifica o aviso L21–22 (L.4) |
| **M** | **Canto adversarial `(C)` decidido**: `m` sempre não-padrão (M.0); sem falsificador global (M.1); **`C_{N_s} ≡ ⊥`** para nome não-padrão `N_s` = seletor p-tempo (M.2) — 2ª fonte de não-compactude; nomes padrão inofensivos (M.3–M.5) |
| **N** | **Refutação interna de `{C_{N_s}}` decidida por redução**: **N.1** `EF ⊢ σ_s` ⟺ `EF ⊢ Taut(α)` (fechada; escopo R1/`q`-total); **N.2** dicotomia (α)/(C1′) — sombra interna de L21–22; **N.3** residuais R-α/R-β **(C)**; referee 2 rodadas (FATAL-1 corrigido) → **v3 RECOMENDADO** |

### 11.4 Entrega — ✅ ENVIADA

**Nota editorial a Krajíček** (`NOTA_EDITORIAL_Krajicek.md` v4; referee 3 rodadas,
**pre-comprometeu APROVADO**): errata (lacuna em ambas as versões; renumeração),
**disjunção de dois chifres**, obstáculos (G2, K, L.1), o que sobrevive, perguntas
ao autor (semântica de `τ_N` — **`q` total?** —; leitura (i)/(iii); convenção de
código; Condition 1). **Carta EN enviada em 11/10/2026 às 18:14**
(`CARTA_FINAL_ENVIO.md`) — de euambiente@gmail.com para **jan.krajicek@protonmail.com**
e **krajicek@karlin.mff.cuni.cz** — com a apresentação do autor: pesquisador
independente/entusiasta, pesquisa com **OpenCode + MIMO + outras IAs gratuitas**,
GitHub (`github.com/ebiossanto`). **→ Resposta PARCIAL recebida em 12/10/2026
(ponto `i₀`; ver Fase 12.0 e `CARTA_FINAL_RECEBIDA.md`) e SEGUNDA RESPOSTA
em 30/11/2026 fechando Q2–Q4 (`krajicek_ddp/CARTA_RESPOSTA_Q2Q4_RECEBIDA.md`,
propagada 01/12): Q2 constantes **(A✔)**, Q3 = `(8)` não é condição + leituras
(i)–(iii) as impressas + característica de [7] = não-cofinalidade de `n^c`;
Q4 Condition 1 = hipótese sobre `M`. Q1 da carta (`τ_N`) segue sem resposta.**

### 11.5 Abertos desta campanha

1. ~~Revisar/traduzir/enviar a nota editorial~~ **✅ FEITA e ENVIADA (11.4)**.
2. ~~Refutação interna de `{C_{N_s}}`~~ **✅ DECIDIDA POR REDUÇÃO (frente N, 11.6)** —
   pendências viraram residuais R-α/R-β.
3. Resíduos J.6 = perguntas ao autor — ~~(i)/(iii); código; Condition 1)~~
   **✅ respondidas 30/11/2026** (constantes (A✔); (i)–(iii) as impressas +
   [7] produz `M′` com (ii)+(iii); Condition 1 = hipótese sobre `M`);
   **resta: semântica de `τ_N` (Q1 da carta) — sem resposta.**
4. Estender `DD_Res ∈ P` a `Res(k)` ou provar `∉ P` sob P≠NP.

### 11.6 Frente N — refutação interna de `{C_{N_s}}` (v3, RECOMENDADO)

`N1_refutacao_interna_CN_s.md` (+ `N1_referee.md`, 2 rodadas: r1 NÃO RECOMENDADO —
FATAL-1, troca `Taut(α)`/`α` — → r2 **RECOMENDADO** com 4 correções aplicadas em v3).
**N.1**: `M_0 ⊨ EF ⊢ σ_s` ⟺ `M_0 ⊨ EF ⊢ Taut(α)` (sentença **fechada**; escopo
R1/`q`-total) — logo `{C_{N_s}}` tem refutação EF interna ⟺ a tautologia fechada
de `α` tem prova EF interna, **apesar de** (S3) dar só `π : P ⊢ α`. **N.2**: (α)
refutação interna existe (só `¬φ`+Condition 1 sobrevive) · **(C1′)** `EF ⊬ Taut(α)`
→ sem refutação interna — **sombra interna do aviso L21–22**. **N.3**: nenhum chifre
decidido (C) — **R-α** (construir `M_0` com (C1′) via omitting types; ultrapoder
excluído — `I1 A.7`/`B.2`) e **R-β** (comprimir `π`; relação indeterminada).

### 11.7 Terceira onda — N2, C2, Q2 (11/10/2026; todos RECOMENDADO)

Três frentes derivadas dos abertos 11.5-(2)/(4) e do item (τ_n,q), cada uma
referee-processada até RECOMENDADO (logs `*_referee.md`):

- **N2 — residuais R-α/R-β** (`N2_residuals_RA_RB.md` **v5**, referee **5
  rodadas**): **R-α = (∗′)** honestamente (compacidade trivial; conteúdo = o
  lema de omissão **não-elementar**, rota `N3`); ameaça a `¬∃e Der(e,Taut(α̂))`
  **classificada em 4 formas** (slot `Taut(α̂)`; tuplas; suficiência via (U1));
  **R-β**: compressão `P→EF` ⇒ `EF⊢α` (aberta) — **necessária (só com (S3)),
  não suficiente**: aberta→fechada = **mesmo bloqueio** de N1 §0.3; `K.2` mata
  só o esquema global `BB`; **N2.3′**: sob (∗′)+Σ₁-sonoridade, modelo omitente
  existe **e** `G_eff` (global sobre `T_S^eff` r.e.) não é demonstrável — via
  `∃p Proof_{T_S^eff}(σ)` Σ₁; **lado (β)-global não excluído** (declarado).
- **C2 — `DD_{Res(k)}`** (`C2_ddres_k.md` **v5**, referee **5 rodadas**):
  **C2.1 teorema** (largura-k preservada; `O(|Π|²+|Π|·m)`; FDP `p(t)=t`);
  **C2.2 rebaixada a PROGRAMA (C)** — as 4 objeções do referee viraram
  obrigações **(O1)–(O5)** (fallback do pivô-perdido, passo final, dependentes,
  estricidade, objeto/ordem únicos); `Res(1)` só sob promessa **(C)**;
  **C2.3 corrigido**: a v1 era **logicamente impossível** (Λ₂ sempre sat ⟹ Λ₁
  sempre insat) com DNF/CNF trocado — agora: **família alternante** (exatamente
  um lado insat, alternando com `γ`) ⇒ decodificação total ⇒ `UNSAT_CNF ∈ P`
  ⟹ P=NP se `DD_{Res(k)}∈P`; [Gar24] dá dois lados insat — a alternância é **(C)**.
- **Q2 — instâncias `(τ_n,q)`** (`Q2_instancias_tau_n_q.md` **v3**, referee
  **3 rodadas**): **Q2.1 decidido** com Gödel II **no enunciado**: (Q) full-range
  + `τ_n(Con T)∈TAUT` ⟹ `T ⊢ Con(T)` — impossível; **mas** instância full-range
  computável não-degenerada **existe** (`τ_n(φ)=⊤` sse PA prova φ ≤ n; `q=n`) e
  **transfere trivialmente** — o item congelado perde a motivação no full-range;
  **Q2.2**: `(Q)|_{Σ₁}` **vale** com `τ_n` **total** (cutoff de testemunha;
  `|τ_n(φ)|=2^{p(n)}` honesto), ponte por lema de correção limitada [Bus97]/[K19];
  **Q2.2′** exige `τ_n(φ_n)∈TAUT` (3 modalidades de não-contente declaradas);
  **Q2.4**: PH/Goodstein violam **provabilidade** (não a ponte); fonte Σ₁ = **(C)**
  (rota `IΣ_k`; revisão K19 caps. 9/17 + KP90 pendente).

### 11.8 Avaliação externa de 2ª onda (12/10/2026) — aplicada

Recebemos nova avaliação independente do repositório (a resposta ponto a ponto
está em `CRITICA_EXTERNA_2026-10-12.md`; a 1ª onda em
`CRITICA_EXTERNA_2026-10-11.md`). A avaliação **confirma os positivos**
(retrações coerentes, estrutura séria da campanha DD_P, lacuna concreta,
honestidade da frente N) e **acerta em 5 reservas**, todas aplicadas hoje:

1. **"RECOMENDADO" = revisão interna** (não peer review) → fórmula padronizada
   no `README.md`, `INDICE.md` (v6.17) e `RELATORIO_CONSOLIDADO.md` §0.
2. **`M.2` condicional à semântica de `τ_N`** (`q` total × `q` parcial com
   merge; **Q1** da carta decide) → corrigido em **todos** os resumos (README
   item 5, INDICE DD7, consolidado §6.4/§7.6).
3. **Compilação Lean**: (a) escopo honesto explícito (o que **não** está
   formalizado: p-time, O(1) rodadas, NP≠coNP, 2.1, modelos não-padrão);
   (b) **reproduzida em 12/10/2026**: `lake build` →
   `Build completed successfully (4 jobs)`, exatamente 2 `sorry`s
   (`DDP.lean:628`, `:690`), nenhum em `FoundationBridge/`;
   (c) instruções de reprodução em `README.md` (basta `elan`).
4. **PPR reclassificado**: ver **Caixa PPR** abaixo.
5. **Três níveis de resultado** (L1 fórmulas/resolução · L2 modelos não-padrão ·
   L3 complexidade) com **ponte L2→L3 aberta** → `RELATORIO_CONSOLIDADO.md` §9.1.

**Ação decisiva gerada** (a avaliação diz: *não adicionar mais conjecturas;
obter auditoria externa*): criado **`krajicek_ddp/AUDITORIA_EXTERNA_DDRES_G-N.md`**
— dossiê autossuficiente para auditor independente verificar `DD_Res ∈ P`
(checklist recorte×enfraquecimento em todas as variantes, DAG, pureza, **tensão
`O(|Π|·m)`×`O(|Π|²)`**) e as frentes G–N (tabela com o que checar em cada uma).
**Nenhum resultado foi alterado — só a apresentação ficou mais precisa.**

---

## Fase 12 — Frontier/FCT + frentes N3/C2 (13/10/2026)

**Contexto:** resposta à determinação da avaliação externa de 12/10 ("obter auditoria
externa, não adicionar conjecturas") — esta fase é **experimental/descritiva**, não
acrescenta teoremas. Commits `317886d`…`f12e324`.

### 12.0 Epistolário: resposta parcial de Krajíček (12/10/2026 14:48 UTC)

**Fato (A):** e-mail de Jan Krajíček em resposta à carta de 11/10 — texto original
registrado em **`CARTA_FINAL_RECEBIDA.md`**:

> *"i_0 is the length of some element of M' and, therefore, in Log(M').
> I will analyze the rest of your email when I have more time."*

- **Q1 RESPONDIDO:** `i₀` é o **comprimento** de algum elemento de `M'` →
  `i₀ ∈ Log(M')` (leitura **(A)** da nossa pergunta Q1).
- **Interpretação (P)** (dossiê): resolve a condição "blocked on Q1" do canto
  adversarial **M.2** em favor da leitura (A); escopo de **N** pode ser arrolado
  via (A); lacuna do passo (5) mantém a correção `2.1 → (F-sent)`.
- ~~**Q2–Q4 PENDENTES** (range de `τ_N` → condiciona C2; divergência hip;
  leitura do container H3). **Follow-up curto recomendado em 2–4 semanas** —
  **vencido** (5+ semanas em 19/11).~~
  **→ ATUALIZADO 01/12/2026:** essas parafrases **não são a carta enviada**
  (Q1=`τ_N`, Q2=constantes, Q3=`(8)`/(i)–(iii)/[7], Q4=Condition 1). O autor
  respondeu **30/11/2026**: **Q2/Q3/Q4 fechados (A)** — ver
  `krajicek_ddp/CARTA_RESPOSTA_Q2Q4_RECEBIDA.md`; **Q1 (`τ_N`) segue aberta**
  (era a "range de `τ_N`"); "divergência hip" e "container H3" nunca foram
  enviadas (internas (C)); follow-up tornou-se **desnecessário**.
- Propagação de status em 19/11: INDICE **v6.19**, README, EVOLUCAO (esta seção),
  PLANO (P0.1), CONTEXTO_COMUM, RELATORIO_CONSOLIDADO.

### 12.1 Motor fractal (FCT) — funcionando

- Fixes do runner (paths, imports `Any`, guardas de entropia, correlation-dim):
  `python fractal_engine/run_fractal_engine.py all` → **5/5 PASS**
  (Bridge P99=5.440 H=0.7219; Bullwhip amp=1.72; Nonabelian E*=0.2458 destr=2;
  Stochastic protection=0.9911; Fractal Entropy H=2.7562 D=0.8247).
- Novo dado: `gk_fractal_engine_experiments.json` — **24 records** (4 regimes ×
  3 seeds × 2 tamanhos).

### 12.2 Campanha Frontier (F1–F5) e descobertas D1–D6 (nível N2)

| Artefato | Resultado |
|---|---|
| `gk_F1_*` (ρ_c sweep analítico) | **ρ_c = 0.706** — a previsão 1/4 do PFA **não** se confirma no modelo (D1) |
| `gk_F2_*` (filtros Donoho/EMA) | separação H não-abeliana **p = 3.6e-21** (D2) |
| `gk_F3_*` (τ real, 4 configs Z3) | H = 0.297 estável; sweep φ_len 6..12 → **288/288 válidos** (commit `f12e324`) |
| `gk_F4_*` (telemetria real n=300) | filtragem wavelet REA |
| `gk_F5_*` (D4 reframe) | H vs fração-small **decoupled** (ρ=0.016, p=0.78); D4 H=0.307; D5 ω **persistente**; D6 ruído **piora** |
| `DESCOBERTAS_FRONTIER_2026-10-13.md` | relatório completo das descobertas |

### 12.3 Campanhas Z3/DRAT/ω reproduzidas (Level 2)

PPR-3 real **216/216**, DRAT translation **216/216**, hardness `s_Res=21.2` vs
`s_EF=17.0`, cadeia ordinal ω com δ→0 uniforme — todos com JSON/CSV commitados.

### 12.4 Frentes iniciadas

- **N3** (`krajicek_ddp/N3_construction_compactness_chi_top.md`): construção de `(∗′)`
  por compacidade, incluindo o canto `χ≡⊤`.
- **C2** (`krajicek_ddp/C2_O1_O5_K19_5_7.md`): obrigações (O1)–(O5) com texto de
  [K19 5.7].

---

## Fase 13 — Reanálise e restauração do ambiente (19/11/2026)

**Contexto:** retomada após ~5 semanas. Reanálise integral do estado (INDICE,
consolidado, frentes) + **restauração do laboratório** (detalhes técnicos em
`AMBIENTE_E_FERRAMENTAS.md`; plano-mestre em `PLANO_PESQUISA_E_DESENVOLVIMENTO.md`).

### 13.1 Correções de ambiente (todas sem admin)

1. **Git**: exceção `safe.directory` (o "dubious ownership" bloqueava todo comando git).
2. **sympy 1.14.0 ADULTERADO → restaurado**: 4 arquivos divergiam do wheel oficial
   (ex.: `latex.py` 1985 vs 3319 linhas) e importavam `std.unicode.greeks`
   inexistente → `pip install --force-reinstall --no-deps sympy==1.14.0`;
   integridade agora conferida contra o RECORD no `diagnostico_ambiente.ps1`.
3. **Julia 1.10.2 restaurada**: `julia.exe` faltava em
   `Desktop-Pessoal\Julia\julia-1.10.2\bin` (extraído de `julia.zip`;
   `julia111.zip` está corrompido) — agora `julia --version` OK.
4. **Lean**: toolchain `v4.34.0` + Lake 5.0.0 baixadas via elan; **PATH do usuário**
   atualizado (`.elan\bin`, `julia\bin`).
5. **pysat** (`python-sat`) instalado — dependência de 5 scripts `gk_*` + do
   `fractal_engine`.

### 13.2 Verificações de máquina executadas (N2)

- **`lake build` → VERDE** (`Build completed successfully (4 jobs)`, exatamente 2
  `sorry`s `DDP.lean:628/690`) — idêntico ao registrado no README.
- **PR24 reproduzida**: `python test_allcov_threshold.py` → **EXIT=0**
  (ALL_COV ⇔ δ=0; limiar σ*=maxκ, b*=maxκ+1 em 4 perfis).
- **`gk_lean_bridge.py` REESCRITO (v2)** — o método antigo (grep da saída do lake
  por nomes) nunca encontrava teoremas (JSON stale "False"). Agora usa
  **`#print axioms` via `lake env lean gk_axiom_check.lean`**: os axiomas reais de
  cada teorema são listados e `sorryAx` é detectado. Resultado regenerado em
  `gk_lean_verification.json`: **10/12 PROVED, 2 SORRY (os permanentes por
  natureza), 0 NOT_FOUND, build OK**.

### 13.3 Documentos novos

- **`PLANO_PESQUISA_E_DESENVOLVIMENTO.md`** — plano-mestre: desenvolvimento,
  questões respondidas (T1–T15, DD1–DD14, D1–D6 frontier) vs a responder
  (P0–P4 priorizados) + horizontes H0–H3.
- **`AMBIENTE_E_FERRAMENTAS.md`** — estado das ferramentas, permissões, incidente
  sympy, reidratação.
- **`diagnostico_ambiente.ps1`** — verificação ✅/❌ automatizada (`-Build` inclui
  `lake build`).
- `INDICE.md` indexou os três (e passa a v6.18).

### 13.4 Experimento D4′ — ponte prova→fractal v1 (19/11/2026, caminho D)

**Documento:** `28_PONTE_PROVA_FRACTAL_D4.md` (+ `28_..._referee.md` **r1
RECOMENDADO**) · script `gk_proof_fractal.py` · saídas
`gk_proof_complexity_fractal.json` + `gk_proof_fractal_series.csv`
(seed=20261119, CSV sha256 `92e1ffd3…`, runtime250s).

- **188/188 instâncias UNSAT com provas REAIS**: `implication` (grafo de
  implicações), `php` (buraco do pombo,48→935.504 linhas DRAT), `tau`
  (família τ(g)ᵦ de Krajíček via Tseitin) —DRAT por **Cadical195**
  (Glucose devolvia prova vazia — corrigido); Z3 com `set_param('proof')`
  (corrigido).
- **Métricas validadas** em séries sintéticas antes de medir (ruído→D_H2,07;
  RW1,73; seno1,20) — pegou2 bugs da rodada1 (sinal do Higuchi; janelas R/S
  degeneradas) — validação sintética agora é regra.
- **Resultado:** **D_H separa `php` das demais** (4/4 contrastes confirmatórios
  IC95 exclui0, raw **e** log1p); `implication≈tau` (indistinguíveis).
  **Direção contrária à ingênua:** php é mais *suave* (crescimento exponencial
  determinístico) → leitura corrigida: **separação de regime de crescimento**
  (exponencial vs quase-linear) — refutada "dura=mais fractal".
- **H_C2 (Res vs EF) DEFERIDO** (EF não mensurável; proxy Z3 com caveat).
- **Referee hostile r1:** A1–A8 — resultado autorizado restrito (ver §B do
  referee); pendências v2: anti-quantização, séries τ maiores (k↑, PR10/PR11).

### 13.5 Varredura Q2.4 — fonte Σ₁ (caminho E, 19/11/2026)

**Documento:** `krajicek_ddp/Q2.4_fonte_SIGMA1_K19_KP90.md` (+ referee r1
RECOMENDADO) · fontes obtidas: **KP90 integral** (`fontes/kp90_scan11.pdf`, scan
do autor) e **Pudlák ch.VIII** (`fontes/pudlak_length_1998.pdf`).

- **Pergunta:** a hierarquia de velocidade (K19 caps. 9/17 + KP90) fornece a
  **fonte Σ₁** da Q2.4 (famílias Σ₁ com testemunhas curtas + limites
  superpolinomiais)?
- **Resposta: PARCIAL** — (i) **K19 caps.9/17 NÃO são a fonte** (cap.9 = setup
  `PV/S^i_2/T^i_2`; cap.17 = FI — método proposicional); (ii) **fonte real =
  Pudlák §6–§7**: Thm 6.2.3 `‖Con_T(n)‖_T ≥ n^ε` (T de axiomas NP) + §7.2.2
  speed-up por f provavelmente total → **candidata A** (`Con_T(f(n))`, Δ₀⊆Σ₁,
  sem testemunha); (iii) **KP90** (integral) → **candidata B**: `i-RFN` ∀Σ^b_i
  (Lemma 1.3), `S^{i+1}_2 ⊢ i-RFN(G_i)` (Thm 5.1), equivalências §8 → máquina
  da rota fragmentos.
- **Q2.4 permanece (C)** — pendências **bloqueantes** A1 (convenção de numeral:
  binário vs sucessor decide superpolinomialidade), A2 (T fixado; **PA fora de
  escopo** — não é axiomatização NP), A5 (três modalidades de §4). Nenhum
  limite inferior produzido (era varredura).

### 13.6 Frente C2 — texto exato de [K19 §5.7] + fechamento candidato (caminho C, 19/11/2026)

**Documento:** `krajicek_ddp/C2_K19_5_7_TEXTO_EXATO.md` (+ referee r1) ·
fontes: `garlik_ccc2024.pdf` (LIPIcs, CC-BY) + `kra01_wphp.pdf` (IMPAN) em `fontes/`.

- **Achados:** (i) **regras exatas de `Res(k)` obtidas (A)** — Axiom, ∧-intro,
  Weakening `A⟹A∨B`, Cut `A∨(termo), B∨(¬l₁…¬lⱼ) ⟹ A∨B` (Garlík CCC2024 §2,
  citando **K19 ch5.7**; original **Kra01 Def. 1.1** — R(f)→`Res(k)` com f≡k);
  (ii) **correção de atribuição: "Lema 4.1" é NOSSO** (`C_disjuncao` (B), linha
  283 "não é discutido nas fontes") — nunca houve lema de Krajíček a conferir;
  (iii) `(H-corte)/(H-and)/(H-weakening)` **resolvidos** = regras (A) + escolhas
  de projeção (P) com **passada reversa de demanda** (all-or-nothing);
  (iv) candidato de fechamento de **(O1)–(O4)** com Teorema C2.2′.
- **Referee r1: NÃO RECOMENDADO p/ fechamento, RECOMENDADO como avanço** —
  identificou os **bloqueantes reais**: **(G1) conflito de demandas** entre
  consumidores distintos (política de prioridade não definida) e **(G2) pureza
  em `Res(k)`** (Lema 4.2(2) pressuposto para pivô=termo). C2.2 **segue (C)**.
- **Família alternante (§5):** construção "reflexão + lado espectador
  satisfatível" esboçada **(C)** — script N2 `gk_alternating_family.py`
  (teste da promessa por construção) como próximo passo.

### 13.7 C2 rodada 2 — contraexemplo a (G1) + Teorema C2.2′ (caminho C, 19/11/2026)

**Documento:** `krajicek_ddp/C2_r2_G1_contraexemplo.md` (+ referee r2
RECOMENDADO) · **ferramenta nova:** `gk_c2_projection_sim.py`
(seed `20261119`, `check_soundness` em todo DAG).

- **(G1) RESPONDIDO COM CONTRAEXEMPLO (N2):** refutação `Res(2)` de15 linhas
  **com a promessa puro-respeitadora satisfeita** e `Λ₁` UNSAT (atribuição
  explícita) em que a projeção por subconjunto **falha** (`retenção parcial do
  bloco` — o corte intermediário L10 **consumiu** `{+1}` como pivô) — e a
  análise de demanda mostra que **nenhuma atribuição E válida existe** no DAG
  (r1-A3 confirmado). A resposta `i*=1` existe; a projeção não a extrai.
- **Candidato r1 RETRACTADO** (filtro + passada de demanda).
- **(G2):** pureza das linhas-E **preservada em1602 DAGs válidos** — a falha é
  de retenção, não de pureza.
- **Novo TEOREMA C2.2′ (P):** sob **promessa linha-pura** (toda linha de um só
  lado — exclui enfraquecimento misto, como o contraexemplo),
  `DD_{Res(k)} ∈ P` com extração `O(|Π|·m)` — prova curta por acessibilidade
  (§4; notas r2-A3/A6 aplicadas).
- **Critério-LP (P)** para a família alternante: linha-pura ⟹ via fecha;
  misto ⟹ **esta via** (C2.2/C2.2′) retraída (r2-A6: escopo restrito).
- **Próximo N2:** `gk_alternating_family.py` — teste de pureza linha-a-linha
  nas refutações `Res(2)` de `SAT ∧ R^kREF` (Garlík Thm 1/6).

### 13.8 C2/LP — teste da família alternante: via LP RETRAÍDA (caminho C, 19/11/2026)

**Documento:** `krajicek_ddp/C2_LP_familia_alternante.md` (+ referee RECOMENDADO)
· **ferramenta:** `gk_alternating_family.py` (seed `20261119`; saídas
`_t6_n5`/`_t2_n5`; sha t6 `a26a56fceaad7629…` byte-reprodutível).

- **Candidato `(γ, REF_t(γ))` testado** com codificação de **linhas**
  (exatamente-um por posição; validação de fronteira **REF_5=UNSAT /
  REF_6=SAT** exata para γ de refutação mínima6). **5 bugs** de codificação
  encontrados e corrigidos pela validação (off-by-one, filtro de tautologia,
  AND-vs-OR, pares sem condição de sonsidade, profundidade-vs-linhas).
- **T1:8/100 alternam = exatamente os γ-SAT; 0/92 γ-insat** (t=6 e t=2) →
  **o candidato só alterna pelo lado trivial**; `t` precisa ≥ ref-length
  (ilimitado) → **retraído como construção p-tempo alternante**.
- **T2:0/100 mistas** (48.945 adições) — coerente: γ pequenos têm prova pura
  curta; **Nec** governa os difíceis.
- **Teorema Nec (P):** família alternante + π poli + lado difícil para
  `Res(k)` ⟹ **π impuro** (por C2.2′ + acessibilidade + alternância) →
  **critério-LP = MISTO → RETRAÇÃO da via LP para a rota negativa**.
- **Estado final da linha C:** C2.1 teorema · C2.2′ teorema standalone
  (inaplicável ao reductio) · **C2.2 (promessa fraca) = única via (C)** ·
  C2.3 candidato retrado · rota negativa via LP **fechada**.

### 13.9 Frente N3 — movimento (ii) executado: H-separ (P) + regressão (caminho B, 20/11/2026)

**Documento:** `krajicek_ddp/N3_construction_compactness_chi_top.md` §7
(+ `N3_rodada2_referee.md` RECOMENDADO) · artefatos:
`n3_hsepar_instance.json` → `n3_hsepar_certificate.json`.

- **Acoplamento H-separ × C2 DESACOPLADO:** a projeção que H-separ usa é o
  **Teorema 4.3 (resolução, incondicional)** — o contraexemplo r2/LP afeta
  só o ramo `Res(k)` (C2.2) — **H-separ perde a dependência de (H-corte)**
  e seu mecanismo vira **(P) executável** (`gk_dd_cert.py`,7/7 no CI).
- **Lema de constantes frescas (P)** (§7.3): bound `Σa_j + L` por
  subconjunto finito → instância de Łoś com cardinalidade explícita
  (item1 do checklist §5 ✓).
- **Regressão executável (§7.4):** π misto (enfraquecimento cruza lados)
  → extrator devolve **lado leal,4/7 linhas**, verificador ACEITO;
  lado `χ_⊥` SAT (abstração de tipo consistente — nota r2-A2 no JSON).
- **N3 permanece (C)** — restam exatamente2 bloqueios localizados:
  **(1) lift §2.4** ("(S3)+(S4) produzem χ_⊥?" = H-om) e **(2) Q4/H-χ**
  (externo — follow-up = caminho A). Próximo interno: **Level-2**
  (model-checker finito de `T_S^χ`, checklist item2).

---

## Fase 14 — Integração da linha irmã de sistemas dinâmicos (28/11/2026)

**Extração:** `caos_lyapunov/` (+ `referee_integracao_caos_lyapunov.md`) —
3 repos públicos do autor (auditados com build/teste executados):
`Indecidibilidade-Caos` (`bbc43c7`), `Orbitas-Complexidade-Provas`
(`a93a109`), `Lyapunov-Aritmetica-Limitada` (`d5bcb00`).

### O que foi integrado

- **Eixo A (Caos) — verdes:** `lake build` 7 jobs + `pytest` 26/26
  reproduzidos. **H1 do proxy de Kolmogorov REFUTADA** (fronteira de
  `z²+c` comprime 0,140 vs 3,766 bits/símbolo → consistente com
  Braverman–Yampolsky); **E5: redução halting→bacia 7/7** (Moore 1990);
  **`indecidivel_por_reducao_turing` (T1) provado no kernel** = lema
  `(P)` da vertente, **reaproveitável na linha Gödel**;
  `MATH_CODE_MAP` = padrão mat↔código↔teste (referência p/ o
  `FERRAMENTAS.md` **após** checar sobreposição com claims-lint).
- **Eixo A′ (Lyapunov) — parcial:** F2/F2b/C1/M1 provados no kernel,
  mas **3 flags de integridade** (referee r1): (1) `S2.lean` e
  `Complementar.lean` **não compilam** e estão **fora do `lakefile`**
  (build verde enganoso; o relatório afirma "S2 compila" = falso);
  (2) axioma `S12_collection` **trivialmente provável** (falta
  `∀x≤m`) → claim "H1 teorema em S²₂" **REJEITADA**; (3)
  **`corr(grau,DRAT)=0,00` é estrutural, não empírico**: 180 pontos =
  30 instâncias CNF únicas × 6, e `drat_linhas` vem do glucose sobre o
  CNF (`medir_prova_drat(cnf,N)`) — **o certificado nunca entra na
  medição**; a prova gerada do certificado é calculada e descartada.
  **Proibido citar essa correlação como evidência.**
- **Eixo B (Órbitas) — descartado:** stub de 3 arquivos;
  `Ponte.lean` corrompido (65 `\n` literais, keyword `teorema`,
  H2/H3 "provados" por `trivial` com corr empírica).
- **Não migrado (contaminação de escopo):** §ECCR (resiliência de
  redes `R*<1`) dentro do módulo de lógica.

### Impacto e decisões

1. **Cross-check do doc 34:** `corr(cláusulas,DRAT)=0,96` em **n=30**
   (6 tamanhos de CNF) = **contexto (A)-nc com caveat B2** (relação
   quase tautológica; **não** é evidência que apoie minref vs DRAT);
2. **Nova candidata `(C)`:** família Tseitin de órbitas periódicas
   (com divisores próprios) como benchmark UNSAT/DRAT paralelo ao
   `php` — condicionada a: reimplementação sem glucose de caminho
   fixo, fronteira N primo/composto, brute-force n≤4;
3. **Caveat D4′ registrado:** o "proxy cego" que refutou H1 lá é a
   mesma armadilha dos nossos boxdim/saltos — medem estrutura, não
   "complexidade computacional";
4. Segurança: credenciais varridas = **limpo** (diferente de
   `motor_fractal_rea/`, que tinha PAT); histórico `--depth 1` não
   auditado (registrado).

### Status desta fase

**EXECUTADO — RECOMENDADO r1** (referee hostile interno). Pendências:
revisão de sobreposição MATH_CODE_MAP×claims-lint (B3) antes de tocar
`FERRAMENTAS.md`; reavaliar `corr(grau)` só se o autor corrigir o
`proof_compiler.py` para medir a prova do certificado.

---

## Fase 15 — Auditoria externa do PACOTE + revisão do Teorema 4.3 (29/11/2026)

**Evento:** a **1ª via de auditoria externa (N4 parcial)** do pacote
`auditoria_externa_ddres_GN_2026-11-28` foi recebida e processada
(`CRITICA_EXTERNA_2026-11-29.md`). O auditor: conferiu hash×manifesto
(102 arquivos), leu a prova inteira, rodou os experimentos (3000/3000) e
escreveu **implementação independente** (26.300 + 8.000 provas com asserção
`custo ≤ 2‖Π‖`); **não** compilou Lean e **não** auditou as frentes em
profundidade.

**Veredito:** *"`DD_Res ∈ P` se sustenta, com dois ajustes pequenos"* —
ambos **aplicados ao texto do projeto**:

1. **Passo (3):** `E_s` pode ser cópia (não resolvente) → função
   **representante `r(·)`**; algoritmo parte de `t = r(s)`; premissas já
   reais dispensam atravessar cópias/dedup; passo (4) reescrito com indução
   (linhas alcançáveis ≠ ∅ via pivô). Diff verificado: aplica limpo e
   reproduz o arquivo byte-a-byte (CRLF preservado).
2. **Custo:** tensão `O(|π|·m) × O(|π|²)` **fechada** → **`O(‖Π‖+‖Λ‖)`**
   no modelo RAM (≤ `2‖Π‖`; hash+ponteiro = O(1); sem fator `m` — tabela
   `lado[v]`); TM: polilog — não altera `DD_Res ∈ P`.
3. **Resíduos:**6 arquivos /13 ocorrências processados — **docs vivos
   corrigidos com nota datada; logs de referee com errata no topo
   (corpos preservados como registro histórico)**.

**Validação própria:** `gk_dd_cert_test.py` com **skip gracioso** sem
pysat (correção da alegação "2/7 checks" — com pysat: 7/7 ✓; sem: exit 0 ✓);
**fuzz (pendência E3 do referee) atualizado**: docstring reflete a revisão +
**asserção `custo ≤ 2‖Π‖`** (razão máx ~0,50, 0 violações) + run completo
reexecutado;9 arquivos sincronizados no pacote, resíduos
(`__pycache__`/`_t*.json`) limpos, manifesto SHA-256 regenerado, release
republicada com **tag no commit correto** (fecha a divergência
manifesto×tag apontada pela auditoria).

**Alegação não reproduzida:** "README lista T4.1 como completo" — a única
menção está no contexto **RETRAÍDOS/Não usar**; a string "Teorema 4.1" foi
removida do README em `2b67578` (11/10).

**Pendências abertas (ordenadas):**
1. **F1** (crítico): a leitura do auditor ("não é lacuna"; `i₀ ∈ Log(M′)`
   como comprimento de prefixo, coerente com a resposta de Krajíček) decide
   o status de G–N e da errata — exige conferir `M*,M′ ⊨ L_PV` e
   `m ≤ |α|` **no artigo**; **não tocada nesta rodada**;
2. **Lean sorrys:** L690 (hipótese explícita vs sorry), L628 (enunciado ×
   negação de (ST)), `gk_lean_ppr_lemma.lean` fora dos roots;
3. **Carta:** §"Leitura e impacto" de `CARTA_FINAL_RECEBIDA.md`
   incoerente — corrigir antes de qualquer envio;
4. 2ª via da auditoria: frentes G–N em profundidade + Lean.

**Status de auditoria (R4):** **1ª via RECEBIDA e processada (parcial)** —
**auditoria externa pendente** para escopo restante (frentes/Lean/F1).

---

## Fase 16 — F1 verificado: a "lacuna" não existe (29/11/2026)

**Gatilho:** a auditoria externa (28/11) contestou o F1: *"A lacuna F1 não
parece existir… i₀ é um índice, i₀ < m ≤ |α|; em modelos de PV todo j ≤ |α|
é comprimento (prefixo de α); logo i₀ ∈ Log(M′) = Log(M*) ⊆ M* — confira no
artigo (a) subestruturas L_PV e (b) m ≤ |α|."*

**Verificação contra a fonte primária (`krajicek_ddp/F1_REVISAO_2026-11-29.md`):**

- **(a) ✅ literal:** Problema 2.1 — *"**L_PV-structures** M*, M′: M ⊆ M* ⊆ M′"*
  ⟹ fechamento sob `|·|` ⟹ **`Log(M*) ⊆ M*`** (o passo que o F1 não examinou);
- **(b) ✅ literal:** §1 — *"m is bounded by the size of the formula"*;
  item (2) — *"α is a disjoint disjunction ⋁̇_{i<m} α_i (**m is determined
  by α**)"*;
- **fato decisivo (c):** item (2) — *"Let M be a model (**necessarily
  non-standard**) of S"* → `m` pode ser não-padrão, `i₀` não é numeral
  trivial — o passo "by (7)" é substantivo, e **a resposta do autor de
  12/10 (`i₀ ∈ Log(M′)`) é exatamente o elo**;
- **cadeia fecha:** `i₀ < m ≤ |α|` → `prefix(α,i₀) ∈ M′` → `i₀ ∈ Log(M′)`
  → `(7)` → `Log(M*)` → fechamento → **`i₀ ∈ M*`**. Contraexemplo do F1
  §2.2 **impossível** (todo `j < m ≤ |α|` é comprimento de prefixo).

**Veredito: F1 reclassificado (iii) lacuna → (i) PASSO VÁLIDO**
(expositivamente comprimido no artigo; ressalvas **(C)** r1–r3:
identidade de prefixo em modelos não-padrões não verificada formalmente ·
coding · sentido de "structure").

**Repercussões:**

1. **DD3/INDICE/RELATORIO** atualizados com nota datada (verbatim v4+v5
   continua ✓; a *leitura* de lacuna foi refutada);
2. **Banner de reclassificação** no topo de `F1_verificacao_passo7.md`
   (corpo original preservado como registro da rodada 10/10);
3. **Errata/carta perde o ponto principal** — e a chave já estava no
   repositório desde 12/10 (resposta Q1 registrada como "leitura (A)" para
   M.2, **sem conectar a F1** — lição: propagar respostas do autor por
   todas as frentes afetadas);
4. **Frentes G–N:** nenhum lema é refutado (são resultados próprios), mas a
   motivação muda de "reparar lacuna" para "delimitar reparações";
   Equipe E perde o alvo;
5. **Follow-up Q2–Q4 atualizado:** parágrafo de *confirmação* da leitura de
   F1 (pergunta ao autor, não afirmação) — se ele confirmar, DD3 vira
   "retirado";
6. **Artefatos da carta corrigidos** ("aniversário institucional",
   "revisada INSS", `Log(M')={i_N,…,i₂}` → definição correta).

**Pendências:** (r1) identidade `|prefix_j(α)|=j` em modelos não-padrões —
única rota de reabertura de F1; confirmação do autor no follow-up.

---

## Fase 10 — O que está em aberto (programa δ/𝒢; a Fase 11 tem seus próprios abertos)

> **Caixa PPR — regime de leitura (fixado 12/10/2026, avaliação externa P4):**
> os resultados **PPR-2 "PASSA" (PR17 3/3, PR20 4/4, PR23 20/20), RBT (PR23:
> 10 disparos) e CC-Θ (PR19: 32/32) são VERIFICADOS NO MODELO FINITO ESCOLHIDO**
> — `R_W = 4`, `W_STAR = '00'`, ramos artificiais de 4 bits — e **não** constituem
> evidência de redução entre geradores de provas **reais**. A condição
> `cond_C = (w0_Tp is None)` (teoria posterior cobre tudo ⇒ condição aceita) é
> **propriedade do modelo finito**, não uma redução PPR geral. PPR/RBT/RCS
> permanecem **programa experimental**, não resultado de complexidade.

### Aberto matemático

1. **PPR-Reflection-1:** g_PA ≼_ppr g_{PA+RFN(PA)}? (e a negação)
2. **Hipótese RCS:** o perfil α ↦ δ_{T_α}(Φ,b) contém informação não recuperável do ordinal?
3. **Transferência:** δ_S ≤ δ_T + hipóteses ⟹ g_T ≼_ppr g_S?
4. **ρ_b:** é independente das escolhas de codificação?

### Aberto bibliográfico (após varredura 22/09)

1. ~~δ vs Pudlák/Krajíček?~~ → **busca inicial: NÃO encontrado** (profundizar com especialistas)
2. ~~RBT já existe?~~ → **busca inicial: NÃO encontrado**
3. ρ_b vs Pakhomov–Walsh → **PRÓXIMO mas DISTINTO** — posicionar explicitamente
4. FP-K equivalente publicado? → **ainda não verificado**

### Aberto experimental (pós-PR12/15/16/17/18/19/20/21)

- ~~Correções 01/06/03~~ → **PR12 APLICADAS**
- ~~RCS slow vs fast~~ → **CONFIRMADA + ROBUSTA (13/16)**
- ~~Lean delta_mono~~ → **PR18 PROVADO**; lemma3=axiom
- ~~Lean theorem4/rcs~~ → **PR21 PROVADOS sem sorry**
- ~~`lake build`~~ → **PR22 LIMPO** (Lean 4.34.0; 0 sorry; lemma3=axiom)
- ~~R_w PPR-2~~ → **PR17: 3/3 PASSA** (predicado refinado A∨B∨C)
- ~~R_w em E0–E3~~ → **PR20: 4/4 PASSA** (κ/razão/\|W\|)
- ~~Θ sobre provas de ramos~~ → **PR19: CC-Θ 32/32, polinomial**
- ~~Cond. (B) RBT explícito~~ → **PR23: 10 disparos, 6 puros** (`23_...`)
- **Foundation:** lemma3_con axiom → prova (Prf/pad aritmético)
- **Generalizar (C):** quando ALL_COV é inevitável (σ_T' ≥ max κ)
- **Estender 16:** comparar com Freund–Pakhomov (comprimento vs δ)

---

## Cronologia resumida

| Data | Evento | Mudança de rumo? |
|------|--------|------------------|
| Ago/Set 2026 | Ideia original: ordinal ⟹ escala exponencial | — |
| 22/09/2026 | Auditoria rejeita Teoremas 4-6 | **SIM** — abandona escala exponencial |
| 22/09/2026 | Programa PPR (08): ≼_ppr definido, R1/R2 provados | **SIM** — foco em ordem operacional |
| 22/09/2026 | Núcleo 09: δ, 𝒢, ρ_b, RBT | **SIM** — nível intermediário observável |
| 22/09/2026 | Varredura bib. + 10_EXPERIMENTO | δ/RBT não encontrados; ρ_b ≠ Pakhomov–Walsh |
| 22/09/2026 | **Experimento 10 executado** | RBT=SIM(5/9), R=`suffix0`, δ/T2 confirmados |
| 22/09/2026 | **PPR-3 suffix0: VÁCUO; abandonado** | R real = índices/obrigações |
| 22/09/2026 | **Reimplementação resolução real** | confirma δ/G/RBT; proposicional |
| 22/09/2026 | **Nota 12 posicionamento** | δ/RBT não encontrados; ρ_b≠P–W |
| 22/09/2026 | **Exp.13 slow vs fast** | **RCS CONFIRMADA** (δ_F≠δ_S em α=1) |
| 22/09/2026 | **PR12 correções 01/06/03** | REJEITADOS aplicados; Paper2=histórico |
| 22/09/2026 | **PR16 extensão RCS** | **ROBUSTA 4/4** (κ, razão, \|W\|) |
| 22/09/2026 | **PR15 Lean esqueleto** | defs OK; sorries pendentes |
| 22/09/2026 | **14 R_w design** | suffix0→índices w; não testado |
| 22/09/2026 | **PR17 R_w PPR-2** | predicado refinado; **3/3 PASSA** |
| 22/09/2026 | **PR18 delta_mono** | **PROVADO sem sorry**; lemma3=axiom |
| 22/09/2026 | **PR20 R_w E0–E3** | **4/4 PASSA PPR-2** (κ/razão/\|W\|) |
| 22/09/2026 | **PR19 Θ ramos** | **CC-Θ 32/32**; Θ polinomial |
| 22/09/2026 | **PR21 theorem4/rcs** | **PROVADOS sem sorry**; lake build pendente |
| 22/09/2026 | **PR26 revisão externa** | REJEITADO/orig. provisória aplicados |
| 22/09/2026 | **PR27 Q + bridge + MO** | Q formal; wStarObl; Φw* rota A; MO rascunho |
| **10/10/2026** | **DD_P rodadas A–E** | `DD_Res ∈ P`; Lean DDP compila; ataque 2.1 (E1–E5) |
| **10/10/2026** | **F–G: lacuna + obstrução** | lacuna v4 **e** v5; `Log(M[G])=Log(M)`; `(F-b')` refutado; `2.1→(F-sent)` | **SIM** — reductio |
| **11/10/2026** | **H–I–J: Q-compactness** | no-G; ultrapoderes fora; **Teorema K**; **K-FP′** |
| **11/10/2026** | **L: `¬φ` insatisfatível** | `T_PV+(S4)⊢∀rφ(r)`; **C.3 negativa**; L.4 |
| **11/10/2026** | **M: adversarial decidido** | `m` não-padrão; **`C_{N_s}≡⊥`**; **nota editorial v4** |
| **11/10/2026** | **✅ CARTA ENVIADA a Krajíček (18:14)** | protonmail + karlin; errata + dicotomia + perguntas; aguardando resposta |
| **12/10/2026** | **📨 Resposta PARCIAL de Krajíček (Q1)** | `i₀` = comprimento de elemento de `M'` ∈ `Log(M')` (leitura **(A)**); `CARTA_FINAL_RECEBIDA.md`; propagação (INDICE v6.19) em 19/11 |
| **01/12/2026 (pré-reg, executado 02–03/12)** | **🔬 Pré-registros T2 das séries em b** | dois experimentos **commitados ANTES de qualquer execução (C1)**: **`36_HB3_T2_PREREG.md`** = H_b3 confirmatória (piloto era pós-hoc = A7) em grade nova σ 6032..6071 (S=40, dirn=+1, gate ≥8 pares, seed 20261201, teto 20h) + replicação H_b2R dirn=−1; **`37_GRAY_PREREG.md`** = reindexação Gray das 904 medições da T1 (H_g1 dirn=−1, população fixa 16 σ's, exit3 se divergir, seed 20261202) — executáveis `gk_hb3_t2.py` / `gk_gray_t2.py` reusam a máquina da T1 intacta · **Gray EXECUTADO 02/12: H_g1 CONFIRMADA (−0,175 [−0,239;−0,114], BCa concordante, 15/16) — anti-persistência inerente a `b`, não artefato do lex; R1 aprovado c/5 condições** · **T2 EXECUTADO 03/12 (exit 0): H_b3 PRIMARIA = SEM_DADOS (5/8 pares; α intacto, (C) sem veredito) + H_b1T2 gate não atingido (8/40; censura 78%) + H_b2R SEM_DADOS; 1.128 linhas, ASSERT 0, 0 linhas perdidas (2 exit-1 transientes externos); AMENDMENT 1 (60 h ativas) cumprido ≈32 h; R1 aprovado c/5 condições; lição T3 = cap/levezar/S≥60 em pré-registro novo** | T2: **FECHADO (R1)** · Gray: FECHADO (R1) |
| **30/11/2026 (registrada 01/12)** | **📨 Resposta de Krajíček a Q2–Q4** | **Q2: constantes = sim (A✔)** · **Q3: "(8) não é condição" + condições = sala `M*`/(i)⇒provas/[7]→(ii)+(iii) + característica [7] = não-cofinalidade de `n^c` (A)** · **Q4: Condition 1 = hipótese sobre `M` (A✔)** · **Q1 (`τ_N`) não respondida** · corpo (dicotomia/`P≠NP`, `i₀`) não endereçado · registro+referee: `krajicek_ddp/CARTA_RESPOSTA_Q2Q4_RECEBIDA.md` · INDICE v6.54 |
| **11/10/2026** | **N: refutação interna decidida por redução** | `N1_...` v3 RECOMENDADO (referee 2 rodadas); **N.1** `EF⊢σ_s`⟺`EF⊢Taut(α)`; N.2 (C1′); DD9 |
| **11/10/2026** | **Terceira onda N2/C2/Q2** | **3 entregas RECOMENDADO** (ref. 5/5/3 rodadas): N2 R-α=(∗′) 4-formas + N2.3′ efetivo; C2.1 teorema + C2.2 **programa (O1)–(O5)** + alternância; Q2.1 decidido + `(Q)\|_{Σ₁}`; DD10–DD12; §8 do consolidado |
| **12/10/2026** | **Avaliação externa 2ª onda + resposta** | 5 reservas **aplicadas**: RECOMENDADO=revisão interna; **M.2 condicional a `q`**; **build Lean reproduzido** (4 jobs, 2 sorry); PPR=**modelo finito**; níveis L1/L2/L3 (ponte aberta); **DD13** |
| **12/10/2026** | **Pacote de auditoria externa** | `AUDITORIA_EXTERNA_DDRES_G-N.md` — checklist T4.3 + tabela G–N + não-reivindicado; **auditor externo pendente (DD14)** | — |
| **13/10/2026** | **Frontier F1–F5 + D1–D6 + N3/C2** | motor fractal **5/5 PASS**; **ρ_c=0.706** (não 1/4); sep. não-abeliana p=3.6e-21; Z3 **216/216 ×2**; φ_len 288/288; frentes **N3** (compacidade χ≡⊤) e **C2 (O1)–(O5)** iniciadas | ampliação experimental |
| **19/11/2026** | **Reanálise + restauração do ambiente** | git `safe.directory`; **sympy adulterado→restaurado**; **Julia 1.10.2 restaurada**; toolchain Lean + PATH; pysat; **`lake build` VERDE**; PR24 reproduzida (EXIT=0); **bridge v2 `#print axioms`** (10/12 PROVED, 2 SORRY permanentes, 0 NOT_FOUND); docs **PLANO**/**AMBIENTE**/diagnóstico | retomada |
| **19/11/2026** | **Q1 propagado (INDICE v6.19) + D4′ v1 EXECUTADO** | resposta parcial Krajíček 12/10 em todos os canônicos; **ponte prova→fractal**: 188 UNSAT reais, **D_H separa `php` (4/4 IC exclui0)** = regime de crescimento; referee r1 RECOMENDADO; H_C2 deferido (`28_...`) | — |
| **19/11/2026** | **Q2.4 varrida (caminho E)** | **KP90 integral** + Pudlák §6–§7 obtidos; K19 caps.9/17 = setup/FI (**não** fonte); candidatas A=`Con_T(f(n))` (Thm 6.2.3/§7.2.2) e B=`i-RFN` (KP90); pendências A1/A2/A5; referee r1 (`krajicek_ddp/Q2.4_fonte_SIGMA1_K19_KP90.md`) | — |
| **19/11/2026** | **C2: [K19 5.7] texto exato (caminho C)** | regras `Res(k)` (A) via Garlík CCC2024 §2 + Kra01 Def1.1; **"Lema 4.1"=nosso** (correção de atribuição); projeção c/ demanda (P) + candidato (O1)–(O4); **referee r1: bloqueantes (G1) conflito de demandas + (G2) pureza** (`C2_K19_5_7_TEXTO_EXATO.md`); esboço alternante via reflexão | — |
| **19/11/2026** | **C2 r2: CONTRAEXEMPLO a (G1)** | `gk_c2_projection_sim.py`:15 linhas, promessa OK, Λ₁ UNSAT, projeção falha (bloco consumido); **candidato r1 retraído**; **C2.2′ TEOREMA (P) linha-puro**;1602 DAGs OK; critério-LP p/ alternante; referee r2 RECOMENDADO | — |
| **19/11/2026** | **C2/LP: via LP RETRAÍDA** | `gk_alternating_family.py` (encoder de linhas validado na fronteira5/6;5 bugs corrigidos): candidato `(γ,REF_t)` **0/92 alternam** (só lado SAT) + **Teorema Nec** (lado difícil⟹π impuro) → **critério-LP = MISTO**; C2.2 = única via (C); referee RECOMENDADO (`C2_LP_familia_alternante.md`) | — |
| **20/11/2026** | **N3 rodada2: movimento (ii) EXECUTADO (caminho B)** | H-separ mecanismo **(P) executável** (Teorema 4.3 via `gk_dd_cert`,7/7 CI); acoplamento C2 desacoplado; lema de constantes (P); regressão `n3_hsepar_*` (lado leal4/7, verificado); N3 segue (C) com2 bloqueios localizados (lift §2.4 + Q4); referee r1 RECOMENDADO | — |
| Próximo | ~~Foundation build; rota B; (τ_n,q) concretos~~ → **auditoria externa + resposta do autor; então N3/[K19 5.7]/fonte Σ₁** | — |

---

## Lições aprendidas

1. **Separar teorema, analogia e conjectura** desde o início (Parte 2 / pontos fixos ensinou isso).
2. **Nunca confundir contagem com lower bound** (erro do Teorema 1/4).
3. **b(n)→ω(1) já existe** — sempre verificar rodapés.
4. **Hardness universal é problema aberto** — não assumir.
5. **min_lex não preserva redução** — inclusão de teorias não dá PPR automaticamente.
6. **Buscar nível intermediário** quando o salto direto falha (δ foi esse nível).

---

## Próximo passo (a atualizar)

> Status 19/11/2026 (Fase 13): ambiente **restaurado e verificado**
> (`lake build` verde; bridge v2 regenerando `gk_lean_verification.json` com
> dados reais; PR24 reproduzida). Plano-mestre consolidado em
> **`PLANO_PESQUISA_E_DESENVOLVIMENTO.md`** (horizontes H0–H3) — começar por lá.
> Imediatos: ~~**follow-up Q2–Q4 a Krajíček**~~ **✅ RESPOSTA DE 30/11/2026
> (registrada 01/12) — Q2/Q3/Q4 fechados (A); Q1 (`τ_N`) aberta; encerramento
> = só agradecimento, texto pronto em `CARTA_AGRADENCIMENTO_ENCERRAMENTO.md`
> (envio manual pendente)** ·
> **enviar 1ª via da auditoria externa** (P0.2) · frente **N3** · varredura
> **[K19 5.7] + K19 caps 9/17 + KP90** · experimento **D4′** (ponte prova→fractal).

> **Próximo (PR29+):** **(0a) OBTER AUDITORIA EXTERNA INDEPENDENTE** de
> `DD_Res ∈ P` e das frentes G–N — prioridade nº 1 segundo a avaliação de
> 12/10; dossiê pronto em `krajicek_ddp/AUDITORIA_EXTERNA_DDRES_G-N.md`
> (vias: especialista indicado; resposta de Krajíček; MO **só com
> confirmação**); ~~(0) enviar a nota editorial a Krajíček~~ **✅ FEITO —
> ENVIADA 11/10/2026 18:14** (`CARTA_FINAL_ENVIO.md`; protonmail + karlin);
> **aguardar a resposta do autor** (registrar no dossiê; com o desfecho de **N**:
> se `q` total, a redução N.1 fica firme e **M.2 é teorema**; se par, o trap M.2
> abre e a pergunta cai); (b) rota B: Φw* com padding w* (definability); ~~(c) instâncias (τ_n,q) concretas
> para Q~~ **✅ FEITO (Q2, DD12)** — Q2.1 decidido (full-range inócuo), Q2.2 =
> `(Q)|_{Σ₁}` corrigida; **resta a fonte Σ₁ (C)**: revisar K19 caps. 9/17 + KP90
> (hierarquia de velocidade / `IΣ_k`) — só então limite inferior; (d) MathOverflow
> post **só com confirmação**; ~~(e) residuais N: R-α e R-β~~ **✅ FEITO (N2, DD10)**
> — R-α = (∗′) → **frente nova `N3`** (construção por compacidade + canto χ≡⊤);
> R-β: compressão necessária≠suficiente, montagem particular **(C)**;
> **(f) C2 (DD11)**: obrigações (O1)–(O5) do programa `DD_{Res(k)}` — exige o
> texto exato de [K19 5.7]/Lema 4.1; **(g)** atacar a família **alternante**
> (C2.3) via reflexão com lado "espectador"; **(h)** compilação Lean reproduzível
> em instalação limpa = **✅ instruções no `README.md`** + reprodução de 12/10
> (4 jobs; 2 sorry em DDP.lean 628/690). ~~`lake build` Foundation/FoundationBridge~~
> **FEITO — VERDE 0 sorry** (cache FFL `ffl`, 1239 jobs); ~~Q formal~~,
> ~~bridge δ Core~~, ~~Φw* rota A~~, ~~rascunho MO~~ **FEITOS** (PR27).

---

**Este documento deve ser atualizado a cada novo resultado, mudança de rumo ou descoberta bibliográfica.**
