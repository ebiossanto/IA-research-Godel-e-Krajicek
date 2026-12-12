# Relatório consolidado — Equipe multidisciplinar sobre o problema DD_P de Krajíček

**Fonte primária:** Jan Krajíček, *On NP∩coNP proof complexity generators*,
arXiv:2506.20221 (v4, 23 Mar 2026 — https://arxiv.org/html/2506.20221v4;
**v5/LMCS 22(2:14)2026** — https://arxiv.org/html/2506.20221v5).
**Numeração:** o "Teorema 4" da v4 é o **Teorema 3** na v5/LMCS (`G_CONTEXTO_FORCING.md` §1.1);
a lacuna está em **ambas** as versões.
**Data do relatório:** 10–12 Out 2026 (atualizado com a terceira onda N2/C2/Q2 + avaliação externa de 12/10 — §9).
**Equipes/frentes:** A (teoria exata), B (Lean 4), C (casos/disjunção viável), D (geradores),
E (ataque ao Problema 2.1); **segunda onda:** F (verificação do passo 7/5), G (forcing/`Log`),
H (coleção/refutação), I (Q-compactness), J (`M_0`/ponto fixo), L (`¬φ`), M (canto adversarial),
Nota editorial.

> **§0. Nota de status (padrão fixado em 12/10/2026 — ver §9).** Todo veredito
> "**RECOMENDADO**" deste relatório significa: **aprovado por rodada interna de
> crítica estruturada (referee hostile interno; logs `*_referee.md`)** — **não**
> equivale a peer review nem a validação pela comunidade. Os resultados **(P)** de
> K, L, M, N são **argumentos próprios condicionais** (os condicionais estão em
> cada frente). **Nenhum** item deste relatório é um lower bound computacional;
> a ponte L2→L3 está **aberta** (§9.1). A auditoria **externa** de `DD_Res ∈ P` e
> das frentes G–N está **pendente** — dossiê pronto em
> `AUDITORIA_EXTERNA_DDRES_G-N.md`.

Entregáveis individuais (não duplicar aqui; este relatório só consolida):

| Equipe/Frente | Arquivo |
|---|---|
| Contexto | `krajicek_ddp/CONTEXTO_COMUM.md` |
| A — teoria | `krajicek_ddp/A_teoremas_exatos.md` |
| B — Lean 4 | `lean4/Gothic_Generators/DDP.lean`, `DDP_Experiments.lean`, `krajicek_ddp/B_lean_relatorio.md` |
| C — casos | `krajicek_ddp/C_disjuncao_viavel.md`, `krajicek_ddp/experimentos_disjuncao.py` |
| D — geradores | `krajicek_ddp/D_geradores_consequencias.md` |
| E — ataque | `krajicek_ddp/E_ataque_problema21.md` |
| F — verificação | `F_CONTEXTO_ATAQUE.md`, `F1_verificacao_passo7.md`, `F2_versao_finita.md`, `F3_ataque_construtivo.md`, `F_RELATORIO_ATAQUE_FINITO.md` |
| G — forcing | `G_CONTEXTO_FORCING.md`, `G1_log_forcing.md` (+`G2_referee.md`), `G2_semente_Fsent.md` |
| H — coleção | `H1_colecao_refutacao.md` (+`H1_referee.md`) |
| I — Q-compact | `I1_Qcompactness_ultrapoderes.md` (+`I1_referee.md`) |
| J — `M_0`/PF | `J1_Qcompactness_M0.md` (+`J1_referee.md`), `J2_ponto_fixo.md` (+`J2_referee.md`) |
| L — `¬φ` | `L1_phi_insatisfativel.md` (+`L1_referee.md`) |
| M — adversarial | `M_canto_adversarial.md` (+`M_referee.md`) |
| Nota editorial | `NOTA_EDITORIAL_Krajicek.md` (+`NOTA_referee.md`) |

---

## 1. O que o artigo diz (extração exata — Equipe A)

- **pps**: relação binária Cook–Reckhow `P(x,y)` p-time com `∃x P(x,y) ⇔ TAUT`
  (a versão "função sobrejetora" dada pelo usuário é só a variante função).
- **DD_P**: entrada `(π, ⋁̇_i α_i)` com `π : P ⊢ ⋁̇_i α_i` (disjunção disjunta); saída `i`
  com `α_i ∈ TAUT`.
- **D_P**: generalização com átomos compartilhados `p` fixados por uma atribuição `a`.
- **Lema 1**: `DD_P ∉ ST[P,O(1)] ⇔ D_P ∉ ST[P,O(1)]`.
- **Hipótese (ST)**: existe strong pps `P` (extensão de EF por axiomas p-time) com
  `DD_P ∉ ST[P,O(1)]`. Krajíček acredita que vale para todo strong pps (equivalente: EF).
- **Lema 2** ([11], LMCS 2020): (ST) é verdadeira se existe permutação one-way forte.
- **Problema 2.1** (ABERTO — o coração): para `M ⊨ T_PV` sem prova de `φ`, existem
  `M ⊆ M* ⊆ M'` com (i) `M*` preservando Σ^b_1(PV) de elementos de `M`,
  (ii) `M' ⊨ T_PV + (¬φ) ∈ SAT`, (iii) `Log(M*) = Log(M')`?
- **Teorema 4**: (Problema 2.1 afirmativo) + (ST) ⟹ `NP ≠ coNP`.
- **Rodapé 2**: resposta **negativa** ao Problema 2.1 ⟹ `P ≠ NP`.
- **Observação final**: a strong feasible disjunction property **falha** para strong pps
  (sob as mesmas hipóteses do Teorema 4).

### Correções aos enunciados do usuário (Equipe A)

1. **Número de rodadas S-T**: o artigo **não** escreve número algum ("some number of rounds").
   A cota `≤ m` (m = nº de disjunctos) é derivação própria: cada contra-exemplo elimina
   exatamente um índice (átomos disjuntos ⇒ o contra-exemplo não informa sobre os demais).
   Logo `DD_P ∈ ST[P, O(n)]` — polinomial, mas **não** constante; e é exatamente a
   não-constância que (ST) postula ser insuperável.
2. **Classe de complexidade**: o rótulo "busca total Σ₂ᵖ" coincide com o artigo (abstract:
   "the Σ₂ᵖ search problem DD_P"), **mas a justificativa do usuário está errada**: o
   critério de aceitação `∀y ¬A(x,i,y)` tem um único bloco universal = `coNP`
   (coNP-completo em entradas válidas). Os dois blocos `∃i<m ∀y` existem apenas na
   **sentença de totalidade** (Σ^b_2), não na verificação. DD_P **não** é Σ₂ᵖ-complete.
3. **Totalidade não exige BB**: `Ref_P` é sentença universal verdadeira, logo ∈ `T_PV`;
   a redução de testemunha usa uma só extensão de atribuição. BB é preciso noutro sítio:
   no swap (3)↔(4) e no preservamento Σ^b_1.

---

## 2. Formalização Lean 4 (Equipe B) — COMPILANDO

Projeto existente estendido: `lean4/Gothic_Generators/DDP.lean` (695 linhas) +
`DDP_Experiments.lean` (138 linhas) + root acrescentado ao `lakefile.toml`.
Toolchain `v4.34.0` instalada via elan. **`lake build` = sucesso (exit 0), 2 `sorry`s intencionais.**

Provado integralmente (sem `sorry`):
- Sintaxe/semântica: `Formula`, `atoms`, `DisjointDisjunction` (via `List.Pairwise`), `orAll`,
  `Eval`, `Tautology`, `eval_congr`, decidibilidade de TAUT por enumeração de valorações.
- `PropProofSystem` (Cook–Reckhow: `Valid : List Formula → Formula → Bool` + sonoridade),
  `DDInstance`/`DDTask`.
- **Lema de totalidade de DD_P por indução real**: `dd_counterexample_exists` constrói
  explicitamente a valoração `v = ⋃ vᵢ` (com lemas de consistência `unionVal_mem/not_mem`),
  total e falsificando `⋁̇αᵢ`; contrapositiva e `dd_task_total` (toda entrada tem solução).
- Modelo aluno–professor completo (`Student`, `professor`, `play`) com `play_correct` ⟹
  **`dd_solvable_in_m_rounds`**: DD_P soluvel em m rodadas.

Os 2 `sorry`s são permanentes por natureza (não são lacunas de trabalho):
`dd_solvable_in_ST_O1` (é exatamente o que (ST) postula falso) e
`pbounded_implies_feasible` (falta só o limite de tempo; a semântica já está em
`pbounded_spec`).

---

## 3. Disjunção viável sistema a sistema (Equipe C) — o resultado mais forte

**Teorema próprio (B): `DD_Res ∈ P` para resolução em qualquer apresentação usual**
(tree/dag-like, com ou sem enfraquecimento), com garantia ótima: o algoritmo devolve `i*`
com `α_{i*} ∈ TAUT` **e uma refutação pura desse lado com ≤ |π| linhas** — ou seja,
a FDP vale para Res com `p(t) = t`. Prova em duas etapas:
(1) **lema de recorte** que elimina enfraquecimentos preservando derivação pura de tamanho
≤ |π| (o ponto sutil — herdar o pai correto quando o literal resolvido sobrevive num só lado);
(2) **lema da pureza** (toda linha é pura; os pais do último passo são puros do mesmo lado),
da qual segue o algoritmo de projeção.

Corolários: `D_Res ∈ P` (pela restrição pela atribuição `a`); "interpolação viável ⟹
`DD_P ∈ P`" (interpolante constante no caso disjunto; `m−1` chamadas).

**Correção importante à premissa da missão**: resolução **tem** interpolação viável
(Krajíček, JSL 62 (1997); Pudlák 1997 na versão monotônica). A FI **falha** para strong pps
(sob OWP fortes) — é a razão pela qual [17] Pich–Santhanam é refutado.

**Refutação da regra ingênua**: "p-bounded ⟹ DD_P ∈ P" **não** se sustenta como algoritmo —
enumerar provas de tamanho ≤ |β|^c custa `2^{|β|^c+1}`, exponencial. A implicação ficou
**aberta**; e a recíproca é **falsa** (Res tem `DD ∈ P` mas não é p-bounded, Haken 1985).
Ademais, p-bounded de qualquer P implica `NP = coNP`, então sob as hipóteses do Teorema 4 a
questão é vazia.

**Experimentos** (3000 instâncias + enumeração exaustiva): algoritmo de projeção 3000/3000
corretos; heurísticas só-sintáticas falham em 9,6%–52% (contra-exemplos mínimos de 4 literais).
Heurística ≠ algoritmo — só a estrutura da prova dá resposta garantida.

**Status dos demais**: `Res(k)` (k ≥ 2), random-res, Frege: `DD ∉ P` **aberto** (conjectura
`∉ P` sob `P≠NP`). As instâncias de Garlík (CCC 2024) têm **ambos** os disjunctos
tautológicos — boas para cotas de prova, inúteis para separar `DD_{Res(k)}`.

---

## 4. Geradores e consequências (Equipe D)

- **NW ([8], JML 2011)**: "(1) não pode ser testemunhada em `ST[P/poly,O(1)]` se existir OWP
  forte para circuitos p-size". O problema de [8] **não** tem prova na entrada — a função do
  NW não é p-tempo (requer inverter a OWP) —, então o estudante só pode ser não-uniforme.
  **DD_P resolve exatamente isso**: a prova `π` na entrada permite aplicar KPT à teoria
  universal `{T_PV; π:P⊢α; …}`, gerando estudante **p-tempo uniforme** — é por isso que (ST)
  pode ser enunciada em `ST[P,O(1)]`.
- **(K) ⟹ (ST)** reconstruído: a forma de `K(c,P)` ([12, §8.6]) é a de DD_P (prova na
  entrada; disjunção disjunta de tautologias por contagem/PHP).
- **Lema 2** derivado de [11]: a "KPT interpolation" de Pich–Santhanam é literalmente um
  estudante de O(1) rodadas com prova na entrada (= `D_P`); [11, Thm 2] mostra que ela falha
  para sistemas fortes via bit difícil de OWP forte.
- **Gargalo identificado**: é o **Problema 2.1**, não (ST). (ST) deriva-se de hipótese
  criptográfica aceita; a extensão de modelos não tem suporte independente.
- **Observação final do artigo** reconstruída como **versão do Teorema 4 sem `NP=coNP`**
  (trocar p-boundedness por strong fdp na fórmula universal `A'_Q`), fechando a ponte
  dureza ⟹ W-duro de [12, Lema 4.2.3]: para sistemas fortes, a noção certa de dureza de
  gerador é a de **busca**.
- **Problema de 2023** (arXiv:2303.10637v2): enunciados `g_T`, Lema 2.1, Teorema 2.2,
  Corolário 2.3, Problema 2.4, Teorema 3.1 extraídos literalmente; **confirmada contra o
  HTML do arXiv a discrepância `n+2` vs `n+1`** já detectada no arquivo local `09_…`
  (validação independente). Comparação: busca-de-disjuncto (DD_P) vs cobertura-da-imagem
  (2023); o contato é que DD_P + Problema 2.1 destravaria a conversão dos resultados de
  consistência de [8,12] em lower bounds de provas.

---

## 5. Ataque ao Problema 2.1 (Equipe E)

- A **versão fraca** admitida pelo artigo (`∀i∃y B`, i sharply bounded, y bounded, B aberta)
  é *exatamente* o formato do axioma `∀i<m (¬α_i) ∈ SAT` — logo é a versão certa.
- Decomposição do passo (5) em E1–E5: E1 (`M* ⊨ T_PV`) é grátis (subestrutura de modelo de
  teoria universal verdadeira); E3 (`σ_{i_0}:P⊢α_{i_0}`) transfere na forma universal; o
  núcleo é **E2** (preservação fraca) + **E4** (pertinência dos parâmetros).
- **Ponto frágil levantado**: `Log(M*) = Log(M')` por si só **não** dá `i_0 ∈ M*` —
  "mesmos comprimentos" ≠ "mesmos elementos"; a ser conferido no artigo.
- As duas barreiras (BB e KPT) são **a mesma barreira por dois lados**: fatorar "teoria que
  prova BB" em "`M*` que se comporta como se provasse BB, só para parâmetros de `M`".
- Três estratégias mapeadas com obstáculos honestos: (a) forcing + pseudofinitas com
  preservação de tipos finitos; (b) `M` recursivamente saturado, variante (b')
  `M*∩m = M∩m` (contorno por fechamento, não por teoria); (c) **relaxar `Log` para lista
  finita** `(π, α, z, σ, i_0, …)` → exigência finita/combinatória (**lema de suficiência
  finita** a provar).
- Refutação: uma versão condicional a OWF não traria consequência nova (OWF ⟹ P≠NP é
  elementar); a rota afirmativa é a assimetricamente mais acessível.

**Submais promissor (Equipe E)**: S2+S3 — a versão finita do problema, plano em 3 passos:
(1) conferir no artigo `i_0 ∈ M*`, `Log`, rodapé 2 e [9] e escrever E1–E5 formalmente;
(2) atacar `M*∩m = M∩m`; (3) redigir a versão finita e verificar que o Teorema 4 passa.

---

## 6. Segunda onda — rodadas F–M (10–11 Out 2026)

Metodologia da segunda onda: **frete curto por agente + referee hostile** (todas as
rodadas preservadas em `*_referee.md`); contexto centralizado (`CONTEXTO_COMUM.md`)
para agentes de contexto limpo; cada resultado marcado (A)=fonte/(P)=próprio/
(C)=conjectura; subagentes falhavam com frequência → mitigação: "grave primeiro" +
retomada da mesma sessão (quando falhavam, o orquestrador completava).

### 6.1 A lacuna é real e está em ambas as versões (F, G)

> **NOTA DE RECLASSIFICAÇÃO (29/11/2026, pós-auditoria externa):** a contestação da
> auditoria (28/11) foi verificada contra a fonte primária: **o passo (5) é VÁLIDO**
> (`M*,M′` são `L_PV`-structures ⟹ `Log(M*)⊆M*`; `m≤|α|`; `i₀∈Log(M′)` pela
> resposta do autor) — a "lacuna" era expositiva. O texto abaixo é **preservado como
> registro** da leitura de 10/10/2026; ver
> `krajicek_ddp/F1_REVISAO_2026-11-29.md` (ressalvas C: r1 prefixo, r2 coding, r3 structure).

- **F1** (referee 10/10): a lacuna do passo (5) — *"But by (7) i_o is also already
  in M\*"* — está **verbatim** na v4 **e** na v5/LMCS (Teorema 4 → **Teorema 3**).
  A configuração natural de reparo é ZFC-falsa.
- **F2**: lema de suficiência finita (a exigência `Log(M*)=Log(M')` se reduz a uma
  lista finita de comprimentos — versão combinatória do Problema 2.1).
- **F3**: mapeamento de obstáculos O1–O8 para as três rotas de reparo.
- **G1**: **`Log(M[G]) = Log(M)`** (teorema em [Kra98, §4]; (C) para o livro) —
  o forcing booleano **não** cria novos comprimentos de prova; **`(F-b')` refutado**
  (Thm 4.3); errata 9.4.2 do arquivo `09_...`.
- **G2** (obstrução central): `T_PV` + falsificador de `¬φ` + `(F-sent)` é
  **ZFC-falso** (Thm 2.1, rotas (a)/(a′)/(b)/(c); Cor 2.2). Consequência: a correção
  do Teorema 3/4 é a **troca** `2.1 → (F-sent)` — o teorema corrigido é correto como
  condicional, mas sua hipótese trocada é **falsa para a semente** (alvo de reductio).

### 6.2 Q-compactness: o mapa inteiro (H, I, J)

- **H1**: **Thm 1.1 "no-G"** — nenhum `G` do artigo sobrevive ao mecanismo de G2
  (`ν_G` levando `¬φ` **e** `(F-sent)`); redução do problema às variantes (A)/(B).
- **I1** (v5): **A.4–A.6**: nenhum ultrapoder `ℕ^ω/U` modela `S`; **B.1–B.4**: nenhuma
  instância **padrão** de `(S2)–(S4)` com `P` sounde; a venue `M_0 ⊨ S` permanece
  **viva** em C.1; C.2–C.3.
- **J1** (v4): **Teorema K** (incondicional): coleção interna `F` com
  `∀i<m Fals(F(i),α_i)` é **impossível** em todo `M_0` — coerente com, não idêntica
  à remark L442; **K.2**: `T_PV + BB + (S2)(S3)(S4)` é **inconsistente**;
  **J.2′**; **`(Hjoint)`**; **J.6**.
- **J2** (v3): **K-FP′** — o ponto fixo **padrão** existe em todo `M_0 ⊨ T_S`
  (nomes padrão com `R(N)⊆m`); **J.6-a′**: famílias sem `¬φ`; a semântica de `τ_N`
  (R1 vs alternativa) fica **aberta** (pergunta ao autor).

### 6.3 `¬φ` internamente insatisfatível e o destino de C.3 (L)

- **L.1**: **`T_PV+(S4) ⊢ ∀rφ(r)`** — `¬φ` é **internamente insatisfatível** em
  todo modelo (só `(S4)` + sonoridade de `P`; `(r)_i` = i-ésima string da lista).
- **L.1′**: o falsificador de `φ` em `M'` aponta um índice `i_0` onde `(S4)` **falha**
  (`i_0` certificado no verbatim) — **dicotomia de dois chifres**: leitura forte
  ((i) sobre `M'` ou (iii) `M'∩m=M∩m`) ⟹ configuração refutada (G2 2.1(b)/(c); na
  (iii), G1 4.3) ⟹ resposta **negativa** ao Problema 2.1 para a instância ⟹
  `P ≠ NP` (rodapé 2); senão, o passo (5) carece de argumento.
- **L.3′**: **C.3 negativa incondicionalmente** — membros padrão de `𝒯` = só
  constantes-1 (carregador: `τ_N`/`¬φ` ⊇ bits de `α` como constantes, `≥|α|` não-padrão);
  **Lema L.3a**: `α` é não-padrão; **L.3″**: refutações internas não-padrão seguem
  abertas (o adversarial só toca o plano interno).
- **L.4**: Condition 1 + L.1 ⟹ `φ` é internamente válida e **não-provável** — o aviso
  L21–22 (pps pode ser incompleto num modelo de `T_PV`) é **exemplificado pelo próprio
  `φ` do artigo**.

### 6.4 Canto adversarial decidido (M)

- **M.0**: `T_S ⊢` **`m` é não-padrão** (Teorema K + `(S4)` + montagem p-tempo `h`);
  o caso "m padrão" não existe e o contraexemplo `m=2` do referee J2 é **vácuo**.
- **M.1**: **nenhum** `M_0 ⊨ T_S` tem falsificador **global** (contrapositiva de K).
- **M.2 (CONDICIONAL à semântica de `τ_N` — avaliação externa 12/10, P2)**: o
  **seletor p-tempo** `s(v)` = "menor `i<m` com `¬Fals(v,α_i)`" define um
  nome **não-padrão** `N_s`; **`C_{N_s} ≡ ⊥` internamente em todo modelo
  SOB `q` total** (R1 e a alternativa com `q` total) — sob a leitura parcial
  com **merge** o argumento **pode falhar** e o adversarial `(C)` do `J2 §3`
  **abre** (dual de `¬φ`, mecanismo Teorema K). **Enunciado correto:
  condicional à semântica escolhida para `τ_N`** — a pergunta **Q1** da carta
  (enviada 11/10) decide. **Não resumir M.2 sem esta ressalva.**
  **Atualização 10/12/2026 (R1*):** sob R1* (R1 restrita a `q` totais, alcance padrão) M.2 e N.1 passam a **firmes** no escopo R1* — a condicionalidade restante é só o alcance merge/não-padrão, onde (C-coord) segue sem decisão (rotas (B)/(E)). Ver `krajicek_ddp/R1_LEMA_INVARIANCIA_COORD.md` §§1 e 4.
- **M.3–M.5**: nomes **padrão** nunca são adversariais (guarda `R(N)⊆m` automática
  em todo modelo ⟹ J.6-a′ sem ressalva; famílias internas não-padrão-muitas = `(C)`);
  **duas** condições canônicas `≡ ⊥` na semente (`¬φ` e `C_{N_s}`) = **duas fontes
  independentes de não-compactude**, ambas sem refutação genuína (L.3′).

### 6.5 Nota editorial a Krajíček (`NOTA_EDITORIAL_Krajicek.md` v4)

Rascunho pronto: errata (lacuna em v4 **e** v5; renumeração), **disjunção de dois
chifres** (não modus tollens — G2 refuta (ii)+(8)/(F-sent) em `M'`, não (ii) per se),
obstáculos (G2, K, L.1; §2 como apêndice de 1 página — decisão do usuário), o que
sobrevive (`DD_Res ∈ P`, K-FP′, …), perguntas ao autor (semântica de `τ_N` — **`q`
total?** —; leitura (i)/(iii); convenção de código; Condition 1) e a **carta EN**
curta. Referee 3 rodadas (`NOTA_referee.md`): **pre-comprometeu APROVADO**;
**aguardando revisão do usuário** antes de traduzir/enviar. *(Status: **✅ ENVIADA**
em 11/10/2026 18:14 — ver §7.7.)*

### 6.6 Refutação interna de `{C_{N_s}}` decidida por redução (N)

- **N.1 (redução exata, escopo R1/`q`-total)**: `M_0 ⊨ EF ⊢ σ_s` (com
  `σ_s = δ_{N_s} ∧ ¬τ_{N_s}`) ⟺ `M_0 ⊨ EF ⊢ Taut(α)` — a **sentença fechada**
  `⋀_v(eval(v,α)=1)`. Logo **`{C_{N_s}}` tem refutação EF interna ⟺ a tautologia
  fechada de `α` tem prova EF interna em `M_0`** — *apesar de* **(S3)** dar só
  uma prova de `α` (aberta) em `P`. (Lema N.0: fatos do laço do seletor por-`v`,
  `poly(|α|,|v|)`; fechados `≥ 2^{at(α)}`.)
- **N.2 (dicotomia honesta)**: (α) `EF ⊢ Taut(α)` → refutação interna **existe**
  (2ª fonte de não-compactude colapsa no plano interno; sobrevive a de `¬φ` sob
  Condition 1, no escopo de L.3″) · (β) **(C1′)** `EF ⊬ Taut(α)` → **sem**
  refutação interna — 2ª instância genuína, **sombra interna do aviso L21–22**.
- **N.3**: nenhum chifre decidido em ZFC para todo modelo **(C)** — residuais
  **R-α** (construir `M_0` com (C1′) via omitting types; ultrapoder excluído —
  `I1 A.7`/`B.2`) e **R-β** (comprimir `π` para EF; relação a `EF⊢Taut(α)`
  **indeterminada**). Leitura "π comprime-se" = interpretativa, **não** corolário.
- **Referee** (`N1_referee.md`, 2 rodadas): r1 NÃO RECOMENDADO (FATAL-1: troca
  `Taut(α)`/`α`) → r2 **RECOMENDADO** (teorema, dicotomia e cadeia
  M.2⟸M.1⟸K "matematicamente de pé") com 4 correções aplicadas em **v3**.

---

## 7. Síntese executiva (atualizada com a segunda onda)

**Condicional:** `(Problema 2.1 afirmativo) + (ST) ⟹ NP ≠ coNP` · `¬(Problema 2.1) ⟹ P ≠ NP`
· `(ST)` segue de OWP forte. Gargalo único e real: **Problema 2.1** (equivalente, em espírito,
a obter coleta de testemunhas BB só para parâmetros de um modelo, sem pagar fatoração).

**Incondicional (novo nesta rodada):** `DD_Res ∈ P` com extração de refutação pura de
tamanho ≤ |π| — a propriedade de disjunção viável vale para resolução com `p(t)=t`.

**Formalizado:** totalidade de DD_P, solubilidade em m rodadas e o lema de união de
valorações falsificantes, todos provados em Lean 4 (`lake build` limpo).

**Segunda onda (F–M, referee-processada):**

1. ~~**A lacuna do passo (5) é real**~~ — **RECLASSIFICADO (29/11): passo VÁLIDO**
   (ver `F1_REVISAO_2026-11-29.md`; leitura original preservada no F1 com banner); a verbatim
   do texto em v4 **e** v5/LMCS continua confirmada; a configuração de reparo é
   ZFC-falsa (G2); a correção certa é a troca `2.1→(F-sent)` — teorema condicional
   correto, **hipótese trocada falsa para a semente**.
2. **O forcing não adianta**: `Log(M[G])=Log(M)` (G1) refuta `(F-b')`; a rota de
   `M` recursivamente saturado descartada (K, v1 retraída).
3. **Teorema K** (J1): coleção interna impossível; `T_PV+BB+(S2)(S3)(S4)` inconsistente.
4. **`T_PV+(S4) ⊢ ∀rφ(r)`** (L.1): `¬φ` internamente insatisfatível — o falsificador
   de `φ` pinça o `i_0` onde `(S4)` falha; **dicotomia de dois chifres** entregue ao autor.
5. **C.3 negativa incondicionalmente** (L.3′); `α` não-padrão (L.3a); `φ` exemplifica
   a incompletude de pps em modelos de `T_PV` (L.4).
6. **Canto adversarial decidido** (M): `m` sempre não-padrão (M.0); sem falsificador
   global (M.1); **`C_{N_s} ≡ ⊥` condicional** (M.2 — **sob `q` total**; sob `q`
   parcial com merge pode falhar → **Q1** da carta) — 2ª fonte de não-compactude
   **se o condicional fechar**; nomes padrão inofensivos (M.3–M.5). **(Atualização 10/12/2026: firme sob R1*; ver §10.)**
7. **Nota editorial a Krajíček — ✅ ENVIADA em 11/10/2026 18:14**
   (`CARTA_FINAL_ENVIO.md`; para jan.krajicek@protonmail.com e
   krajicek@karlin.mff.cuni.cz) — **📨 respostas do autor em 12/10/2026**
   (**ponto `i₀` respondido:** `i₀` = comprimento de elemento de `M'` ∈
   `Log(M')`, leitura (A)) **e em 30/11/2026** (**Q2–Q4 respondidos:**
   constantes **(A✔)**; `(8)` não é condição; leituras (i)–(iii) as impressas
   ([7, Thm 9.4.2] → (ii)+(iii)); Condition 1 = hipótese sobre `M` —
   `CARTA_RESPOSTA_Q2Q4_RECEBIDA.md`; **Q1 da carta (`τ_N`) segue sem
   resposta** → `M.2` condicional; status propagado 01/12 = INDICE v6.54).
8. **Refutação interna de `{C_{N_s}}` decidida por redução** (N, v3): existe
   ⟺ `Taut(α)` fechada tem prova EF interna em `M_0` (N.1); dicotomia (α)/(C1′)
   (N.2); residuais R-α/R-β **(C)** (N.3). Sombra interna de L21–22 — a mesma
   tensão EF-vs-P do artigo, por dentro.

**Próximos passos recomendados (ordem):**
1. **Q1 como questão interna — R1* registrado (10/12/2026)**: Q2–Q4 respondidos pelo autor em 30/11/2026 (constantes (A✔); `(8)` não é condição; Condition 1 = hipótese sobre `M`); Q1 (`τ_N`) segue sem resposta e foi tratada internamente — R1* + lema de invariância + (C-coord) em `krajicek_ddp/R1_LEMA_INVARIANCIA_COORD.md`: M.2/N.1 firmes sob R1*; decidir a rota para (C-coord)^tot — hipótese explícita (D), forcing (B) ou contraexemplo (E).
2. Conferir no artigo o ponto frágil `i_0 ∈ M*` (Equipe E, §3(c)) — barato e decisório.
3. ~~Decidir a refutação interna de `{C_{N_s}}`~~ **feito (N)** — ~~pendências
   viraram residuais: R-α e R-β~~ **feito (N2, §8.1)**: R-α = **(∗′)** → frente
   `N3` (compacidade + χ≡⊤); R-β: compressão necessária≠suficiente.
4. ~~Estender `DD_Res ∈ P` para `Res(k)` ou provar `∉ P` sob P≠NP~~ **parcial
   (C2, §8.2)**: C2.1 **teorema** (largura-k); C2.2 = **programa (O1)–(O5)**;
   ingrediente negativo = **família alternante (C)**. Fonte `Res(k)`:
   conferir [K19 5.7].
5. Transferir a análise S-T de [8] para DD_P via estudante P/poly (rota D-(c)).

## 8. Terceira onda — residuais N2, extensão C2 e instâncias Q2 (11/10/2026)

Três entregas derivadas dos abertos da segunda onda, **referee-processadas até
RECOMENDADO** (logs `*_referee.md`):

### 8.1 N2 — residuais R-α e R-β (`N2_residuals_RA_RB.md` v5; referee 5 rodadas)

- **R-α**: a pergunta **é o lema (∗′)** — consistência de `T_S^¬` (compacidade
  é trivial e declarada como tal). A ameaça a `¬∃e Der(e, Taut(α̂))` está
  **classificada em quatro formas** (sem `Der` / conclusão `ValidDer` /
  conclusão `Der` / antecedente vazialmente falso), com slot **`Taut(α̂)`** e
  tuplas de termos; suficência da omissão de `ValidDer` via **(U1)** `Der→ValidDer`
  (universal por construção). **(C)**: (∗′) — construção **não-elementar**
  (extensões elementares forçam o testemunho, `I1 A.7`), rota honesta =
  **compacidade** (`N3`), com o **canto χ≡⊤** (coincidência denotacional
  `g(t̄)^{M_0}=Taut(α̂)`) registrado como exigência.
- **R-β**: compressão `P→EF` dá `EF ⊢ α` (**aberta**) — o passo aberta→fechada
  é **o mesmo bloqueio** de N1 §0.3; logo compressão é necessária (só em
  derivações com (S3)) mas **não suficiente** — todo chifre passa pela montagem.
  `K.2` mata só o **esquema global** `BB`; montagem **particular** = **(C)**.
- **N2.3′** (escopo honesto): sob (∗′) + Σ₁-sonoridade de ZFC: **(i)** modelo
  omitente existe (chifre (β) realizável); **(ii)** o global **efetivo** `G_eff`
  (sobre `T_S^eff` r.e. — `T_PV` é co-r.e. **e Π₁-completo**, logo não r.e.)
  não é demonstrável em ZFC, via completude formalizada + `∃p Proof_{T_S^eff}(σ)`
  (Σ₁) + Σ₁-sonoridade. **Não provado** (declarado): global sobre `T_S` completo;
  o lado **(β)-global não foi excluído** — a dicotomia N.2 segue aberta, com a
  rota "ZFC decide pelo global" bloqueada no escopo efetivo.

### 8.2 C2 — `DD` para `Res(k)` (`C2_ddres_k.md` v5; referee 5 rodadas)

- **C2.1 (teorema, aceito)**: o algoritmo do Teorema 4.3 é **agnóstico de
  largura** — vale para resolução de **largura-k**, preservando-a (`E_i⊆D_i`);
  bound `O(|Π|²+|Π|·m)` → **`O(‖Π‖+‖Λ‖)`** *(cota revista em 29/11/2026 pos-auditoria: `O(|P| + |L|)` em notacao unicode = `O(‖Π‖+‖Λ‖)` — ver `C_disjuncao_viavel.md` §2.3)*; `DD_{Res^{≤k}} ∈ P`; FDP fraca `p(t)=t`. Distinção
  largura-`Res(k)` provada **só para FDP**; `DD` de `Res(k)` segue **aberto**.
- **C2.2 = PROGRAMA (C)** — **rebaixamento honesto** após 4 rodadas de fato
  novo na mecânica do recorte: as 4 objeções do referee viraram **obrigações
  abertas (O1)–(O5)**: pai correto no fallback do pivô-perdido (fim em `∅`),
  fechamento do passo final na promessa, dependentes de linhas eliminadas
  (corte e ∧-intro, inclusive (r5) com ambos os pais), estricidade do
  truncamento, objeto/ordem únicos. `Res(1)`: só **sob promessa (C)**.
- **C2.3 (ingrediente corrigido + redução)**: a v1 tinha ingrediente
  **logicamente impossível** (Λ₂ sempre sat ⟹ Λ₁ sempre insat) e espantalho
  DNF/CNF trocado (`TAUT_DNF` é coNP-completa). Corrigido: **família
  alternante** — exatamente **um** lado insat, alternando com `γ`, união com
  refutação pequena — decide `UNSAT_CNF` via solver de `DD` (decodificação
  total). [Gar24] dá dois lados insat — a alternância é **o problema exato (C)**.

### 8.3 Q2 — instâncias `(τ_n,q)` para o Teorema Q (`Q2_instancias_tau_n_q.md` v3; referee 3 rodadas)

- **Q2.1 (decidido; enunciado com Gödel II)**: **(Q) full-range + `τ_n(Con(T))∈TAUT`
  é impossível** para `T` r.e. com `T ⊬ Con(T)` (ex.: `T ⊇ Q`) e `P` completo —
  Gödel II em 1 linha. **Mas** o C2 da v1 ("só degeneradas") era **falso**:
  existe instância full-range **computável não-degenerada** (`τ_n(φ)=⊤` sse PA
  tem prova ≤ n; `q=n`) que satisfaz (Q) e **transfere trivialmente** —
  diagnóstico correto: full-range não é impossível, é **inócuo**.
- **Q2.2 (instância Σ₁ corrigida)**: `(Q)|_{Σ₁}` vale com `τ_n` **total**
  (⊥ fora do range; cutoff de testemunha `n^{c₀}`), tamanho honesto
  `|τ_n(φ)| = 2^{p(n)}` (não poli — a v1 era falsa), verificação/sonoridade
  citadas [Bus97]/[K19], ponte = implicação única via lema de correção
  limitada. `q(n,m)=(n·m)^c`.
- **Q2.2′**: corolário **só com** a hipótese `τ_n(φ_n)∈TAUT` (testemunhas
  curtas + `⌢φ_n⌝≤n`); **três modalidades** de não-contente declaradas (cutoff
  de Gödel; testemunha longa ⟹ vacuidade; bound trivial `2^{p(n)}`).
- **Q2.3** (sanity check): τ sintática computável, transfere zero. **Q2.4**:
  PH/Goodstein violam **provabilidade** (não a ponte); contagem não dá limites
  superpolinomiais — rota viva = versões `IΣ_k` (**(C)**: fonte Σ₁ não
  localizada; revisão K19/KP90 pendente).

### 8.4 Balanço das três

| Entrega | Veredito | Fecho | Residual |
|---|---|---|---|
| N2 | RECOMENDADO (r5) | classificação da ameaça; (U1); N2.3′ no escopo efetivo | (∗′)=R-α **(C)** → `N3` |
| C2 | RECOMENDADO (r5) | C2.1 teorema; C2.3 redução+ingrediente | C2.2 **programa (O1)–(O5)**; alternância **(C)** |
| Q2 | RECOMENDADO (r3) | Q2.1 decidido; Q2.2 corrigida e citada | fonte Σ₁ **(C) — varredura 19/11: candidatas A (Pudlák §6–§7, Thm 6.2.3/§7.2.2) e B (KP90 `i-RFN`), K19 caps.9/17 = setup/FI — ver `Q2.4_fonte_SIGMA1_K19_KP90.md` + referee r1** |

## 9. Avaliação externa de 12/10/2026 — resposta e regime de apresentação

> Resposta pontual completa: `CRITICA_EXTERNA_2026-10-12.md` (2ª onda; a 1ª em
> `CRITICA_EXTERNA_2026-10-11.md`). A avaliação **reconhece** a melhoria
> metodológica (README, retrações, estrutura DD_P, lacuna concreta, honestidade
> da frente N) e dá o direcionamento: *não adicionar mais conjecturas; obter
> **auditoria externa independente** de `DD_Res ∈ P` e das frentes G–N, além de
> **compilação Lean reproduzível***.

### 9.1 Três níveis de resultado (avaliação P5 — regra de leitura obrigatória)

| Nível | O quê | Exemplos | Status |
|---|---|---|---|
| **L1** | Teoremas sobre **fórmulas/resolução** (proposicionais) | `DD_Res ∈ P` (T4.3); C2.1 largura-k; tautologia/dicotomia de `α` | prova escrita; **`DD_Res` com auditoria externa pendente** |
| **L2** | Resultados **internos a modelos não-padrão** de `T_PV` | K, K.2, L.1, L.3′, M.0–M.5, N.1, (∗′), `G_eff` | argumentos próprios **condicionais** |
| **L3** | Consequências p/ **NP, coNP, geradores, complexidade** | `NP≠coNP`, `P≠NP`, lower bounds, p-boundedness | **só condicionais explícitas** (`(2.1)+(ST)⟹NP≠coNP`; `¬(2.1)⟹P≠NP`) |

**A ponte L2→L3 NÃO foi demonstrada.** Uma fórmula internamente insatisfatível
ou uma coleção impossível num modelo **não** produz lower bound computacional.
Esta ponte é o **aberto de maior peso** do projeto e nenhuma leitura do
repositório pode saltá-la.

### 9.2 O que foi aplicado hoje (12/10)

1. **Terminologia (P1)**: "RECOMENDADO" = **revisão interna estruturada**, nunca
   validação externa — fórmula padronizada no §0 acima, no `README.md` e no
   `INDICE.md`.
2. **M.2 condicional (P2)**: condicionalidade à semântica de `τ_N` (`q` total ×
   `q` parcial com merge) explicitada em **todos** os resumos (§6.4, §7 item 6,
   README item 5, INDICE DD7) — **Q1** da carta decide.
3. **Compilação reproduzida (P3)**: `lake build` na raiz **em 12/10/2026** →
   `Build completed successfully (4 jobs)`, com exatamente os **2 `sorry`s**
   documentados (`lean4/Gothic_Generators/DDP.lean:628` e `:690`); nenhum `sorry`
   em `FoundationBridge/`. Instruções de reprodução em `README.md`
   (§Formalização) — basta `elan` (a toolchain `v4.34.0` baixa sozinha).
   **Escopo honesto**: o Lean cobre o **núcleo proposicional** de `DD_P` —
   **não** formaliza p-time, O(1) rodadas, p-boundedness, NP≠coNP, o Problema 2.1
   nem modelos não-padrão.
4. **PPR reclassificado (P4)**: PPR-2/RBT/CC-Θ = **verificados no modelo finito
   escolhido** (`R_W=4`, `W_STAR='00'`, ramos artificiais; `cond_C =
   (w0_Tp is None)` é propriedade **do modelo finito**) — **não** evidência de
   redução entre geradores de provas reais. Caixa permanente em
   `EVOLUCAO_PROJETO.md`.
5. **Pacote de auditoria (P6/P10)**: `AUDITORIA_EXTERNA_DDRES_G-N.md` — dossiê
   autossuficiente com o enunciado (T4.3/L4.1/L4.2), a **prova em 5 passos**, o
   **checklist exato** (recorte×enfraquecimento em todas as variantes; DAG;
   pureza; **tensão `O(|Π|·m)` × `O(|Π|²)` — reconhecida na auditoria e **RESOLVIDA na revisão de 29/11: `O(‖Π‖+‖Λ‖)` no modelo RAM, sem fator `m`**), a tabela das frentes
   G–N com o que checar em cada uma, o que **não** é reivindicado, e a logística.

### 9.3 O que a avaliação NÃO altera

- Nenhum resultado foi **alterado** — apenas a **apresentação** ficou mais
  precisa (condicionais explícitos; níveis separados; revisão interna nomeada).
- As **retrações** do Eixo 1 permanecem; os positivos reconhecidos permanecem.
- **Próximo passo decisivo** = auditoria externa (vias em
  `AUDITORIA_EXTERNA_DDRES_G-N.md` §E; MathOverflow segue **congelado** até
  confirmação) + avançar os abertos internos na ordem: resposta de Krajíček →
  `N3` → [K19 5.7]/família alternante → fonte Σ₁ (Q2.4).

## 10. Adendo — R1* + lema de invariância + (C-coord) (10/12/2026)

**O que foi registrado (10/12/2026):** Q1 (`τ_N`) segue sem resposta do autor (Q2–Q4 respondidos em 30/11/2026; decisão de 01/12: Q1 como questão interna, sem novo contato). O trabalho interno de 10/12 está em `krajicek_ddp/R1_LEMA_INVARIANCIA_COORD.md` (arquivo novo) e registrado no `INDICE.md` v6.62 (DD7 de condicional a firme sob R1*; nova frente DD15).

**Vereditos:**

- **R1*** (R1 restrita a `q` totais, com alcance declarado: ponto fixo e `C_N ≡ ⊤` só para nomes padrão, guarda `R(N) ⊆ m` automática por M.0+M.5): M.2 e N.1 passam a **firmes** no escopo R1*. R1* não acrescenta hipótese nova — é a conjunção do que o dossiê já provou (K-FP′ + M.2), com o alcance declarado.
- **Lema de invariância** (nomes padrão): restringir a disjunção a `q` totais não muda o valor de `τ_N` — **(P) por redução a K-FP′**; a redação como lema autônomo ainda **não passou pelo referee hostil interno** (próximo passo de verificação).
- **(C-coord)** — a coordenação que o passo (2) de no-G (H1 §1.2) exige e nada fornece: enunciada formalmente, com negação exata e 5 ambiguidades registradas. Rotas: (A) alcance padrão = R1* (funciona); (B) forcing e (E) contraexemplo, **abertas**; (C) redefinição de `τ_N`, **bloqueada**; (D) hipótese explícita, **disponível**.
- **Tabela 3 leituras × 2 alcances:** R1* decide 5 das 6 células. **Q1-a é inerte para M.2/N.1; só Q1-b decide, e só no alcance não-padrão.** A 6ª célula (merge/não-padrão) fica explicitamente aberta.

**O que isto NÃO fecha:** Q1 em geral (célula merge/não-padrão), a dicotomia N.2/N.3, os residuais R-α e R-β, o canto H-χ, Q-compactness e a direção `⟸` do "Sentido" de H1 §1.1. Não afirmar fechamento de Q1 além de R1*.

**Próximos passos:** referee interno do lema (§2 do arquivo novo); decidir a rota para (C-coord)^tot — (D) agora, ou (B)/(E) como pesquisa aberta; formalizar em Lean 4 o fragmento padrão (K-FP′ + M.0/M.5); enviar o e-mail de agradecimento a Krajíček (manual, pendente).

## 11. Adendo — DD16: Teorema E1, E-flex provado, cobertura falha no não-padrão (10/12/2026)

**O que foi registrado (10/12/2026):** Euzébio decidiu atacar (C-coord)^tot via forcing (rota B) **e** via contraexemplo (rota E), começando por E; a rota (D) (hipótese explícita) ficou descartada por enquanto. O trabalho está em três arquivos novos — `krajicek_ddp/c-coord-forcing-contraexemplo.md` (ataque às rotas B e E), `krajicek_ddp/c-coord-rota-e.md` (rota E, §§1–8) e `krajicek_ddp/c-coord-abertos.md` (itens em aberto + DD16) — e registrado no `INDICE.md` v6.63 (nova frente DD16).

**Vereditos:**

- **`Fals_par` fixada** como `Fals_par^∀` (toda extensão total falsifica); `Compat` retida como noção auxiliar; ambiguidade 6 (índice sob merge) registrada.
- **Trap de `N_s` fechado sob `Fals_par^∀` (P)** — fechamento parcial da célula merge/não-padrão da tabela 3×2 (sob a leitura do índice a partir do merge, ambiguidade 6).
- **Nome de evitação `N_{i₀}`** com `W = {i*}` calculado exatamente (Teorema E-W, P); Lema E-α (P); lemas E-range/E-sat (P).
- **E-flex provado (P):** existe `G` universal com `s(ν_G) = i₀` — poset `B(p)` (correção de framework: filtro + ultrafiltro, não construção por densos um a um), filtro próprio por colagem padrão-finita, Claims 1–2; ambiguidade 7 (finito = padrão-finito); ressalva G2 §2.3 resolvida.
- **Teorema E1 (P, incondicional sob R1):** ¬(C-coord)^tot — **Q1-b respondida negativamente no alcance não-padrão**; a direção ⟹ do "Sentido" falha para `N_{i₀}`.
- **Cobertura falha para `N_{i₀}` (P)** (`i₀ ∈ S^univ ∖ W`) — o lema de cobertura é falso em geral; a rota B fica delimitada ao padrão (B-std, aberto, ⟺ `Φ_{N,i}` satisfazível para nomes padrão).
- **Direção ⟸ do "Sentido" refutada (P)** por `N_s` (sob R1, alt-total e merge+(a)) — o passo (2) do no-G (H1 Thm 1.1) tem **lacuna genuína**; a conclusão fica não-provada, não refutada. No padrão sob R1, o "Sentido" vale trivialmente (P, via K-FP′).
- **(E-v) sob a alternativa-total — aberta (C):** a condição de disparo não está fixada; leitura global refuta (E-v) para `N_{i₀}` (P), leitura local prova (E-v) com E-flex⁺ (P). Falta fixar a condição de disparo (G vs. L).
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*): E1 é sobre coordenação (passo (2) do no-G), não sobre M.2/N.1.

**O que isto NÃO fecha:** B-std, (E-v) alt-total, N.2/N.3, R-α, R-β, H-χ, Q-compactness — todos (C), inalterados. A rota H1/passo (2) para decidir (C1′) fica bloqueada: só sobrevive condicional a (C-coord) como hipótese explícita (rota D reabilitada como reparo).

**Próximos passos:** (1) B-std — testar `Φ_{N,i}` num nome padrão concreto; (2) (E-v) alt-total — fixar a condição de disparo (G vs. L); (3) auditar o gap de N3 §2.4 contra o framework `B(p)`/padrão-finito (R-α/H-χ); (4) registrar a restrição de escopo do "Sentido" em H1 §1.1.

## 12. Adendo — DD16 atualizada: (Q-α_k) respondida, E1 estendido ao padrão, B-std refutado (10/12/2026)

**O que foi registrado (10/12/2026):** os três itens que o §11 deixou em aberto foram trabalhados — (E-v) alt-total, o teste de `Φ` num nome padrão concreto e a estrutura de α — e o resultado está em três arquivos novos — `krajicek_ddp/c-coord-disparo-phi.md` (condição de disparo fixada; teste de `Φ`), `krajicek_ddp/c-coord-alfa-concreto.md` (α genérico em [K19]; caracterização de `Φ_{N,k}`; (Q-α_k) formulada) e `krajicek_ddp/c-coord-q-alfa-k.md` ((Q-α_k) respondida; E1 estendido ao padrão) — e registrado no `INDICE.md` v6.64 (DD16 atualizada).

**Vereditos:**

- **Condição de disparo fixada na leitura local (L) (P):** o disjuncto de `q` dispara sob `v` quando `q` falsifica (α) no índice `code(N,q)` e concorda com `v` nos espelhos dos átomos dessa fórmula. Evidência decisiva: J2 §2 Nota (compatibilidade de `g_{i*}` com a parte-a de `v`); a leitura global (G) é rejeitada (P) — J1_referee (MINOR 2) a chama de "outra fórmula" — e com ela cai o teorema do ramo-G. Uma lacuna na prova do ramo-L foi reparada pelo Lema E-flex⁺⁺ (P).
- **(E-v) sob a alternativa-total — provada (P)** para `N_{i₀}` (Teorema E1-alt): ¬(C-coord)^tot vale também sob a alternativa-total.
- **α genérico em [K19] (P):** o Problema 2.1 nem menciona α; em §1, α é parâmetro de entrada arbitrário; no Teorema 3/4, α é constante da teoria S com axiomas exatamente (S1)–(S4) do dossiê. **Não existe α padrão (P)** — disjunção disjunta finita de fórmulas falsificáveis não pode ser tautologia. `Φ_{N,k}` é insatisfazível ⟺ α_k é tautologia sob `a_1 = bit`.
- **(Q-α_k) respondida SIM (P):** a teoria S + "todo falsificador de α_k tem `a_1 = ¬bit`" é consistente — provado por cirurgia (lema do átomo fresco + lema da modificação), sem deduzir a prescrição de um α dado.
- **B-std refutado (P):** a cobertura falha para o nome padrão `N = ⟨a_c⟩` (`W_N = {1} ⊉ {0,1} = S_N^univ`) — o teste de `Φ` em `N = ⟨a_1⟩` já dava B-std para esse nome, mas a cirurgia decide o caso duro (sobreposição `i = k`).
- **E1 estende-se ao padrão (P)** — ¬(C-coord)^tot vale com nome padrão, sob R1, sem nenhum E-flex novo.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*): E1 é sobre coordenação (passo (2) do no-G), não sobre M.2/N.1.

**O que isto NÃO fecha:** B-std-alt (análogo de B-std sob a alternativa-total), (Q-α_k) sob a alternativa-total, N.2/N.3, R-α, R-β, H-χ, Q-compactness — todos (C), inalterados. O flip (Caso 2 da tricotomia) segue condicional ao fecho por substituição de pps fortes ([Kra25, Thm. 2.4.4], citado em [K19] §1, conteúdo não verificado diretamente).

**Próximos passos:** (1) registrar a restrição de escopo do "Sentido" em H1 §1.1 (refutado nas duas direções no não-padrão; agora também no padrão, via E1 estendido); (2) auditar o gap de N3 §2.4 contra o framework `B(p)`/padrão-finito (R-α/H-χ), com a lição metodológica de `c-coord-q-alfa-k.md` §8 (enfraquecimento vs. omissão) como guia; (3) modelo Lean toy (`lean4/CcoordToy.lean`, proposto, não tentado) — agora com a cirurgia como teorema a mais para modelar.

## 13. Adendo — DD16 atualizada: B-std-alt refutado, E1-alt estendido ao padrão (10/12/2026)

**O que foi registrado (10/12/2026):** o último item que o §12 deixou em aberto — B-std-alt, o análogo de B-std sob a alternativa-total — foi fechado, e o resultado está num arquivo novo — `krajicek_ddp/c-coord-b-std-alt.md` (B-std-alt refutado; E1-alt estendido ao padrão) — registrado no `INDICE.md` v6.65 (DD16 atualizada).

**Vereditos:**

- **B-std-alt refutado (P):** a coordenação falha também sob a alternativa-total com nome padrão. No mesmo modelo de (Q-α_k), sem cirurgia nova, o **Lema G-alt (P)** dá `G` universal com `ν_G(a_c) = 0` e `ν_G = y*` nos espelhos de `at(α_1)` (filtro próprio por testemunha padrão-finita + Claims 1–2, framework `B(p)`); o disjuncto de índice 1 dispara sob `ν_G` pela leitura local (D-L) e nenhum disjuncto de índice 0 dispara (prescrição) — logo `ν_G(N) = 0 ∉ F_N(ν_G)` com `ν_G(τ_N) = 1`.
- **E1-alt estende-se ao padrão (P):** ¬(C-coord)^tot-alt vale com o nome padrão `N = ⟨a_c⟩`. Corolário: o "Sentido" falha nas duas direções também no padrão sob a alternativa-total (⟹ por este teorema; ⟸ por `N_s`).
- **Dependência de leitura (P):** sob G (rejeitada) a construção não dispara — o que mostra por que fixar a leitura local (D-L) foi decisivo. B-std-alt sob G permanece (C), mas é moot: G é leitura rejeitada.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*): E1 é sobre coordenação (passo (2) do no-G), não sobre M.2/N.1.

**O que isto NÃO fecha:** N.2/N.3, R-α, R-β, H-χ, Q-compactness — todos (C), inalterados. O flip (Caso 2 da tricotomia) segue condicional ao fecho por substituição de pps fortes ([Kra25, Thm. 2.4.4], citado em [K19] §1, conteúdo não verificado diretamente).

**Próximos passos:** (1) registrar a restrição de escopo do "Sentido" em H1 §1.1 (refutado nas duas direções no não-padrão e, agora, também no padrão sob a alternativa-total); (2) auditar o gap de N3 §2.4 contra o framework `B(p)`/padrão-finito (R-α/H-χ), com a lição metodológica de `c-coord-q-alfa-k.md` §8 (enfraquecimento vs. omissão) como guia; (3) modelo Lean toy (`lean4/CcoordToy.lean`, proposto, não tentado) — agora com a cirurgia e o Lema G-alt como teoremas a mais para modelar.

## 14. Adendo — Dicotomia N.2/N.3 via rota D: (C1′) não se decide nem condicionalmente (10/12/2026)

**O que foi registrado (10/12/2026):** a dicotomia N.2/N.3 foi trabalhada assumindo (C-coord) como hipótese explícita (rota D, reabilitada como reparo), e o resultado está num arquivo novo — `krajicek_ddp/c-coord-dicotomia-rota-d.md` (no-G reparado condicionalmente; (C1′) não decidida; forma local (D-loc)) — registrado no `INDICE.md` v6.66.

**Vereditos:**

- **Teorema D-1 (P, condicional a (C-coord)):** sob (C-coord) como hipótese explícita, o passo (2) do no-G fecha e o **Thm 1.1 vale** — nenhuma `G` universal realiza `𝒯`.
- **Teorema D-2 (P):** mesmo sob (C-coord), **(C1′) não é decidida** — nem condicionalmente: os dois chifres de N.2 permanecem compatíveis com o no-G reparado. O no-G é sobre extensões genéricas, não sobre derivações internas; (C1′) é uma pergunta de provabilidade interna de `Taut(α)` por EF em `M_0`.
- **Teorema D-3 (P):** sob (C-coord), a decisão de (C1′) continua dependendo de **dois ingredientes independentes**, ambos abertos: (i) **Q-compactness afirmativa** — existe `T_f ⊆ 𝒯` finito com refutação EF interna em `M`; (ii) **extração** — da autologia em índice novo do Cor. 2.2, uma contradição sob p-boundedness/completude (H1 §3.3, ramo (A)). Nenhum dos dois segue de (C-coord).
- **Antecedente falso em geral (P):** (C-coord) global é falsa — falha nos quatro quadrantes (E1, B-std, E1-alt, B-std-alt). O Teorema D-1 tem antecedente falso em sua forma global; como implicação continua válido, mas não dá informação incondicional.
- **Forma local (D-loc) (C, nova):** vale (C-coord) restrita aos nomes `N_j` que ocorrem num `T_f` dado? Uma (C-coord) local, para finitos nomes fixos, é compatível com todas as refutações conhecidas (que usam nomes construídos para evadir, `N_{i₀}` e `N = ⟨a_c⟩`). Nenhuma evidência atual a decide num sentido ou noutro.
- **N.2/N.3, R-α e R-β — (C), inalterados:** a rota D não constrói o modelo de R-α (o no-G reparado é sobre extensões genéricas de um `M_0` dado) e não tem bearing sobre R-β (por inspeção: `π`, EF e `Taut(α)` — nenhum `ν_G`, nenhum `τ_N`).
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*): a rota D é sobre coordenação (passo (2) do no-G), não sobre M.2/N.1.

**O que isto NÃO fecha:** Q-compactness, extração do Cor. 2.2, (D-loc), N.2/N.3, R-α, R-β, H-χ — todos (C), inalterados. O flip (Caso 2 da tricotomia) segue condicional ao fecho por substituição de pps fortes ([Kra25, Thm. 2.4.4], citado em [K19] §1, conteúdo não verificado diretamente).

**Próximos passos:** (1) Q-compactness — decidir num caso concreto (H1 §4: modelos contáveis não-padrões de `PV`, ultrapoderes?); (2) (D-loc) para os nomes de um `T_f` dado, uma vez exibido (ou assumido) `T_f`; (3) registrar a restrição de escopo do "Sentido" em H1 §1.1 (refutado nas duas direções no não-padrão e, agora, também no padrão sob a alternativa-total).

## 15. Adendo — Q-compactness reenquadrada: Q-equiv, correção de D-3, lacuna em H1 Thm 2.1 (10/12/2026)

**O que foi registrado (10/12/2026):** a Q-compactness foi trabalhada (H1 §§1.3, 2.1–2.2, 3.3 e 4 lidos na íntegra) e o resultado está num arquivo novo — `krajicek_ddp/c-coord-q-compactness.md` (enunciado precisado, equivalência com o no-G, casos concretos, veredito) — registrado no `INDICE.md` v6.67.

**Vereditos:**

- **Q-compactness permanece ABERTA (C), mas reenquadrada (P):** o que o documento decide é o seu estatuto, não a sua resposta.
- **Teorema Q-equiv (P):** Q-compactness (padrão-finita, Q-std) vale em `M_0` se e somente se vale o Thm 1.1 (no-G) em `M_0`. Prova por filtro + teorema do ideal primo booleano: filtro próprio gerado por 𝒯 estender-se-ia a um ultrafiltro realizando 𝒯 (contradizendo o no-G); filtro impróprio dá um meet padrão-finito 0, i.e., um `T_f` refutante. Decidir uma é decidir a outra — a lacuna do passo (2) é também a lacuna de Q-compactness.
- **Correção de D-3 (P):** (C-coord) ⟹ Q-compactness (via D-1 + Q-equiv). A afirmação de `c-coord-dicotomia-rota-d.md` §3 (D-3) de que Q-compactness "não segue de (C-coord)" está **errada**; só a extração permanece independente. Sob rota D, o que falta para (C1′) é a autologia + extração, não Q-compactness. O registro de D-3 no §14 deve ser lido com esta correção.
- **Ultrapoderes de N excluídos (P):** nenhum ultrapoder `N^U/U` (`U` não-principal) satisfaz `T_S` — pelo lema da colagem (disjunção disjunta finita de fórmulas falsificáveis não é tautologia) + Łoś. O caso concreto "ultrapoderes" de H1 §4 fecha negativamente; modelos contáveis de `T_S` existem por Löwenheim–Skolem, mas não são ultrapoderes.
- **Teorema W-não-vazio (P):** para todo nome padrão `N` (com `2^ℓ < m`), `W_N ≠ ∅` — prova por interseção de subcubos ((S2) + (S4) + colagem padrão-finita). Nenhuma refutação barata via nome padrão: para `N` padrão, `[τ_N] = 1` e `[δ_N] = 1`, logo `[δ_N → τ_N] = 1`. Uma `T_f` refutante — se existir — precisa de um nome **não-padrão** com `W = ∅`.
- **Lacuna no Thm 2.1 de H1 (P):** a prova de H1 §2.2 forma "a extensão de `x` pela união dos `y_j`" supondo compatibilidade que a definição de "coberto" (§2.1) não fornece — é a obstrução de B-std (Φ-satisfatibilidade). Versão corrigida com a hipótese exata (J) (implicada por `W ≠ ∅`, não por cobertura): se `T_f` padrão-finito tem refutação EF interna e vale (J), então `EF ⊢ φ` em `M_0`. Corolário: toda `T_f` refutante viola (J) e contém algum `N_j` com `W_{N_j} = ∅` (não-padrão, pelo §4).
- **Cor. 2.2 — não se obtém de T_f refutante pela rota de H1 (P):** a autologia em índice novo fica como questão independente **(Q-aut) (C, nova)** — existe `N` e `v` (externa) com `i = code(N,v) ∉ M_0`, `i < m` (em `M[G]`), tais que `(α)_i` não tem falsificador em `M_0`? Ambiguidade 8 registrada (segunda parte): H1 §§2.1–2.2 não fixa o alcance de `v` em "coberto" nem o sentido de "real" em "falsificador real"; o Cor. 2.2 escreve `i := code(N_j,v) ∈ M` e, na mesma frase, `(i ∉ M: …)` — os dois `M` não podem ser o mesmo.
- **(A) vs. (B) reenquadradas (P):** (B) — só refutações globais, não-padrões — equivale a ¬no-G, i.e., a ¬Q-compactness. (A) precisa de **três** gaps, não dois: no-G/Q-compactness, (Q-aut), extração. Uma Q-compactness "barata" (via (Q-W)) daria só o primeiro item.
- **Dicotomia N.2/N.3 (C), inalterada.**
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*): Q-compactness é sobre refutações finitas internas de `𝒯`, não sobre M.2/N.1.

**O que isto NÃO fecha:** Q-compactness, (Q-aut), extração do Cor. 2.2, (D-loc), N.2/N.3, R-α, R-β, H-χ — todos (C), inalterados. O flip (Caso 2 da tricotomia) segue condicional ao fecho por substituição de pps fortes ([Kra25, Thm. 2.4.4], citado em [K19] §1, conteúdo não verificado diretamente).

**Próximos passos:** (1) **(Q-W)** — nome não-padrão com `W = ∅` e `[δ_N] = 1` (obstáculo: colagem M-finita); (2) **(Q-aut)** — a autologia em índice novo; (3) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (4) **correções no dossiê** — D-3 (Q-compactness segue de (C-coord)); H1 §2.1–2.2 (ambiguidade 8; Thm 2.1 com (J)).

## 16. Adendo — (Q-W) respondida: Q-compactness provada, no-G provado, (B) refutada (10/12/2026)

**O que foi registrado (10/12/2026):** a (Q-W) foi trabalhada e o resultado está num arquivo novo — `krajicek_ddp/c-coord-q-w.md` (enunciado precisado, testemunha, vereditos e consequências) — registrado no `INDICE.md` v6.68.

**Vereditos:**

- **(Q-W) respondida SIM (P):** existe nome não-padrão `N` com `W_N = ∅` e `[δ_N] = 1`; testemunha: o seletor `N_s` (M.2). `W_{N_s} = ∅` por autoderrota do seletor — `code(N_s, q) = s(q)` é mau para o próprio `q` (laço ou default `0`). `[δ_{N_s}] = 1` em `B(p)` por invariante de laço direto — prova de tamanho `O(|α|)` (polinomial), em `M_0`, sem colidir com L.3′ (que exclui provas **padrão**). A construção de evitação `N_{i₀}` era a ferramenta errada para (Q-W): `W_{N_{i₀}} = {i*} ≠ ∅` por construção.
- **Q-compactness PROVADA (P):** `T_f = {δ_{N_s} → τ_{N_s}}` é unitário (logo padrão-finito), está em `𝒯`, e `[⋀T_f] = [¬δ ∨ τ] = 0` (pois `[δ] = 1` e `[τ] = 0`, este via `[τ_N] = 1 ⟺ W_N ≠ ∅`) — refutação EF interna em `M_0`. O obstáculo da colagem M-finita foi **contornado, não superado**: `W = ∅` vem da autoderrota do seletor e `[δ] = 1` do invariante de laço; a colagem seria necessária para provar `W_N ≠ ∅` em geral — o oposto do que (Q-W) pede.
- **Teorema 1.1 (no-G) PROVADO (P), via Q-equiv:** nenhuma `G` universal realiza `𝒯`. Isto **não** preenche a lacuna do passo (2) de H1 — a prova de H1 continua lacunar; o teorema é provado por outra rota (via o `T_f` exibido), sem passar por (C-coord).
- **Alternativa (B) de H1 §3.3 REFUTADA (P):** (B) ⟺ ¬Q-compactness. A alternativa (A) fica viva, mas agora com **dois** gaps, não três: (Q-aut) + extração.
- **Dicotomia N.2/N.3 (C), inalterada:** (C1′) segue aberta — o `T_f` exibido viola (J), logo não alimenta o Teorema 2.1-corrigido e o Cor. 2.2 não segue daqui.
- **M.4 refutada (P):** a conjectura (C) de `M_canto_adversarial.md` §3 — refutação interna de `{C_{N_s}}` "plausivelmente não-provável" — está provada. O que permanece de M.4: "sem refutação **genuína**" (L.3′ — nenhuma prova padrão) e a insatisfatibilidade semântica.
- **D-3, segunda correção (P):** Q-compactness vale **incondicionalmente**, não só sob (C-coord). O registro de D-3 nos §§14–15 deve ser lido com esta correção.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*): (Q-W) é sobre refutações finitas internas de `𝒯`, não sobre M.2/N.1.

**Caveat honesto — Ambiguidade 9 (nova):** o veredito usa a convenção operativa pós-Q1 (`[τ_N]` via representante constante). Sob a leitura **literal** de H1 §1.1 (`τ_N` como a disjunção sobre todos os `q`), a refutação interna exigiria prova de `¬(big-OR)` de tamanho `~2^t`, cuja existência em `M_0` é aberta — M.4 tem razão sob essa leitura. A desambiguação de H1 §1.1 fica como item de fundação, antes de qualquer uso da refutação fora de `B(p)`.

**O que isto NÃO fecha:** (Q-aut), extração do Cor. 2.2, (D-loc), N.2/N.3, R-α, R-β, H-χ, Ambiguidade 9 — todos (C), inalterados. O flip (Caso 2 da tricotomia) segue condicional ao fecho por substituição de pps fortes ([Kra25, Thm. 2.4.4], citado em [K19] §1, conteúdo não verificado diretamente).

**Próximos passos:** (1) **(Q-aut)** — a autologia em índice novo, agora o gargalo da rota para (C1′); (2) **extração** — Cor. 2.2 → estudante sob p-boundedness; (3) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado (para este `T_f`, (D-loc) vale vacuamente — `ν_G(τ_{N_s}) = 0` para todo `G` — e não ajuda o passo (2)); (4) **Ambiguidade 9** — desambiguar H1 §1.1.

## 17. Adendo — (Q-aut) aberta e subdeterminada: Thm 2.1 de H1 falso, Cor. 2.2 quebrado (10/12/2026)

**O que foi registrado (10/12/2026):** a (Q-aut) foi trabalhada e o resultado está num arquivo novo — `krajicek_ddp/c-coord-q-aut.md` (enunciado precisado, vereditos, o gargalo `D` e as consequências) — registrado no `INDICE.md` v6.69.

**Vereditos:**

- **(Q-aut) ABERTA (C) e subdeterminada (P):** despida da derivação quebrada, a pergunta é sobre o circuito-projeção `D` em índices novos — e `D` **não está especificado no dossiê** (**Ambiguidade 10, nova**). (S1)–(S4) não restringem `D` em índices novos: se `D(α,i)` devolve um disjunto antigo ou `⊥` para `i` novo, (Q-aut) = NÃO; se devolve `⊤` para algum `i` novo, (Q-aut) = SIM. O passo que a decide é **fixar `D`** (exibir o circuito, ou adotar a convenção de codificação de [K19]/[Kra98]). O teste `N_s` não decide: o `G` de E-flex dá `s(ν_G) = i_0 ∈ M_0` (índice antigo), e um `s(v)` novo exigiria `v` satisfazendo um disjunto novo e falsificando todos os antigos abaixo dele — sem construção e sem prova de impossibilidade. A hipótese (J) não dá alavanca: quantifica só sobre `x* ∈ M_0` e nomes em `M_0`.
- **"Coberto" é trivial (P):** todo nome é coberto, por (S4) — a hipótese "todos os `N_j` cobertos" do Thm 2.1 original é **vacua**. Isto é mais forte que o diagnóstico de "lacuna" do §15: a cobertura não só não implica a compatibilidade com `x` de que a prova precisa — ela é automática. O que a prova realmente precisaria (falsificadores compatíveis com `x`) é a obstrução Φ de B-std.
- **Thm 2.1 original de H1 FALSO (P), não só lacunar:** testemunha: o `T_f = {δ_{N_s} → τ_{N_s}}` de (Q-W) refuta, seu único nome `N_s` é coberto, e o teorema concluiria `EF ⊢ φ`, contra o item (1). A prova falha no passo da "união compatível": para `N_s`, o falsificador de `(α)_{s(x)}` é incompatível com `x`, que satisfaz `(α)_{s(x)}` por definição do seletor. Caveat (Ambiguidade 9): sob a leitura literal de `τ_N`, o teorema volta a ser apenas lacunar. A versão **corrigida** com (J) sobrevive (o `T_f` de (Q-W) viola (J)).
- **Cor. 2.2 não segue de `T_f` (P):** derivação quebrada na raiz — sua premissa ("algum `N_j` não-coberto") é impossível pelo item anterior, e "`i ∈ M` e `i ∉ M`" é incoerente como escrito (Ambiguidade 8). O Cor. 2.2, como consequência de `T_f`, está morto; a autologia sobrevive só como questão independente — (Q-aut).
- **Glosa do Cor. 1.2 refutada (P):** a glosa ("índice novo `i < m` em `M[G]` com `(α)_i` não-falsificado em `M[G]`") é o contrapositivo da direção ⟸ do "Sentido", já refutada; testemunha: `N_s` + `G` de E-flex — `ν_G(τ_{N_s}) = 0` mas `(α)_{i_0}` é falsificado em `M[G]` pelo lema da transferência. A afirmação principal do Cor. 1.2 sobrevive (segue do no-G, agora provado); só a glosa deve ser retirada ou reescrita.
- **(A) fica com a extração órfã de premissa (P):** a lista correta de gaps, após (Q-W) e este documento, é "**(Q-aut) + extração**" — e (Q-aut) é uma questão sobre `D`, não sobre compactude. Se (Q-aut) = NÃO, a rota H1 para (C1′) morre (decisão só por R-α/R-β); se SIM, (A) segue precisando da extração.
- **Dicotomia N.2/N.3 (C), inalterada.**
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*): (Q-aut) é sobre a autologia em índice novo, não sobre M.2/N.1.

**Correções no dossiê registradas:** Thm 2.1 original (falso, não só lacunar); Cor. 2.2 (derivação quebrada); Cor. 1.2 (glosa refutada); D-2/D-3 (lista de ingredientes — "Q-compactness + extração" passa a "(Q-aut) + extração"); Ambiguidade 10 (registrar `D`).

**O que isto NÃO fecha:** (Q-aut), extração do Cor. 2.2, (D-loc), N.2/N.3, R-α, R-β, H-χ, Ambiguidade 9, Ambiguidade 10 — todos (C), inalterados.

**Próximos passos:** (1) **Fixar `D`** — exibir o circuito-projeção e computar seu valor em índices novos; (2) **extração** — reformular sem o Cor. 2.2 como premissa; (3) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (4) **Ambiguidade 9** — desambiguar H1 §1.1; (5) **Ambiguidade 10** — registrar `D`.

## 18. Adendo — D fixado como projeção de lista padrão; (Q-aut) segue aberta (10/12/2026)

**O que foi registrado (10/12/2026):** o passo "fixar `D`" foi trabalhado e o resultado está num arquivo novo — `krajicek_ddp/c-coord-fixar-d.md` (definição fixada, os três lemas de não-decisão, (Q-aut) reenquadrada, decisões (K1)/(K3)) — registrado no `INDICE.md` v6.70.

**Vereditos:**

- **`D` fixado (P):** `D(α,i) := (α)_i`, a i-ésima string na lista codificada por `α`, onde `len(α) = m` — a projeção de lista padrão de [K19] v5 §4, passos (3)–(4) (A): "(y)_i e (z)_i denotam a i-ésima string na lista codificada por y, z" e, substituindo `y := α`, o quantificador `∀i<len(y)` vira `⋀_{i<m}`. Corroborado pelo reparo de J1_referee §C (que já tratava `(α)_i` como projeção dada) e pela convenção `dget` do Lean do dossiê (acesso total, `⊥` fora do domínio).
- **(Q-aut) segue ABERTA (C) — a fixação não a decide (P):** (1) o default `⊥` não se aplica a índices novos — índices novos satisfazem `i < m = len(α)`, logo estão *dentro* do domínio; (2) (S1)–(S4) não restringem `D` em índices novos — os quantificadores variam só sobre `M_0`; (3) nenhum circuito PV pode dar default em índices novos — "`x ∈ M_0`" não é definível em `M[G]` por fórmula limitada (cofinalidade + `Σ^b_1`-elementaridade de [Kra98, Thm 4.1]). Logo (Q-aut) virou **fato sobre o código `α`**, não sobre os axiomas: os valores de `D` em índices novos são as entradas armazenadas da lista, e nada no material decide se alguma é tautologia. Os dois desfechos seguem compatíveis (P); a independência plena por dois modelos é trabalho aberto (C).
- **Ambiguidade 10 respondida quanto à definição (P); Ambiguidade 11 (nova):** os valores de `D(α,i)` para `i < m` em `M[G]` com `i ∉ M_0` não são determinados pelos axiomas nem pela definição de `D` — são fatos sobre o código `α` no modelo dado.
- **Decisões mínimas apresentadas, não adotadas:** **(K1)** hipótese de mansidão de `α` (a extensão `M[G]` preserva (S4)) → (Q-aut) = NÃO, mas mata a rota H1 para (C1′); **(K2)** projeção guardada — rejeitada como definição de `D` (não implementável como circuito PV); **(K3)** aceitar (Q-aut) aberta por modelo (default recomendado) → (A) precisa dela como hipótese explícita. A escolha é de Euzébio.
- **(A) e dicotomia N.2/N.3 (C), inalteradas:** a extração segue órfã de premissa; a lista de gaps continua "(Q-aut) + extração" — agora com (Q-aut) precisamente localizada (Ambiguidade 11) e com a decisão (K1)/(K3) pendente. (D-loc) inalterada (não depende de `D` em índices novos).
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (Q-aut), extração do Cor. 2.2, (D-loc), N.2/N.3, R-α, R-β, H-χ, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) **Decisão (K1)/(K3)** — ou construção de modelos com cada desfecho de (Q-aut); (2) **extração** — reformular sem o Cor. 2.2 como premissa; (3) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (4) **Ambiguidade 9** — desambiguar H1 §1.1; (5) **Ambiguidade 11** — valores de `D` em índices novos.

## 19. Adendo — N.2/N.3 direto: (K1) é (Q-aut) reescrita; Teorema G0; dicotomia segue aberta (10/12/2026)

**O que foi registrado (10/12/2026):** a dicotomia N.2/N.3 foi trabalhada diretamente, testando (K1) — a decisão pendente de `c-coord-fixar-d.md` §4 — e o resultado está num arquivo novo — `krajicek_ddp/c-coord-n2-n3-k1-k3.md` (Teorema K-equiv, três testes de (K1), Teorema G0, correção de alcance do lema da transferência, questão (Q-reach)) — registrado no `INDICE.md` v6.71.

**Vereditos:**

- **(K1) não é hipótese independente (P): é (Q-aut) reescrita (Teorema K-equiv)** — (K1) ⟹ (Q-aut) = NÃO, e (Q-aut) = NÃO ⟺ (K1) nos índices novos alcançáveis; a equivalência plena é condicional a **(Q-reach) (C, nova)** — todo índice novo é alcançável como `code(N,v)`? (condicional ao nome-identidade com `⌈log2 m⌉` circuitos de bit independentes; o índice novo do Teorema G0 já é alcançável, via `N_s`).
- **(K1) não decidida pelos três testes (P):** a transferência confirma (K1) só nos índices antigos e é silenciosa nos novos; o G de E-flex só realiza índice antigo; o `T_f` de (Q-W) é silencioso (a refutação não usa nem produz fatos sobre disjuntos novos).
- **Teorema G0 (P, novo):** existe `G` universal falsificando **todos** os disjuntos antigos; seu `s(ν_G)` é **novo** e `ν_G` satisfaz `(α)_{s(ν_G)}` — via o Lema (tautologia na extensão, P): `M[G] ⊨ Taut(α)` para todo `G` universal (M.1 + `Σ^b_1`-elementaridade). O caso (b) — genérico falsificando todos os disjuntos, antigos e novos — é **impossível (P)**, não apenas não-construído. Mesmo assim G0 é silencioso sobre (K1): satisfatibilidade na extensão não é falsificabilidade na base.
- **Correção de alcance do lema da transferência (P):** o alcance provado é `i ∈ M_0` (a prova usa (S4) em `M_0`); a refutação de ⟸ vale para `G` com `s(ν_G) ∈ M_0` — o G de E-flex basta como testemunha, então o teorema (⟸ falsa) **permanece**; só cai a frase "`G` universal qualquer" na prova. Correção de precisão, não retração.
- **Dicotomia N.2/N.3 (C), inalterada:** a decisão (K1)/(K3) é a bifurcação, não a decisão — se (K1) for adotada, a rota H1 morre (sem autologia não há o que extrair) e (C1′) só se decide via R-α (ou exibindo `EF ⊢ Taut(α)` diretamente, sem rota atual); se (K3) for mantida, a rota H1 vive condicionalmente a (Q-aut) SIM + extração reformulada. R-β segue com relação indeterminada e não decide diretamente.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (Q-reach), extração do Cor. 2.2, (D-loc), N.2/N.3, R-α, R-β, H-χ, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) **(Q-reach)** — decidir se todo índice novo é alcançável como `code(N,v)` (reduzido a: existe um nome com `⌈log2 m⌉` circuitos de bit independentes?); (2) **extração** — reformular sem o Cor. 2.2 como premissa (condicional a (Q-aut) SIM); (3) **auditoria de R-α** — N3 §2.4 contra o framework `B(p)`/padrão-finito; (4) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (5) **Ambiguidade 9** — desambiguar H1 §1.1; (6) **Ambiguidade 11** — valores de `D` em índices novos.

## 20. Adendo — (Q-reach) respondida SIM; Teorema K-equiv exato; N.2/N.3 segue aberta (10/12/2026)

**O que foi registrado (10/12/2026):** a questão (Q-reach) — o passo que tornaria exato o Teorema K-equiv — foi respondida SIM, e o resultado está num arquivo novo — `krajicek_ddp/c-coord-q-reach.md` (nome-identidade `N_id`, atribuição testemunha, corolário de realizabilidade por genérico, Teorema K-equiv exato, mapa estreitado de N.2/N.3) — registrado no `INDICE.md` v6.72.

**Vereditos:**

- **(Q-reach) respondida SIM (P)** — todo índice novo é alcançável; mais: todo `i < m` em `M[G]` é alcançável — via o nome-identidade `N_id = ⟨r_1,…,r_ℓ⟩` com `ℓ = ⌈log2 m⌉`, cujos circuitos são os próprios átomos `r_j` de `p` (H1 §1.1 define `p` incluindo `(r_i)_{i<m}` — os `r_i` são as variáveis livres de `φ(r)`, G2 §1, logo `m` átomos distintos); a atribuição testemunha `v(r_j) = bit_j(i)` (e `0` fora) é PV-definível a partir de `i`, logo está em `M[G]` (fechado sob funções PV, [Kra98, Thm 4.1]).
- **Caveat dissolvido (P):** o caveat de `c-coord-n2-n3-k1-k3.md` §2.3 — a premissa do nome-identidade não estava estabelecida — está dissolvido: a premissa vale via os `r_i`, não via os espelhos `a_s`; o tamanho de `|at(α)|` é **irrelevante** para (Q-reach). A resposta SIM vale em todo `M_0 ⊨ T_S`.
- **Corolário — realizabilidade por genérico (P):** para cada `i < m`, existe `G` universal com `ν_G(N_id) = i`; logo `S^univ_{N_id} = {i < m}` (filtro gerado pelos `ℓ` literais é próprio; Claims 1–2 estendem a ultrafiltro).
- **Teorema K-equiv EXATO (P):** **(K1) ⟺ ¬(Q-aut)**, sem ressalva de alcançabilidade — a decisão (K1)/(K3) é agora exatamente a decisão sobre (Q-aut), sem caveat.
- **N.2/N.3 (C), inalterada:** (Q-reach) não decide (Q-aut) — que segue um fato sobre o código `α` (Ambiguidade 11) — nem (C1′). O que muda é a **forma** da bifurcação: a lista de pontos de travamento de N.2/N.3 fica com um só item, (Q-aut).
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), extração do Cor. 2.2, (D-loc), N.2/N.3, R-α, R-β, H-χ, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) **extração** — reformular sem o Cor. 2.2 como premissa (condicional a (Q-aut) SIM); (2) **auditoria de R-α** — N3 §2.4 contra o framework `B(p)`/padrão-finito; (3) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (4) **Ambiguidade 9** — desambiguar H1 §1.1; (5) **Ambiguidade 11** — valores de `D` em índices novos.

## 21. Adendo — Extração reformulada E*: E*-S impossível; (A) bloqueada, não refutada (10/12/2026)

**Documento:** `krajicek_ddp/c-coord-extracao-reformulada.md` (10/12/2026).

- **Extração original MORTA (P)** — premissa impossível: o Cor. 2.2 não segue de `T_f` (derivação quebrada na raiz); "coberto" é trivial (todo nome é coberto, por (S4)); o Thm 2.1 original de H1 é FALSO, não só lacunar. H1 não enuncia a extração como teorema preciso (só pelo candidato X) e não especifica o que o estudante faz com a refutação — especificação incompleta.
- **Extração reformulada E* (condicional a (Q-aut) SIM)** — desambiguada em três formas, com veredito por forma:
  - **E*-S (estudante): IMPOSSÍVEL (P)** — nenhum estudante p-tempo vence `DD_P` na entrada `(π, α, m)` em número algum de rodadas (Lema 1: nenhum índice antigo é resposta válida, por (S4); Lema 2: as saídas do estudante estão em `M_0`); corrobora TF-2 de H1 §3.2; (Q-reach) não ajuda (o `v` que realiza o índice novo está em `M[G]`).
  - **E*-φ (interna): ABERTA (C)** — aponta para o lado errado (a autologia falsifica `φ` em `M[G]`, não a prova) e a única rota conhecida (Thm 2.1-corrigido) exige (J), que todo `T_f` refutante viola.
  - **E*-C (circuito): ABERTA (C)** — duplamente condicional (transferência do padrão [Kra98, Claim 1] não exibida; hipótese de não-reconhecibilidade não assumida para `M_0`).
  - **Candidato X: ABERTO (C)** — parte `δ_{N_s}` plausivelmente P-bounded (invariante de laço, `O(|α|)`); obstáculo exato na parte `¬τ_{N_s}` (prova ingênua `~2^t · poly(|α|)`, exponencial; prova uniforme/simbólica em EF não exibida); mesmo provado, X não fecharia a extração.
- **(A) BLOQUEADA (C), não refutada** — Q-compactness (P) + extração sem rota viva; a rota H1 para (C1′) está bloqueada na extração; declarar (A) morta seria overclaim.
- **Correção de D-2/D-3 (P)** — a lista de ingredientes de (A) passa a "(Q-aut) + extração", com a extração desambiguada em E*-S (impossível), E*-φ (aberta, lado errado), E*-C (aberta, duplamente condicional) e X (aberto).
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (D-loc), N.2/N.3, R-α, R-β, H-χ, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) **auditoria de R-α** — N3 §2.4 contra o arcabouço `B(p)`/padrão-finito; (2) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (3) **Ambiguidade 9** — desambiguar H1 §1.1; (4) **Ambiguidade 11** — valores de `D` em índices novos; (5) **decisão (K1)/(K3)** — de Euzébio, não um teorema.

## 22. Adendo — Auditoria de R-α: H-χ é (∗′); construção não fecha (10/12/2026)

**Documento:** `krajicek_ddp/c-coord-r-alfa.md` (10/12/2026).

- **R-α = lema (∗′) (N2 §2.4)** — existe `M_0 ⊨ T_PV` com (S2)(S3)(S4) verdadeiras e nenhum `e ∈ M_0` com `ValidDer(e, Taut(α̂))`; segue ABERTO (C).
- **Lacuna de N3 §2.4 relocalizada (P)** — a pergunta "χ_⊥ é omitível em toda M ⊨ T_S?" estava errada (mais forte que o necessário); a correta é **H-om-fin (nova)** — consistência de `A + (S2)(S3)(S4) + ∀x¬ValidDer(x, Taut(α̂))` para toda subteoria finita `A ⊆ T_PV`.
- **Lema F-sem-canto (P, novo)** — subconjuntos finitos sem `χ≡⊤` são consistentes (constantes novas como 0); subconjuntos finitos com `χ≡⊤` são consistentes ⟺ (∗′_fin) — **a compacidade não reduz a dificuldade (P, circular no sentido preciso)**.
- **Colagem padrão-finita (P, condicional)** — fecha a parte proposicional; não toca a parte Der/ValidDer — o gap estreita-se a um ponto exato.
- **H-χ é (∗′) (P)** sob a única reconstrução coerente de χ (`χ_⊥(x) := ValidDer(x, Taut(α̂))`; `χ≡⊤ := ∀x¬ValidDer(x, Taut(α̂))`) — N3 nunca define χ; os "dois itens" de N3 §6 colapsam em um.
- **Construção não fecha (P)** — a rota do submodelo trava na escolha simultânea dos falsificadores para todos os `i < m` com o fecho PV evitando `D = {e : ValidDer(e, Taut(α))}`; a coleção M-finita é indispensável ali (K.2 bloqueia a versão interna; a externa fica aberta (C)).
- **Level-2 de N3 §7.6-2 INVIÁVEL (P)** como enunciado — nenhum α padrão existe; corrigido: só regressão do mecanismo.
- **Correções de N3 (P)** — §2.4 (pergunta), §6 (dois itens → um), §7.6-2 (Level-2), N2 §2.4 (separação de tamanhos como plausibilidade, não prova).
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (D-loc), N.2/N.3, R-β, Ambiguidades 9 e 11 — todos (C), inalterados. R-α segue rota viva fora de H1 — sobrevive mesmo se (K1) for adotada.

**Próximos passos:** (1) **(∗′_fin)** — a questão de evitação (§4.1) ou uma obstrução finita; (2) **R-β** — compressão `P→EF`; (3) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (4) **Ambiguidade 9** — desambiguar H1 §1.1; (5) **Ambiguidade 11** — valores de `D` em índices novos; (6) **decisão (K1)/(K3)** — de Euzébio, não um teorema.

## 23. Adendo — (∗′_fin) aberta: evitação sem argumento nem obstrução (10/12/2026)

**Documento:** `krajicek_ddp/c-coord-r-alfa-fin.md` (10/12/2026).

- **(∗′_fin) = versão finita de R-α** — dado `M ⊨ T_S` com testemunha `e₀` de `ValidDer(e₀, Taut(α))`, existe uma escolha de falsificadores `y_i` (um por `i < m`) cujo fecho PV evita `D = {e : ValidDer(e, Taut(α))}`? Segue ABERTA (C).
- **Sem argumento nem obstrução visíveis (C)** — cada `y_i` interage com os demais via termos PV, que podem cair em `D`; K.2 bloqueia só a coleção interna, não a externa; a separação de tamanhos de N2 §2.4 dá plausibilidade, não prova.
- **R-α segue aberto exatamente nesse ponto de evitação (C)**; **N.2/N.3 segue ABERTA (C)** com (Q-aut) e (∗′_fin) como travamentos independentes.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (D-loc), N.2/N.3, R-β, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) **R-β** — compressão `P→EF`; (2) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (3) **Ambiguidade 9** — desambiguar H1 §1.1; (4) **Ambiguidade 11** — valores de `D` em índices novos; (5) **decisão (K1)/(K3)** — de Euzébio, não um teorema.

## 24. Adendo — Auditoria de R-β: aberta e mal enunciada; atalho (Q-W)+N.1 bloqueado (10/12/2026)

**Documento:** `krajicek_ddp/c-coord-r-beta.md` (10/12/2026).

- **R-β desambiguado (P)** — "comprimir `π` aberta para EF" funde três perguntas nunca separadas: **R-β1** simulação (`P ⊢ α` aberta dá `EF ⊢ α` aberta? — nem a convenção de "EF provar uma fórmula aberta" está fixada); **R-β2** fechamento (`EF ⊢ α` aberta dá `EF ⊢ Taut(α)` fechada?); **R-β3** tamanho (a prova é `≤ poly(|α|)` ou apenas não-padrão `≥ 2^{at(α)}`?).
- **Correção bibliográfica (P)** — N1 §0.3, citado como o bloqueio, não existe como seção; o conteúdo vive em N1 §0 item 3 e §4.
- **Dois bloqueios empilhados (P)** — R-β1 já é (C) por si só; mesmo que o fechamento fosse resolvido, a simulação restaria, e vice-versa.
- **Rota natural do fechamento morta por K.2, sem impossibilidade provada (P)** — passar da prova esquemática ao big-and fechado exige coletar instâncias por-`v` (coleção sharply-bounded, indisponível em `M_0`); mas uma prova uniforme/simbólica contornaria a coleção — nenhuma foi exibida nem refutada.
- **K.2 mata só o esquema global BB (P)** — sobrevivem instâncias particulares de coleção, coleção externa e provas uniformes; a "montagem particular" é o nome desse espaço, não uma construção.
- **Obstáculo de tamanho colapsa no candidato X (P)** — a prova ingênua enumera `~2^t` casos; a prova uniforme/simbólica não está exibida.
- **Adendo §6 (P)** — o atalho (Q-W)+N.1 está **bloqueado**: a travessia é a prova literal de `¬τ_{N_s}`, de tamanho `~2^t`, cuja existência em `M_0` é aberta (Amb. 9, localizada na ponte de N.1); relações exatas R-β/(C1′); mecanismo do carregador `e_T` explicitado (C); correção da equivalência de q-compactness §1 — a direção ⟸ é completude de EF relativa a `B(p)`, aberta para `T_f` não-padrão.
- **R-β segue ABERTA (C) e mal enunciada**; **N.2/N.3 inalterada (C)** — travamentos independentes: (Q-aut), (∗′_fin) e R-β.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (∗′_fin), (D-loc), N.2/N.3, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (2) **Ambiguidade 9** — desambiguar H1 §1.1 (convenção operativa vs. leitura literal); (3) **Ambiguidade 11** — valores de `D` em índices novos; (4) **decisão (K1)/(K3)** — de Euzébio, não um teorema.

## 25. Adendo — (Q-aut) por construção de modelos: nenhum dos dois modelos construído; falta o toolkit β (10/12/2026)

**Documento:** `krajicek_ddp/c-coord-q-aut-modelos.md` (10/12/2026).

- **Modelo SIM — trava no levantamento do código (C)** — realização de tipos **impossível (P)**: o tipo `{x < m} ∪ {x ≠ a : a ∈ M_0} ∪ {∀y ¬Fals(y, (α)_x)}` não é finitamente satisfatível em `M_0` — por (S4), nenhum elemento de `M_0` satisfaz `∀y ¬Fals`; compactness com predicado do modelo-base **circular (P)** — a satisfatibilidade finita é o mesmo problema (mesma circularidade da auditoria de R-α); computação CRT na extensão **provada (P)** — existe `c' ∈ M[G]` com `(c')_i = (α)_i` para `i ≠ j` e `(c')_j = ⊤` — mas `c'` vive em `M[G]`, não em `M_0`; falta um modelo-base `A ∋ c'` com `j ∉ A` e `A ⊨ T_S`.
- **Modelo NÃO — trava no controle uniforme (C)** — nenhum esquema uniforme PV controla os índices novos **(P)** (prescrever valores "nos novos" exige distinguir velho de novo, impossível por fórmula limitada); overspill **falha (P)** (as aproximações controlam só standard-finitamente muitos índices); rota vacua **fechada (P)** (o Teorema G0 garante índices novos abaixo de `m`); rota viva — **falsificadores periódicos (C)**, esquema enunciado, construção aberta.
- **O lema que falta para os dois — o toolkit da codificação β (C)** — (C-β1) toda sequência PV-definível limitada de comprimento `m` tem código; (C-β2) independência dos valores em índices distintos (CRT). Fatos padrão da aritmética limitada, mas não estabelecidos no dossiê — e [K19] não fixa a codificação (a forma β do §2.3 é hipótese a verificar contra Kra95/Kra19).
- **(Q-aut) segue ABERTA (C)**; **N.2/N.3 inalterada (C)** — travamentos independentes: (Q-aut), (∗′_fin) e R-β. K-equiv exato inalterado (P); a decisão (K1)/(K3) continua de Euzébio.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (∗′_fin), R-β, (D-loc), N.2/N.3, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) **fixar a codificação β** — ler a definição de sequência/projeção em Kra95 (§2) e Kra19 (§1) e provar (C-β1)/(C-β2); (2) **levantamento do código (SIM)** e **falsificadores periódicos (NÃO)**; (3) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (4) **Ambiguidade 9** — desambiguar H1 §1.1 (convenção operativa vs. leitura literal); (5) **Ambiguidade 11** — valores de `D` em índices novos; (6) **decisão (K1)/(K3)** — de Euzébio, não um teorema.
## 26. Adendo — Codificação β fixada: (C-β1) e (C-β2) provadas; SIM segue bloqueado, NÃO avança um passo (10/12/2026)

**Documento:** `krajicek_ddp/c-coord-fixar-beta.md` (10/12/2026).

- **Codificação β fixada (P)** — função β de Gödel padrão: código `w = ⟨⟨c,b⟩, n⟩`, `(w)_i = rem(c, 1+(i+1)b)` para `i < n`, `0` fora (convenção de totalização do dossiê, mesma do `dget`); compatível com D-fixado (`D(α,i) = (α)_i` é a projeção β) e **descarrega a hipótese de codificação** de `c-coord-q-aut-modelos.md` §1. Corroboração aberta (A): Buss, Razborov, notas de Cambridge; Kra95 cap. 2 "Preliminaries" e Kra19 cap. 1 §§1.1–1.2 localizados. Caveat: a subseção exata de Kra95 §2 onde β é definida não foi lida diretamente (fora do preview acessível) — verificação residual, sem efeito nos vereditos.
- **(C-β1) PROVADA (P)** — forma funcional em PV: dada sequência PV-definível com `n ≤ |t|` e entradas limitadas, o código é computado por função PV (coprimalidade dos módulos `d_i = 1+(i+1)b` com `b = K!`; CRT por indução via Bézout); forma existencial, teorema de `S^1_2` (Buss). A hipótese `n ≤ |t|` é exatamente o caso do dossiê (`m ≤ |α|`).
- **(C-β2) PROVADA (P)** — mudar uma entrada preservando as demais, por função PV de `(w, j, v)`; o Lema CRT de `c-coord-q-aut-modelos.md` §2.3, com a hipótese de codificação descarregada.
- **Modelo SIM — nada de novo (C)** — o CRT dá o código `c'` na extensão `M[G]`; o levantamento do código continua sendo o travamento. **Lema da testemunha antiga (P, novo)** — nenhum conjunto definível por fórmula limitada com parâmetros em `M_0` que contenha um índice novo deixa de conter um antigo; nenhuma prescrição PV uniforme pode pôr `⊤` só em índices novos.
- **Modelo NÃO — avança um passo (P), não fecha (C)** — o passo de codificação da construção periódica está dado por (C-β1); falta o **falsificador por classe (C, novo)** — para cada classe `j < k`, precisa existir um `φ_{i'}` satisfatível fora da classe; nada em (S1)–(S4) garante isso.
- **(Q-aut) segue ABERTA (C)**; **N.2/N.3 inalterada (C)** — travamentos independentes: (Q-aut), (∗′_fin) e R-β. K-equiv exato inalterado (P); a decisão (K1)/(K3) continua de Euzébio. **Ambiguidade 11 inalterada (P)** — os valores de `D` em índices novos agora têm forma explícita: os restos `rem(c, 1+(i+1)b)` do código β de `α`.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (∗′_fin), R-β, (D-loc), N.2/N.3, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) **falsificador por classe (NÃO)** e **levantamento do código (SIM)**; (2) **(D-loc)** — a forma local de (C-coord) para os nomes de um `T_f` dado; (3) **Ambiguidade 9** — desambiguar H1 §1.1 (convenção operativa vs. leitura literal); (4) **Ambiguidade 11** — valores de `D` em índices novos; (5) **decisão (K1)/(K3)** — de Euzébio, não um teorema.

## 27. Adendo — (D-loc): pergunta parametrizada por `T_f`; reparo do passo (2) indisponível na forma necessária (10/12/2026; enviado 12/12/2026)

**Documento:** `krajicek_ddp/c-coord-d-loc.md` (10/12/2026).

- **(D-loc) em geral é `T_f`-dependente (P)** — vale para alguns `T_f` refutantes, falha para outros; não é uma pergunta sim/não, é parametrizada por `T_f`, com critério exato (cobertura dos nomes).
- **Instância positiva não-vacua SIM (P)** — `T_f^⊤` com o nome constante `N_⊤`; mas a instância é degenerada (`N_⊤` realiza só o índice 1) e não carrega o passo (2).
- **Contraexemplo local SIM (P)** — `T_f'` com `N_{i₀}`.
- **Como reparo do passo (2): não disponível na forma necessária (P)** — o passo (2) precisa de coordenação para os nomes canônicos que realizam `i = ν_G(N)` arbitrário, e esses são os nomes ruins (`N_{i₀}`) ou abertos: para `T_f ∋ N_id`, (D-loc) ⟺ cobertura de `N_id`, **(C) aberta**.
- **N.2/N.3 (C), inalterada.**
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (∗′_fin), R-β, N.2/N.3, Ambiguidades 9 e 11 — todos (C), inalterados.

**Próximos passos:** (1) Ambiguidades 9 e 11 (adendo §28); (2) decisão (K1)/(K3), de Euzébio; (3) falsificador por classe (NÃO) e levantamento do código (SIM).

## 28. Adendo — Ambiguidades 9 e 11: uma resolvível por decisão, outra não resolvível por prova; independentes (10/12/2026; enviado 12/12/2026)

**Documento:** `krajicek_ddp/c-coord-amb-9-11.md` (10/12/2026).

- **Amb. 9 — resolvível por decisão (P)**: fixar H1 §1.1 na convenção operativa de `[τ_N]` (`[τ_N] = 1 ⟺ W_N ≠ ∅`, representante constante em `B(p)`), preservando Q-compactness, no-G e as refutações de (B) e M.4 como vereditos no nível de `B(p)`; a leitura literal vira a questão aberta separada **(Q-τ-lit) (C)** — a refutação interna exigiria a prova de `¬(big-OR)`, de tamanho `~2^t`, cuja existência em `M_0` é aberta. Se a leitura literal fosse canônica, os quatro vereditos reverteriam a abertos.
- **Amb. 11 — não resolvível por prova a partir dos axiomas (P)**: os valores de `D` em índices novos são fatos sobre o código `α`, não determináveis pelos axiomas; as vias são a decisão **(K1)/(K3)** ou a construção de dois modelos (C) — e a construção decidiria a realizabilidade, não o valor no `M_0` dado.
- **Independência (P)** — Amb. 9 afeta Q-compactness/no-G/(B)/M.4; Amb. 11 afeta (Q-aut)/rota H1 e a decisão (K1)/(K3); nenhuma resolução de uma toca na outra.
- **O que falta são decisões de Euzébio** (adotar a convenção operativa em H1 §1.1; (K1)/(K3)), não um teorema.
- **N.2/N.3 e (C1′) (C), inalteradas** — travamentos independentes: (Q-aut), (∗′_fin) e R-β.
- **DD16 não altera DD7** (M.2/N.1 firmes sob R1*).

**O que isto NÃO fecha:** (C1′), (Q-aut), (∗′_fin), R-β, N.2/N.3, (Q-τ-lit) — todos (C), inalterados.

**Próximos passos:** (1) decisão de Euzébio sobre a convenção operativa (Amb. 9) e edição de H1 §1.1; (2) decisão (K1)/(K3) (Amb. 11); (3) falsificador por classe (NÃO) e levantamento do código (SIM).
