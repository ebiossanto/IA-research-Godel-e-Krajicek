# PLANO DE PESQUISA E DESENVOLVIMENTO — Gödel · Krajíček · Sistemas Complexos

**Data:** 19/11/2026 · **Última atualização:** 02/12/2026 · **Autor:** Euzebio Soares (ebiossanto)
**Propósito:** documento-mestre único que (1) resume o desenvolvimento do trabalho,
(2) lista as **questões respondidas** e as **a responder**, (3) organiza o **plano de
P&D** priorizado, e (4) aponta o estado do ambiente (detalhes em
`AMBIENTE_E_FERRAMENTAS.md`).

> **Taxonomia obrigatória (AGENTS.md §2):** todo item é classificado **(A)** literatura,
> **(P)** próprio, **(C)** conjectura. **"RECOMENDADO" = revisão interna (referee
> hostile), NÃO é peer review.** Nenhum item é lower bound; a ponte L2→L3
> (modelos não-padrão → complexidade) está **aberta**.
>
> **Documento canônico de índice:** [`INDICE.md`](INDICE.md) · **histórico vivo:**
> [`EVOLUCAO_PROJETO.md`](EVOLUCAO_PROJETO.md) · **consolidação DD_P:**
> [`krajicek_ddp/RELATORIO_CONSOLIDADO.md`](krajicek_ddp/RELATORIO_CONSOLIDADO.md).
> Este plano **não duplica** esses documentos — sintetiza, prioriza e aponta.

---

## 1. Mapa do programa (visão única)

| Eixo | Pergunta central | Estado | Documento-síntese |
|---|---|---|---|
| **Eixo 1 — Espectro de Reflexão (set/2026)** | Como evolui o déficit de cobertura diagonal δ_{T_α}(Φ,b) numa hierarquia de reflexão? | **Núcleo ativo** — T9–T15 provados; abertos R3/RCS/transferência | `09_...` (núcleo), `08_...` (PPR) |
| **Eixo 2 — Campanha DD_P (out/2026)** | A prova do Problema 2.1/Teorema 3–4 de Krajíček (arXiv:2506.20221) fecha? | **Lacuna confirmada em v4+v5; carta ENVIADA 11/10; aguardando autor; auditoria externa pendente** | `krajicek_ddp/RELATORIO_CONSOLIDADO.md` |
| **Eixo 3 — FCT / Motor Fractal (out/2026)** | Obstruções algébricas → latência de cauda em filas; métricas fractais de séries | **5/5 PASS; 6 descobertas D1–D6 geradas (13/10)** | `ONDE_ESTAMOS_E_PROXIMOS_PASSOS.md`, `DESCOBERTAS_FRONTIER_2026-10-13.md` |

**Método comum (AGENTS.md §3):** triangulação **Simbólico (Z3/SymPy) → Numérico
(Julia/Python) → Formal (Lean 4)**, com *referee hostile* interno por entrega e
honestidade de escopo (nível Ten-Proofs N0–N4).

---

## 2. Desenvolvimento — síntese cronológica

| Fase | Data | O que aconteceu | Mudança de rumo? |
|---|---|---|---|
| 1 | Ago–Set/2026 | Ideia original: "ordinal ⟹ escala exponencial de provas" | — |
| 2 | 22/09/2026 | Auditoria rejeita Teoremas 4–6 (D1–D6 retraídos) | **SIM** — abandona escala exponencial |
| 3 | 22/09/2026 | Programa PPR (`08`): ≼_ppr, Lemas 7.1–7.2, transferência | **SIM** — foco em ordem operacional |
| 4 | 22/09/2026 | Núcleo `09`: δ, 𝒢, ρ_b, RBT — nível intermediário observável | **SIM** — núcleo atual |
| 5–10 | 22/09–12/10/2026 | Experimentos 10/13, RCS confirmada+robusta, PPR-2/CC-Θ, Lean PR15–PR27, revisões externas | evolução incremental |
| 11 | 10–12/10/2026 | **Campanha DD_P** — frentes A–N + N2/C2/Q2; lacuna verbatim; Teorema K; `C_{N_s}≡⊥` (cond.); nota editorial **ENVIADA 11/10 18:14** → **resposta parcial 12/10 (ponto `i₀`: `i₀` ∈ `Log(M')`; Q2–Q4 depois respondidos em 30/11)** | **SIM** — foco no Problema 2.1 |
| 12 | 13/10/2026 | **Frontier/FCT** — motor fractal 5/5; descobertas D1–D6; frentes N3/C2-O1-O5 iniciadas; commits `317886d`…`f12e324` | ampliação experimental |
| 13 | **19/11/2026** | Reanálise + **restauração do ambiente** (ver §6): Git, sympy, Julia, Lean, PATH; `lake build` **VERDE** reproduzido | — |
| 13.9–13.11 | **20–27/11/2026** | Frente N3 movimento (ii) H-separ; via LP da família alternante **retraída** (Teorema Nec); **docs 34** (τ k↑: H_t1 89,4% confirmada, H_t2 refutada) e **35** (séries em b: **H_b2 anti-persistência confirmada**); linter prosa×Lean P1–P10 (ciclo DDP r1–r5); rotina **pequalnp** instituída (AGENTS §4); varreduras `openai_math`/`varredura_web` | evolução + **infraestrutura de rotina** |
| 14 | **28/11/2026** | **Dia das integrações de repositórios:** 6 fontes externas extraídas com proveniência+referee (`motor_fractal_rea`, `lab_sistemas_complexos`, `transicao_dupla` → **D1 corrigido**, `espectro_limiares`, `openai_math`, **`caos_lyapunov`** = 3 repos da linha irmã dinâmica); PAT exposto removido do repo público; `varredura.py` corrigido (8/24→24/24); **INDICE v6.47, EVOLUCAO Fase 14**; referee `caos_lyapunov` achou **correlação estruturalmente cega** no repo irmão | **documentação das lacunas FECHADA** |

**Lacunas de documentação:** ~~`INDICE.md` v6.17 / `EVOLUCAO` Fase 11.8~~ →
**FECHADO** (INDICE **v6.47** + EVOLUCAO **Fase 14** em 28/11). **Resta:**
sincronizar `CONTRIBUICOES_DO_PROJETO.md` e este plano com docs 34/35 +
integrações (feito nesta atualização de 28/11).

---

## 3. Questões RESPONDIDAS (estado honesto)

### 3.1 Teoremas e proposições provados (Eixo 1)

| # | Resultado | Status |
|---|---|---|
| T1 | Completude da lógica proposicional | **(A)** clássico |
| T2/T4/T9–T13 | Pontos fixos↔status; δ monotônico (Teo. 2); telescoping 𝒢; Lema 3 Φ↔Con(T); Teo. 4 δ_T=1→δ_T'=0 | **(P)** provados, elementares/sob hipóteses |
| T3/T5/T6/T7 | Deutsch; Choquet-Bruhat–Geroch; Markov; Tarski | **(A)** clássicos |
| T14/T15 | ≼_ppr é pré-ordem; transferência de hardness | **(P)** provados |
| Lema 3 / `(C)` | `lemma3_con` **PROVADO** em Lean; `allCovered ⇔ δ=0` (limiar maxκ) | **(P)** — PR24, `lake build` verde |

### 3.2 Experimentos e verificações de máquina (nível N2)

| Item | Resultado |
|---|---|
| Exp. 10 + reimplementação | δ 4→0, 𝒢=4, RBT=SIM, Con(T₀)=F / Con(T₁)=T — **proposicional** |
| RCS slow vs fast (Exp. 13 + PR16) | **CONFIRMADA e ROBUSTA 4/4** (κ, razão, \|W\|) |
| PPR-2 de R_w (PR17/PR20/PR23) | **PASSA** 3/3, 4/4, 20/20 (modelo finito escolhido — ver Caixa PPR) |
| CC-Θ sobre provas de ramos (PR19) | **32/32**, cota polinomial \|Θ(π)\|=\|π\|+O(log\|W\|) |
| Lean `Core.lean` | `delta_mono`, `theorem4_strict`, `rcs_exists` **provados sem sorry**; build verde |
| `DDP.lean` (campanha) | compila — 2 `sorry`s **permanentes por natureza** (628/690) |
| `FoundationBridge` | rota A `GodelSecond.lean` — build **VERDE 0 sorry** |
| Z3 real (12–13/10) | PPR-3 **216/216**, DRAT **216/216**, hardness `s_Res=21.2` vs `s_EF=17.0` |
| Cadeia ordinal ω | `T_ω=PA+RFN^ω`, δ→0 uniforme — convergência SIM |
| Motor fractal (FCT) | **5/5 PASS**; 24 records; **19/11: `lake build` reproduzido (4 jobs)** |
| **τ k↑ (doc 34, 26/11)** | **H_t1 CONFIRMADA 118/132 = 89,4%** · H_t2 REFUTADA (0/2) com leitura dupla · **ASSERT 0/396** · lacuna `drat−minref` 1,79→3,47→4,49 ((P) descritivo) |
| **Séries em b (doc 35, 27/11)** | **H_b2 CONFIRMADA: minref(lex b) ANTI-PERSISTENTE** (D=−0,243, 14/16 σ's, n=16) · H_b1 16/32 · H_b3 candidata (C) · **ASSERT 0/904** |
| **Integrações 28/11 + rotina diária** | 6 fontes extraídas com referee; `varredura.py` 24/24; **Note 2** do pequalnp detectado no mesmo dia |
| **Referee `caos_lyapunov` (28/11)** | **`corr(grau,DRAT)=0,00` refutada como evidência** — 180 pts = 30 instâncias ×6, medição não usa o certificado (achado (P) nosso sobre dado alheio) |

### 3.3 Campanha DD_P (Eixo 2) — DD1–DD14

| # | Resultado | Status |
|---|---|---|
| DD1 | Teoremas exatos do artigo + 3 correções de enunciado | **(A/P)** VERIFICADO |
| DD2 | **`DD_Res ∈ P`** com refutação pura ≤ \|π\| (3000/3000) | **(P)** RECOMENDADO — **auditoria externa pendente** |
| DD3 | Lacuna do passo (5) **verbatim em v4 e v5** | **(P)** RECOMENDADO |
| DD4 | `Log(M[G])=Log(M)`; `(F-b')` refutado; obstrução ZFC | **(P)** RECOMENDADO |
| DD5 | **Teorema K** (coleção interna impossível); K-FP′ | **(P)** RECOMENDADO |
| DD6 | `T_PV+(S4) ⊢ ∀rφ(r)`; C.3 negativa | **(P)** RECOMENDADO |
| DD7 | Canto adversarial: `C_{N_s}≡⊥` | **(P)** **CONDICIONAL a `q` total (Q1 da carta)** |
| DD8 | **Nota editorial ENVIADA 11/10/2026 18:14** | ✅ — **📨 respostas 12/10 (ponto `i₀`) e 30/11 (Q2–Q4 fechados)**; Q1 (`τ_N`) aberta |
| DD9/DD10 | Refutação interna reduzida a `EF⊢Taut(α)`; residuais R-α/R-β | **(P)** RECOMENDADO |
| DD11 | `DD_{Res(k)}`: C2.1 teorema; C2.2 = programa (O1)–(O5) | **(P)** PARCIAL |
| DD12 | Instâncias `(τ_n,q)`: Q2.1 decidido; `(Q)\|_{Σ₁}` vale | **(P)** RECOMENDADO |
| DD13/DD14 | Avaliação externa 2ª onda aplicada; **pacote de auditoria pronto** | ✅ |

### 3.4 Descobertas Frontier/FCT (13/10/2026, nível N2)

| # | Descoberta | Status |
|---|---|---|
| D1 | `ρ_c = 0.706` (não 0.25) — quantização do PFA refutada/enhancada | **(C) testada** — dado novo commitado |
| D2 | Separação não-abeliana via H: `p = 3.6e-21` | **(C) testada** |
| D4 | `H = 0.307` (fractalidade de prova) | **(C) testada** |
| D5 | Série ω **persistente** (H alto) | **(C) testada** |
| D6 | Ruído/observador **piora** a métrica | **(C) testada** |

> **Os resultados retraídos D1–D6 do Eixo 1 (tabela `DESCARTADOS` do `INDICE.md`)
> continuam retraídos — não confundir com as descobertas D1–D6 Frontier de 13/10.**

---

## 4. Questões A RESPONDER (priorizadas)

### P0 — bloqueios externos (não dependem de nós)

| # | Questão | Bloqueia | Via |
|---|---|---|---|
| **P0.1a** | ✅ **Q1 RESPONDIDO (12/10/2026):** `i₀` é comprimento de elemento de `M'` → `i₀ ∈ Log(M')` (leitura **(A)**) | remove o "blocked on Q1" de **M.2** (leitura (P) do dossiê) e fecha o escopo de **N** via (A); Q2–Q4 seguem decidindo leitura (i)/(iii), convenção de código e Condition 1 | `CARTA_FINAL_RECEBIDA.md` (e-mail de 12/10/2026 14:48 UTC) |
| **P0.1b** | ✅ **Q2–Q4 RESPONDIDOS (30/11/2026, registrada 01/12):** constantes = **sim (A✔)** (condiciona a leitura do Lema (iv)/C2); `(8)` **não é condição** + leituras (i)–(iii) as impressas ([7] → (ii)+(iii)); Condition 1 = **hipótese sobre `M`** → `krajicek_ddp/CARTA_RESPOSTA_Q2Q4_RECEBIDA.md`. **Resta Q1 da carta (semântica de `τ_N`)** → mantém `M.2` condicional; "divergência hip/container H3" = internas (C), nunca enviadas; encerramento = **só agradecimento (decidido 01/12; `krajicek_ddp/CARTA_AGRADENCIMENTO_ENCERRAMENTO.md`, envio manual pendente)** |
| **P0.2** | **Auditoria externa independente** de `DD_Res ∈ P` e frentes G–N | credibilidade (N4 Ten-Proofs); prioridade nº 1 da avaliação 12/10 | dossiê pronto: `krajicek_ddp/AUDITORIA_EXTERNA_DDRES_G-N.md` |

### P1 — frentes internas em andamento (próximo passo ativo)

| # | Questão | Status atual | Próximo passo concreto |
|---|---|---|---|
| **P1.1** | **N3:** construir `(∗′)` por compacidade (canto `χ≡⊤`) | **rodada2 (20/11): movimento (ii) EXECUTADO** — H-separ mecanismo **(P) executável** (`gk_dd_cert`), acoplamento C2 desacoplado, lema de constantes (P), regressão `n3_hsepar_*` commitada; **restam: lift §2.4 ((C): (S3)+(S4) produzem χ_⊥?) + Q4/H-χ (externo)** | `krajicek_ddp/N3_construction_compactness_chi_top.md` §7 |
| **P1.2** | **C2:** fechar o algoritmo `DD_{Res(k)}` — obrigações **(O1)–(O5)** | **r2 (19/11): (G1) CONTRAEXEMPLO verificado** (candidato r1 retraído) → **C2.2′ TEOREMA (P) linha-puro**; ~~critério-LP~~ **EXECUTADO e RETRAÍDO (19/11, P1.3)** → **C2.2 (promessa fraca) = única via `(C)` restante**; texto exato [K19 5.7] obtido | atacar C2.2 com as regras de `Res(k)` (Garlík CCC2024 §2) — `krajicek_ddp/C2_r2_G1_contraexemplo.md`, `C2_K19_5_7_TEXTO_EXATO.md` |
| **P1.3** | **C2.3:** família **alternante** (exatamente 1 lado insat, alternando com γ) | **TESTE LP EXECUTADO (19/11)** — `(C)` → **RETRAÇÕES**: candidato `(γ,REF_t)` não alterna p/ t poli (0/92) + **Nec** (lado difícil ⟹ π impuro) → **via LP retraída p/ rota negativa**; via C2.2 (promessa fraca) permanece (C) | `krajicek_ddp/C2_LP_familia_alternante.md` (+referee), `gk_alternating_family.py` |
| **P1.4** | **Q2.4:** fonte **Σ₁** para a hierarquia de velocidade | ✅ **VARREDURA EXECUTADA (19/11)** — `(C)` → **candidatas A/B qualificadas** (`Q2.4_fonte_SIGMA1_K19_KP90.md` + referee r1); K19 caps.9/17 = setup/FI; fonte real = Pudlák §6–§7; **pendências A1/A2/A5 bloqueiam o 1º limite inferior** |
| **P1.5** | **Rota B:** Φw* com padding w* (definability + FGH) | aberta | `FoundationBridge/` — especificar Φ e provar pad-Prf |

### P2 — programa δ/𝒢 (Eixo 1, matemática pura)

| # | Questão | Status |
|---|---|---|
| P2.1 | **PR1/R3:** `g_PA ≼_ppr g_{PA+RFN(PA)}?` | ABERTO (R1/R2 provados) |
| P2.2 | **PR4/RCS:** perfil α↦δ contém informação não-ordinal? | hipótese falsificável — RCS confirmada no modelo; generalização aberta |
| P2.3 | **PR6:** transferência `δ_S ≤ δ_T ⟹ g_T ≼_ppr g_S?` | ABERTO |
| P2.4 | **PR5:** `ρ_b` independente de codificação? | ABERTO (posicionar vs Pakhomov–Walsh) |
| P2.5 | **PR10/PR11:** R não-vácuo geral; Θ polinomial CC-Θ em PA | aberto no modelo real (finições: 32/32 no modelo) |
| P2.6 | **PR13/PR14:** prova formal Φ_PA↔Con(PA); iteração T_k com mesma Φ | planos em `09 §35–36` |

### P3 — FCT / experimentos (Eixo 3)

| # | Experimento (ver `ONDE_ESTAMOS` §5) | Critério |
|---|---|---|
| P3.1 | **D1′** quantização PFA: varrer m∈{2..7}, n∈{4,8,16}, bootstrap de ρ_c empírico | coincidir com 1/4? → dado `gk_fractal_phase_transition.csv` |
| P3.2 | **D2′** detector ordem de grupo (abeliano vs não) via cross-validation | acurácia + β, ρ |
| P3.3 | **D3′** predição de colapso em `cpu_timeseries` reais | H ajustado vs colapso 24h seguintes |
| P3.4 | **D4′** ponte prova→fractal | ✅ **LINHA COMPLETA v1→r6 + doc 34 + doc 35 (26–27/11)** — `saltos` **3/3 Bonferroni em 4 rodadas**, boxdim **6/6**, método percentil-estratificado calibrado, MDE 0,014–0,042, **0 asserts** (396+904); ~~próximos: H_b3 pré-registrada, código Gray~~ **docs 36/37 AMBOS EXECUTADOS: Gray 02/12 (H_g1 CONFIRMADA) · T2 03/12 (H_b3 = SEM_DADOS, 5/8 pares; gate viabilidade não atingido por censura 78%; (C) sem veredito; lição p/ T3 = cap/levezar/S≥60 em pré-registro novo)**; nota de cancelamento; **H_C2 (EF) deferido** |
| P3.5 | **D5′** perfil fractal da cadeia ω (η_n → H) | H→1 (persistência transfinite)? |
| P3.6 | Validar `P₉₉ = P^ideal(1+ρ/(1−ρ)·p²)` contra telemetria real | erro relativo |

### P4 — metaciência e divulgação

| # | Item | Regra |
|---|---|---|
| P4.1 | ~~Atualizar `INDICE.md`~~ ✅ **FEITO — v6.47** (28/11: frontier/Z3/DRAT/ω/N3/C2 + 6 fontes externas indexadas) | gap de `ONDE_ESTAMOS` §2.4 **fechado** |
| P4.2 | ~~Atualizar `EVOLUCAO_PROJETO.md`~~ ✅ **FEITO — Fases 12–14** (28/11) | idem |
| P4.3 | ~~Regenerar `gk_lean_bridge.py`~~ ✅ **FEITO (19/11)** — v2 `#print axioms`; JSON com dados reais (build verde, 2 sorry documentados) | verificar stale em toda troca de toolchain |
| P4.4 | MathOverflow — **só com confirmação do autor** | rascunho `27_MATHOVERFLOW_PERGUNTA.md` |
| P4.5 | Busca bibliográfica especializada de δ/RBT/ρ_b/FP-K | antes de qualquer claim de novidade |
| P4.6 | Publicar apenas com resultado formal verificado + auditoria externa | `CONTINUIDADE` §6.4 |
| P4.7 | ~~Sincronizar `CONTRIBUICOES` + `PLANO`~~ ✅ **FEITO em 28/11** (docs 34/35 + integrações incorporados) | era o gap P3 #12 |
| P4.8 | **Revisão de sobreposição `MATH_CODE_MAP` × claims-lint** antes de adotar o padrão no `FERRAMENTAS.md` | pendência B3 do referee `caos_lyapunov` |

---

## 5. Plano de P&D — horizontes

### H0 — Imediato (esta semana, alto sinal/baixo custo)

1. ✅ **Ambiente restaurado** (19/11): Git (safe.directory), sympy (adulterado→oficial),
   Julia 1.10.2, Lean 4.34/Lake, PATH, pysat — ver `AMBIENTE_E_FERRAMENTAS.md`.
2. ✅ **`lake build` reproduzido** (4 jobs, 2 sorry documentados).
3. ~~Verificar resposta de Krajíček~~ ✅ **propagado em 19/11** (P0.1a) e
   **atualizado 01/12/2026**: **resposta de 30/11 fecha P0.1b (Q2–Q4)**
   (`CARTA_RESPOSTA_Q2Q4_RECEBIDA.md`); **Q1 da carta (`τ_N`) segue aberta** —
   (Q1 da carta (`τ_N`) segue aberta) — **decidido 01/12: só agradecimento**
   (`krajicek_ddp/CARTA_AGRADENCIMENTO_ENCERRAMENTO.md`, envio manual pendente).
4. ~~Fechar lacunas de documentação~~ ✅ **FECHADO em 28/11:** INDICE
   **v6.47**, EVOLUCAO **Fase 14**, `CONTRIBUICOES` + `PLANO`
   sincronizados (docs 34/35 + 6 integrações).
5. ~~Regenerar `gk_lean_bridge.py`~~ ✅ **FEITO (19/11, P4.3).**
6. ✅ **Commit seletivo** — 12 commits de 28/11 (varredura/integrações
   separados de pesquisa); working tree limpo.
7. **NOVO — rotina diária ativa:** `pequalnp/varredura.py` no início de
   cada sessão (2ª execução de 28/11 pegou **Note 2** +
   `L-pcx-176/183/472`).

### H1 — Curto prazo (1–3 semanas)

8. **Enviar 1ª via da auditoria externa** (P0.2) — parar de acumular conjecturas
   (determinação da avaliação 12/10: *obter auditoria, não adicionar resultados*).
9. **Follow-up Q2–Q4 a Krajíček** (P0.1b) — curto, 3 perguntas.
10. **Frente N3** — lift §2.4 ((C): (S3)+(S4) produzem χ_⊥?) + Level-2
    model-checker de `T_S^χ` (P1.1).
11. ~~Varredura [K19 5.7] + K19 caps 9/17 + KP90 (P1.2/P1.4)~~ — **P1.4 FEITO
    em 19/11** (`Q2.4_fonte_SIGMA1_K19_KP90.md`: candidatas A/B, K19 caps.9/17 =
    setup/FI); **P1.2 TEXTO EXATO OBTIDO em 19/11** (`C2_K19_5_7_TEXTO_EXATO.md`:
    regras de `Res(k)` via Garlík CCC2024 §2) — **resta C2.2 via promessa
    fraca (única via `(C)`)**.
12. ~~Rodar D4′~~ ✅ **v1–r6 + doc 34 + doc 35 FEITOS** — linha
    **consolidada**; **próximos da linha:** (a) **H_b3 → ✅ EXECUTADA
    03/12 (`36_HB3_T2_PREREG.md` + `_referee.md`: exit 0, grade
    40/40/1.128 linhas; **H_b3 = SEM_DADOS (5/8 pares, α intacto, (C)
    sem veredito)** + gate viabilidade não atingido (8/40, censura
    78%) → **lição T3: cap/levezar/S≥60 em pré-registro novo**; R1
    aprovado c/5 condições)**; (b) série em **código Gray → ✅ EXECUTADA
    02/12 (`37_GRAY_PREREG.md`: H_g1 CONFIRMADA −0,175 [−0,239;−0,114],
    anti-persistência inerente a `b`, R1 aprovado c/5 condições)**;
    (c) nota
    interpretativa (alternância cancela em média → médias planas do doc 34);
    monitorar z0/flags %exato; **H_C2 (EF) permanece deferido**.
13. **Revisão B3** — sobreposição `MATH_CODE_MAP`×claims-lint antes de
    tocar `FERRAMENTAS.md` (P4.8).

### H2 — Médio prazo (1–3 meses)

14. Fechar **C2.2** (promessa fraca = única via `(C)`; O1–O5) — a família
    alternante já foi **fechada/retraída** (P1.3).
15. **Rota B** Φw* (P1.5) + avançar Foundation/Mathlib.
16. Datasets institucionais do motor fractal (Bridge/Bullwhip/Nonabelian/Stochastic/Entropy)
    + validação P₉₉ (P3.6); testes D1′ (`ρ*=1/16`, `ρ_{1/2}=1/4` com a leitura
    corrigida do `transicao_dupla/`).
17. Busca bibliográfica de novidade (P4.5); só então rascunho de submissão.
    **Condicionada (C) de `caos_lyapunov`:** benchmark Tseitin de órbitas
    (3 condições do referee B4) — só após B3/P4.8.

### H3 — Largo prazo (3–6+ meses)

18. Responder às frentes P2 (R3, transferência, ρ_b, RCS generalizada) — exigem PA real
    ou novo modelo.
19. Submissão condicionada: auditoria externa ✓ + resultado formal verificado ✓.
20. Manter cadência de *referee hostile* interno por entrega (invariante do método)
    + rotina diária pequalnp (AGENTS §4).

### Critérios de sucesso por entrega (Ten-Proofs)

Toda entrega nova deve nascer com **N0 proposição → N1 prova escrita → N2 verificação
de máquina → N3 meta-verificação → N4 externa**; nível não executado = `pending`.

---

## 6. Ambiente — resumo (detalhe em `AMBIENTE_E_FERRAMENTAS.md`)

| Ferramenta | Estado (19/11/2026; reconfirmado 28/11) | Nota |
|---|---|---|
| Git 2.56 | ✅ | `safe.directory` **corrigido em 19/11**; remoto = GitHub oficial |
| Python 3.15.2 | ✅ | z3 5.4.1, sympy 1.14.0 (**restaurado**), numpy/pandas/scipy/matplotlib, psutil, **pysat**; 28/11: `pytest` 26/26 reproduzido em clone externo |
| Julia 1.10.2 | ✅ | restaurada em 19/11; no PATH |
| Lean 4.34 + elan + Lake 5.0 | ✅ | toolchain 4.34 (projeto) + **4.35 baixada em 28/11** (requisito dos repos externos); `lake build` verde |
| Node 22.23 / GitHub CLI / choco | ✅ | presentes |
| winget | ❌ indisponível | usar **choco** ou zips manuais |
| cvc5, LTspice, FreeFEM, Sage, GeoGebra | ❌ não instalados | **opcionais** (FCT/hardware) — instalar sob demanda |
| Junction `C:\Lab` | desnecessária | caminho atual é ASCII puro (sem acentos) |

**Permissões:** apenas ajustes de **PATH/usuário** foram necessários (sem admin);
Git configurado com exceção de diretório seguro.

---

## 7. Disciplina de pesquisa (invariantes — não violar)

1. **Não** apresentar Z3/PPR-3 como lower bound de complexidade de provas (verifica a *tradução*, não a ausência de prova curta).
2. **Não** chamar RECOMENDADO de peer review; **não** tratar M.2 como incondicional.
3. **Não** empurrar o motor fractal para claims de complexidade computacional.
4. **Não** committar experimentos sem seed+hash+comando.
5. **Não** usar os resultados retraídos D1–D6 do Eixo 1; manter banners de retração.
6. **Não** adicionar conjecturas novas sem necessidade (determinação da avaliação externa);
   priorizar **auditoria externa**.
7. Toda descoberta nova entra **aditivamente** — não alterar a essência dos resultados existentes.

---

## 8. Referências obrigatórias (recorte — lista completa em `INDICE.md`)

1. Krajíček, J. (2025). *A Proof Complexity Conjecture and the Incompleteness Theorem.* JSL 90(3).
2. Krajíček, J. (2025). *Proof Complexity Generators.* Cambridge UP (LMS LN 497).
3. Krajíček, J. (2026). *On NP∩coNP proof complexity generators.* arXiv:2506.20221 — **alvo da campanha DD_P**.
4. Beklemishev, L.D. (2005). *Reflection principles and provability algebras.* RMS 60(2).
5. Freund & Pakhomov (2020). *Short proofs for slow consistency.* NDJFL 61(1).

---

*Documento vivo — atualizar a cada mudança de horizonte. Índice canônico:
`INDICE.md`. **Última sincronização: 28/11/2026** (v6.47 — cobre docs 34/35,
Fase 14, 6 integrações de fontes e a rotina diária pequalnp).*
