# (C-coord) — o que ficou em aberto após E-flex: (E-v) alt-total, B-std, ⟸, residuais e DD16

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "faça o que ficou em aberto", na ordem registrada
em `c-coord-rota-e.md` §8.9.
**Documentos anteriores:** `c-coord-forcing-contraexemplo.md` (§§0–8);
`c-coord-rota-e.md` (§§0–8, incl. §8: E-flex provado (P), Teorema E1 incondicional
sob R1); `q1-plano-fechamento.md` (§§1–8).
**Fontes do dossiê verificadas nesta sessão (cópia preservada, somente leitura):**
`J2_ponto_fixo.md` §§1–3; `H1_colecao_refutacao.md` §§1–3; `N1_refutacao_interna_CN_s.md`
§§0–4; `N2_residuals_RA_RB.md` §§0–7; `N3_construction_compactness_chi_top.md` §0.1, §2.
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Nenhum teorema
novo é afirmado aqui sem marcação. Regras da casa (`AGENTS.md` do dossiê) respeitadas:
taxonomia A/P/C em todo enunciado, rodada de referee hostil (§6), nenhum resultado
retraído usado, nenhuma afirmação sobre Lean além do modelo de brinquedo (não tentado aqui).

---

## 0. Vereditos em uma tabela

| # | Item | Veredito | Em uma frase |
|---|---|---|---|
| 1 | (E-v) sob a alternativa-total | **ABERTO (C)** — desambiguação pendente | Os dois desdobramentos da condição de disparo dão vereditos opostos; o esboço original mirava o alvo errado |
| 2 | B-std (cobertura, nomes padrão) | **ABERTO (C)** — reduzido a satisfatibilidade conjunta | Cobertura ⟺ `Φ_{N,i}` satisfazível para todo `i ∈ S_N^univ`; caso disjunto provado (P) |
| 3 | Direção ⟸ do "Sentido" | **REFUTADA (P)** sob R1, alt-total e merge+(a); aberta sob merge+(b) e, no padrão, sob alt-total | `N_s` refuta ⟸: RHS vale por (S4), LHS falha por M.2; o "Sentido" falha nas duas direções no não-padrão |
| 4 | N.2/N.3, R-α, R-β, H-χ, Q-compactness | **(C), inalterados** | Nenhum estado muda; E-flex bloqueia a rota H1/passo (2) e deixa uma auditoria metodológica para R-α/H-χ |
| 5 | DD16 | **Formulada (P)** — pronta para o INDICE | Frente nova: E1 fechado (P); B-std e (E-v) alt-total abertos (C) |

---

## 1. (E-v) sob a alternativa-total — aberta (C), com os dois ramos decididos

### 1.1 O que falta decidir: a condição exata de disparo

A condição de disparo de um disjuncto sob a alternativa-total **não está fixada em
J2 §1** (P — verificado por leitura: J2 §1 diz só que, sob a alternativa, `τ_N`
passa a depender de `v` e "J.6-a: qualquer `v*`" colapsa; J2 §2 Nota diz que
`τ_N(v)` "pode exigir compatibilidade de `g_{i*}` com a parte-a de `v`" — sem
enunciar a condição). `c-coord-rota-e.md` §3 registra a mesma lacuna. Há dois
desdobramentos naturais, e eles dão vereditos **opostos** para (E-v):

> **Leitura G — global (C).** O disjuncto de `q` dispara sob `v` sse `q` concorda
> com `v` em **todos** os átomos-espelho `a_s` e `Fals(q, (α)_{code(N,q)}) = 1`.
> É a leitura literal de "`q ⊗ ν_G = q` nos átomos-espelho" (`c-coord-rota-e.md` §3).

> **Leitura L — local (C).** O disjuncto de `q` dispara sob `v` sse `q` concorda
> com `v` nos espelhos de `at((α)_{code(N,q)})` — só nos átomos que o disjuncto
> lê — e `Fals(q, (α)_{code(N,q)}) = 1`. É a leitura sugerida pela Nota de J2 §2
> (compatibilidade do falsificador `g_{i*}` com a parte-a de `v`, i.e., no
> overlap onde ambos estão definidos).

Sob R1 as duas coincidem com a leitura padrão (disjunctos são condições fechadas);
a distinção só morde sob a alternativa. **Enquanto G vs. L não for decidida,
(E-v) sob a alternativa-total não pode ser decidida.**

### 1.2 Ramo global: (E-v) refutada para `N_{i₀}` (P, condicional à leitura G)

> **Teorema (ramo G, (P)).** Sob a leitura G, para todo `G` universal com
> `s(ν_G) = i₀`, tem-se `ν_G(τ_{N_{i₀}}) = 0`.

*Prova.* Seja `q'` compatível com `ν_G`, i.e., `q'(s) = ν_G(a_s)` para todo
`s ∈ At(α)` (os átomos de `α` estão entre os `a_s` — H1 §1.1). Então, para cada
`j`, `Fals(q', α_j) = 1 ⟺ ν_G(α_j) = 0` (a avaliação de `α_j` sob `q'` coincide
com a avaliação sob `ν_G` nos espelhos). Como `s(ν_G) = i₀`, tem-se
`ν_G(α_j) = 0` para `j < i₀` e `ν_G(α_{i₀}) = 1`; logo `Fals(q', α_j) = 1`
para `j < i₀` e `¬Fals(q', α_{i₀})`, i.e., `s(q') = i₀`, i.e.,
`t(q') = code(N_{i₀}, q') = i₀`. O disjuncto de `q'` exigiria
`Fals(q', α_{i₀}) = 1` — falso. Como `q'` era arbitrário, nenhum disjuncto
dispara. ∎

**Corolário (P, condicional à leitura G).** `N_{i₀}` **não** testemunha
¬(C-coord)^tot sob a alternativa-total: o antecedente `ν_G(τ_N) = 1` falha
para todo `G` com `ν_G(N) = i₀` — e `S^univ ∖ W = {i₀}`, logo nenhum outro
`G` serve para este nome. **(E-v) refutada para `N_{i₀}` na leitura G.**

### 1.3 Ramo local: (E-v) provada para `N_{i₀}` (P, condicional à leitura L + E-flex⁺)

Primeiro, o lema que estende E-flex no único caso em que ele não basta:

> **Lema E-flex⁺ (P).** Existe `G` universal com `s(ν_G) = i₀` **e**
> `ν_G(α_{i*}) = 0`.

*Prova.* Se `i* < i₀` (caso `i₀ ≠ 0`, `i* = 0`), é automático de E-flex
(`ν_G(α_j) = 0` para `j < i₀`). Se `i* > i₀` (só quando `i₀ = 0`, `i* = 1`),
estenda a semente de E-flex para `T⁺ = {α_0, ¬α_1}`: os subconjuntos
padrão-finitos são satisfazíveis — `{α_0}` pelo Lema E-α, `{¬α_1}` por (S4),
`{α_0, ¬α_1}` por colagem (átomos disjuntos, (S2)) — logo o filtro é próprio
(mesmo argumento de `c-coord-rota-e.md` §8.3) e Claims 1–2 dão o ultrafiltro
com `s(ν_G) = 0` e `ν_G(α_1) = 0`. ∎

> **Teorema (ramo L, (P)).** Sob a leitura L, para `G` de E-flex⁺ tem-se
> `ν_G(τ_{N_{i₀}}) = 1`.

*Prova.* Construa `q'` total assim: em `at(α_{i*})`, `q' = ν_G` (espelhado) —
falsifica `α_{i*}` pois `ν_G(α_{i*}) = 0` (E-flex⁺); em `at(α_{i₀})`, `q'` é
um falsificador de `α_{i₀}` dado por (S4) — disjunto de `at(α_{i*})` por (S2);
nos demais átomos, `0` (ou falsificadores (S4) onde conveniente). Então
`Fals(q', α_j) = 1` para todo `j ≤ i₀`, logo `s(q') > i₀`, logo
`t(q') = code(N_{i₀}, q') = i*` e `Fals(q', α_{i*}) = 1`. A compatibilidade
vale em `at(α_{i*})` por construção — os únicos espelhos que o disjuncto lê.
Logo o disjuncto dispara. ∎

**Corolário (P, condicional à leitura L + E-flex⁺).** O Teorema E1 **estende-se**
à alternativa-total na leitura L (com `G` de E-flex⁺): `ν_G(δ_N) = 1`,
`ν_G(τ_N) = 1`, e todo testemunho tem índice `i* ≠ i₀` (E-vi, que vale sob
a alternativa-total — `c-coord-rota-e.md` §3).

### 1.4 Correção do esboço original (P): o alvo `s(q') < i₀` estava errado

O esboço (`c-coord-rota-e.md` §3) mirava uma testemunha `q'` com `s(q') < i₀`.
Esse alvo é errado nos dois ramos:

- **Sob G, é impossível:** a compatibilidade global força `s(q') = i₀` para
  toda testemunha compatível (§1.2) — `s(q') < i₀` não pode ocorrer.
- **Sob L, é desnecessário:** o que se precisa é `s(q') ≠ i₀`, e o caminho
  mais barato é `s(q') > i₀` — falsificar `α_{i₀}` também (§1.3) — que não
  exige que nenhum `α_j` (`j < i₀`) seja satisfazível, ao contrário de
  `s(q') < i₀` (que exigiria algum `α_j`, `j < i₀`, não-falsificado por `q'`).

O esboço fica **corrigido**: a rota da alternativa-total é "forçar `ν_G` a
concordar com um falsificador de `α_{i*}` em `at(α_{i*})` e tomar testemunha
`q'` com `s(q') ≠ i₀` (via `s(q') > i₀`)" — que é exatamente o Teorema do
ramo L (§1.3).

### 1.5 Veredito e próximo passo (item 1)

**Veredito: (E-v) sob a alternativa-total fica ABERTA (C)** — não por falta de
argumento, mas porque a condição de disparo não está fixada: na leitura G ela
é **refutada** para `N_{i₀}` (§1.2); na leitura L ela é **provada** para
`N_{i₀}` (§1.3). **Próximo passo concreto:** fixar a condição de disparo
lendo H1 §1.1 + J2 §1 contra a definição de `τ_N(v)` sob a alternativa — o
dossiê precisa declarar se o disjuncto lê `v` em todos os espelhos ou só nos
seus próprios átomos. **Rota lateral aberta (C), não perseguida aqui:** sob a
leitura G, uma evitação com **outro nome** (não `N_{i₀}`) sob a
alternativa-total — a "evitação genérica": `N`, `G` com `ν_G` falsificando
`(α)_{code(N,ν_G)}` mas sem testemunha em `M` naquele índice — não está
excluída pelo §1.2, que só fecha o caso `N_{i₀}`.

---

## 2. B-std — o lema de cobertura para nomes padrão (C), reduzido a satisfatibilidade

### 2.1 Enunciado preciso

> **Lema B-std (C) — cobertura para nomes padrão.** Para todo nome padrão `N`
> (`ℓ` padrão, circuitos padrão, `R(N) ⊆ m` — guarda automática para `m`
> não-padrão, M.0) e todo `i ∈ S_N^univ`: `i ∈ W_N`. Equivalentemente,
> `W_N ⊇ S_N^univ`.

**Por que é o alvo certo (P).** Pela redução (`c-coord-forcing-contraexemplo.md`
§2.2), sob R1, (C-coord)^tot para `N` ⟺ `W_N = ∅` ou `W_N ⊇ S_N^univ`. Para
`N` padrão, `W_N ≠ ∅` por K-FP′ (J2 §2). Logo **B-std ⟺ (C-coord)^tot para
nomes padrão**. B-std é exatamente a pergunta "o Teorema E1 estende-se ao
alcance padrão?": se B-std **falhar** para algum `N` padrão, essa falha **é**
um contraexemplo a (C-coord)^tot com nome padrão (via a redução + `i ∈
S_N^univ`); se B-std **valer**, (C-coord) vale em todo o alcance padrão e o
cenário de convergência (`c-coord-forcing-contraexemplo.md` §4.1) está
confirmado: (C-coord) vale exatamente no alcance de R1*.

### 2.2 Redução a satisfatibilidade conjunta (P)

> **Teorema (redução B-std, (P)).** Seja `N` padrão com `R(N) ⊆ m`. São
> equivalentes:
> (a) `W_N ⊇ S_N^univ` (cobertura);
> (b) para todo `i ∈ S_N^univ`, a fórmula
> `Φ_{N,i} := ⋀_{j<ℓ}(C_j ↔ bit_j(i)) ∧ ¬α_i` é satisfazível em `M_0`
> (tem testemunha `w ∈ M_0`).

*Prova.* (a)⟹(b): `i ∈ W_N` dá `q` com `code(N,q) = i` e `Fals(q, α_i) = 1`;
`w := q ↾ (sup(N) ∪ at(α_i))` satisfaz a conjunção de bits (`code = i`) e
`¬α_i` (localidade). (b)⟹(a): `w ∈ M_0` satisfazendo `Φ_{N,i}`, estendida a
`q` total (`0` fora), tem `code(N,q) = i` (`N` lê só `sup(N)`) e
`Fals(q, α_i) = 1` (localidade) — logo `q` testemunha `i ∈ W_N`. ∎

**Corolário (P).** `S_N^univ ⊆ {i < 2^ℓ}` é padrão-finito (`ν_G(N)` é
determinado pelos `ℓ` bits padrão), logo (b) é uma família padrão-finita de
perguntas concretas de satisfatibilidade — cada uma decidível em princípio
por EF (completude), mas nenhuma decidida pela teoria geral: `⋀(C_j ↔
bit_j(i))` é satisfazível (`i ∈ S_N`) e `¬α_i` é satisfazível (S4); a
**conjunta** é a pergunta. `Φ_{N,i}` é insatisfazível ⟺ a conjunção de bits
implica tautologicamente `α_i` — nada na teoria exclui isso em geral.

### 2.3 O que K-FP′ dá e o que não dá (P)

- K-FP′ (J2 §2) dá **um** testemunho `q*` com **um** índice `i* ∈ W_N` — não
  cobertura. O construtor-joint (J2 §3, Prop. J.6-a′) dá **uma** testemunha
  comum `q†` para uma família padrão-finita de nomes — novamente um índice
  por nome, não todos os `i ∈ S_N^univ` para um `N` fixo. Nenhum dos dois
  entrega (b).
- **Caso disjunto (P).** Se `sup(N) ∩ at(α_i) = ∅`, então `Φ_{N,i}` é
  satisfazível por colagem: `u` realizando `i` em `sup(N)` (existe, pois
  `i ∈ S_N`) + `y` falsificador de `α_i` (S4), sem conflito. Logo B-std
  **vale (P)** para nomes cujos circuitos evitam `at(α_i)` — incluindo o
  caso de teste dos nomes **constantes** (`sup(N) = ∅`; `S_N^univ = {i₀}`,
  `W_N ∋ i₀` por (S4)).
- **A obstrução exata (P):** o overlap `sup(N) ∩ at(α_i)` — a atribuição
  que realiza `i` em `sup(N)` pode ser incompatível com falsificar `α_i`
  ali. É a mesma tensão "realização vs. falsificação" da evitação, agora
  no alcance padrão e em modo universal (todos os `i`, não um só).

### 2.4 Veredito e próximos passos (item 2)

**Veredito: B-std fica ABERTO (C)**, reduzido ao Teorema §2.2. **Próximos
passos ordenados:**
1. Testar (b) num nome padrão concreto (ex.: o nome canônico mais simples
   de J2): calcular `S_N^univ` e, para cada `i`, decidir `Φ_{N,i}` — por
   inspeção direta (fórmulas padrão-finitas) ou por busca de contraexemplo
   à cobertura (um `i` com `Φ_{N,i}` insatisfazível **é** a extensão de E1
   ao padrão).
2. Se (b) falhar em algum caso: registrar o contraexemplo padrão e
   estender o Teorema E1 (nova seção em `c-coord-rota-e.md`).
3. Se (b) valer nos casos de teste: tentar a prova geral via colagem
   condicionada ao overlap (o caso disjunto §2.3 como base).
4. Sub-questão aberta (C), não necessária, herdada de `c-coord-rota-e.md`
   §8.5: existe `i₀` **padrão** com `α_{i₀}` satisfazível? (Se sim, E-flex
   seria imediato; não afeta B-std.)

---

## 3. Direção ⟸ do "Sentido" — refutada (P)

### 3.1 O enunciado e o que ele exigiria

O "Sentido" (H1 §1.1, (P)): `ν_G(τ_N) = 1 ⟺ M[G] ⊨ (¬(α)_{ν_G(N)}) ∈ SAT`.
A direção ⟸ diz: se `(¬(α)_i) ∈ SAT` em `M[G]` com `i = ν_G(N)`, então
`ν_G(τ_N) = 1`. Como registrado no plano (§8.4, item 5), ela exigiria um
falsificador **em `M`** — que `SAT` em `M[G]` não fornece. O que o plano não
tinha concluído é que ela não está só sem prova: está **refutada**.

### 3.2 Lema da transferência de (S4) (P)

> **Lema (transferência, (P)).** Para todo `i < m`, `M[G] ⊨ (¬(α)_i) ∈ SAT`,
> para todo `G` universal, em todo `M_0 ⊨ T_S`.

*Prova.* (S4) em `M_0` dá `y_i ∈ M_0` com `Fals(y_i, α_i) = 1` (testemunha
em `M_0`, convenção de G2 §2.1). A atribuição espelhada `y_i^*`
(`y_i^*(a_s) = y_i(s)`) é definível a partir de `y_i` em `M_0`, logo está em
`M_0 ⊆ M[G]`, e `Fals(y_i^*, (α)_i) = 1` pela correspondência de espelhos
(H1 §1.1: todos os átomos de `α_i` estão entre os `a_s`). Logo
`(¬(α)_i) ∈ SAT` em `M[G]`. ∎

*Dependência registrada (P):* o lema usa a correspondência de espelhos como
em H1 §1.1; se outro formalismo de espelhos fosse o pretendido, ele precisaria
de nova prova — ver referee H-19 (§6).

### 3.3 Teorema: ⟸ é falsa (P)

> **Teorema (⟸ refutada, (P)).** A direção ⟸ do "Sentido" é **falsa** sob R1,
> sob a alternativa-total e sob merge com a semântica `Fals_par^∀` adotada.
> Testemunha: `N_s`.

*Prova.* Tome `G` universal qualquer e `i := ν_G(N_s) = s(ν_G) < m`
(`δ_{N_s} ≡ 1`, M.2). O lado direito vale: `M[G] ⊨ (¬(α)_i) ∈ SAT` pelo
Lema §3.2. O lado esquerdo falha: `ν_G(τ_{N_s}) = 0` — por M.2 sob R1 e sob
a alternativa-total (plano §8.5: o trap fecha igual), e sob merge com
`Fals_par^∀` pelo Teorema do trap fechado (`c-coord-rota-e.md` §1.4:
`τ_{N_s}(v) = 0` para toda atribuição total `v`). Logo a implicação falha. ∎

**Corolário (P).** Sob R1, o "Sentido" falha nas **duas** direções no alcance
não-padrão: ⟹ falha para `N_{i₀}` (Teorema E1); ⟸ falha para `N_s` (Teorema
§3.3). O "Sentido" como bicondicional **não pode ser citado** sem restrição
de alcance.

### 3.4 O que sobrevive, por alcance e leitura (P/C)

| Alcance | Leitura | ⟹ (C-coord) | ⟸ |
|---|---|---|---|
| Padrão | R1 | B-std (C) — §2 | **Vale trivialmente (P):** `W_N ≠ ∅` por K-FP′, logo `ν_G(τ_N) = 1` para todo `G`, e a implicação vale qualquer que seja o RHS |
| Padrão | alt-total | (C) — a redução §2.2 é específica de R1; a versão alt-total é B-L1-alt | **Aberta (C):** precisa de testemunha compatível com `ν_G` arbitrário; a de K-FP′ pode não ser (J2 §2 Nota) |
| Não-padrão | R1 | **Falha (E1, P)** | **Falha (`N_s`, P)** |
| Não-padrão | alt-total | (C) — depende de (E-v), §1 | **Falha (`N_s`, P)** — M.2 vale sob alt-total |
| Não-padrão | merge + (a) | (C) — `(C-coord)^par` com `Fals_par^∀` | **Falha (`N_s`, P)** — trap fechado §1.4 de `c-coord-rota-e.md` |
| Não-padrão | merge + (b) | (C) | **Aberta (C)** — o trap pode abrir sob (b) |

### 3.5 O que isto faz ao Teorema 1.1 (no-G) de H1 (P)

O passo (2) do no-G (H1 §1.2) é exatamente a direção ⟹: `ν_G(τ_N) = 1 ⟹
M[G] ⊨ (¬(α)_i) ∈ SAT` com `i = ν_G(N)`. O Teorema E1 mostra que essa
inferência **falha** em geral (para `N_{i₀}`). Consequência precisa:

- A **prova** do Teorema 1.1 (no-G) tem uma **lacuna genuína** no passo (2)
  — a pressão (ii), agora sabidamente impreenchível em geral. **(P)**
- A **conclusão** do Teorema 1.1 ("nenhuma `G` universal realiza `𝒯`")
  fica **não-provada, não refutada**: E1 dá um `G` onde uma condição
  `τ` vale com índice errado — não um `G` realizando toda a semente `𝒯`.
  **(P)**
- A falha de ⟸ (§3.3) **não** afeta o no-G: a prova usa só ⟹ (passo 2).
  Mas ela impede que H1 §1.1 seja citado como equivalência em qualquer
  outro argumento. **(P)**

### 3.6 O que fecharia uma versão reparada de ⟸ (P)

Nada independente: uma ⟸ reparada colapsa no problema de ⟹. As opções são:
(a) **restringir o escopo** a nomes com `W_N ≠ ∅` sob R1 — onde ⟸ é trivial
(§3.4, padrão/R1); (b) **fortalecer o RHS** exigindo a testemunha de `SAT`
em `M` — e então ⟸ exige a testemunha com o índice certo, i.e., é (C-coord)
de novo. **Veredito: não há trabalho independente que feche ⟸; seu
fechamento está subsumido por B-std (padrão) e é impossível no não-padrão
(refutado).** Próximo passo: registrar a restrição de escopo em H1 §1.1
(adiar para o dossiê; nada no GitHub até aprovação de Euzébio).

---

## 4. Os residuais: N.2/N.3, R-α, R-β, H-χ, Q-compactness — (C), inalterados

### 4.1 N.2/N.3 — a dicotomia (C), inalterada; rota H1 bloqueada

**Estado (P, N1 §§0, 4).** N.2 é (P) como dicotomia: **(α)** `M_0 ⊨ EF ⊢
Taut(α)` → refutação interna de `{C_{N_s}}` existe; **(β)** (C1′):
`M_0 ⊨ EF ⊬ Taut(α)` → sem refutação interna (2ª instância genuína de
não-compactude). N.3 é (C): ambos os chifres consistentes com `T_S` ao que
tudo indica, nenhum decidido; residuais R-α e R-β. N.1 (a redução exata)
está **(P)** sob R1/`q`-total e **não é afetada** por E-flex (M.2 não muda).

**O que E-flex muda (P).** Nada nos chifres — mas **bloqueia uma rota** para
decidi-los: qualquer argumento que decidisse (C1′) via a maquinaria do no-G
(passos de H1) usava o passo (2), que precisa de (C-coord) — agora sabidamente
falsa em geral no não-padrão. A rota H1 para a dicotomia só sobrevive
**condicional a (C-coord) como hipótese explícita** (a rota D como reparo,
§3.6 de `c-coord-forcing-contraexemplo.md` — não mais descartada, e sim
reabilitada como hipótese de trabalho explícita).

**Próximo passo concreto.** (1) Registrar em N1/N2 a dependência: "a rota H1
para (C1′) é condicional a (C-coord)". (2) Pergunta concreta (C): sob
(C-coord) como hipótese, o argumento de H1 decide (C1′)? Se sim, a rota D
decide a dicotomia condicionalmente. (3) As rotas vivas seguem R-α e R-β
(§§4.2–4.3).

### 4.2 R-α — (∗′) (C), inalterada; auditoria metodológica

**Estado (P/C, N2 §§2.4, 7; N3 §0.1).** (∗′) é (C): construir `M_0 ⊨ T_S`
com (C1′) — i.e., omitindo `∃e ValidDer(e, Taut(α̂))` — via compacidade (N3),
com o canto χ≡⊤ (coincidência denotacional `g(t̄) = Taut(α̂)`). Ultrapoderes
não servem (I1 A.7/B.2). N2.3′ (P, condicional a (∗′)): chifre (β)
realizável + `ZFC ⊭ G_eff` no escopo efetivo.

**O que E-flex muda (P).** Nada no estado — mas deixa uma **auditoria
metodológica**: a verificação de E-flex só funcionou depois da correção de
framework para a álgebra booleana `B(p)` com filtro externo e meets
padrão-finitos (a colagem M-finita **não** era necessária). O método de
E-flex constrói **ultrafiltros**, não modelos-base — logo **não** constrói o
modelo de R-α. Sua contribuição é o template de verificação: os argumentos
de subconjunto finito em N3 §2.4 devem ser auditados contra o framework
`B(p)`/padrão-finito, em vez de pressuporem coleção M-finita.

**Próximo passo concreto.** Auditar o gap de N3 §2.4 (subconjuntos finitos
exigindo χ≡⊤ global) contra o framework `B(p)`/padrão-finito: os modelos de
subconjuntos finitos podem ser construídos por colagem padrão-finita (estilo
`c-coord-rota-e.md` §8.3)? Se sim, o gap se estreita; se não, registrar
exatamente onde a coleção M-finita é indispensável. A construção em si segue
a rota N3 (compacidade + Henkin `τ̂` + separação de tamanhos).

### 4.3 R-β — compressão (C), inalterada; sem bearing de E-flex

**Estado (P/C, N1 §0.3; N2 §3).** Comprimir `π : P ⊢ α` (aberta) para EF:
`EF ⊢_{M_0} α` aberta; o passo aberta→fechada é o bloqueio de N1 §0.3; a
relação R-β ↔ `EF ⊢ Taut(α)` é **indeterminada** (sem estritude em nenhuma
direção); K.2 mata só o esquema global `BB`; montagem particular é (C).

**O que E-flex muda (P, por inspeção).** **Nada:** o enunciado de R-β envolve
`π`, EF e `Taut(α)` — nenhum `ν_G`, nenhum (C-coord), nenhum `τ_N`. **Próximo
passo:** inalterado (N2 §7: montagem particular (C)).

### 4.4 H-χ — (C), inalterada; sem bearing direto de E-flex

**Estado (P/C, N3 §0.1, §7).** `χ≡⊤` consistente com `T_S` segue **(C)**.
A resposta Q4 (30/11) sanciona o **padrão** (impor condições como hipóteses
sobre `M`) — (A) — mas **não** prova H-χ. O mecanismo H-separ é (P) (Teorema
4.3 executável, regressão verificada §7.4); o lift model-teórico é (C), com o
gap localizado (§2.4).

**O que E-flex muda (P).** Nada direto: H-χ é sobre um modelo `M_0 ⊨ T_S +
χ≡⊤`; E-flex constrói um genérico sobre um `M_0` dado. Vale a mesma auditoria
metodológica de §4.2 para o passo de compacidade do lift. **Próximo passo:**
inalterado (N3: o lift, gap localizado); somar a auditoria `B(p)`/padrão-finito
ao passo de compacidade.

### 4.5 Q-compactness — (C), inalterada; moral heurística, não evidência

**Estado (P/C, H1 §§1.3, 3.3).** Existe `T_f ⊆ 𝒯` **finito** com refutação EF
**interna** em `M`? Aberta (C). H1 §3.3: fechar a reductio do Teorema 4
corrigido ⟺ **(A)** provar Q-compactness afirmativa + extração sob
p-boundedness, **ou (B)** aceitar a alternativa (só refutações globais,
não-padrões).

**O que E-flex muda (P).** Nada direto: Q-compactness é sobre refutações
finitas internas de `𝒯`; E-flex é sobre coordenação. Duas notas honestas:
(i) a moral "padrão-finito basta onde M-finito era temido" (ambiguidade 7,
`c-coord-rota-e.md` §8.3) é **heurística** a favor do padrão (A), não
evidência — não confundir com resultado; (ii) E1 exibe uma razão
**baseada em coordenação** (não em compacidade) para a irrealizabilidade
de `𝒯` por `G` — compatível com a alternativa (B) estar viva, sem prová-la.
**Próximo passo:** inalterado (H1 §4: decidir Q-compactness num caso
concreto — modelos contáveis não-padrões de `PV`, ultrapoderes?).

---

## 5. DD16 — registro da nova frente (proposta, pronta para o INDICE)

> **DD16 (proposta) — Teorema E1: ¬(C-coord)^tot sob R1; cobertura falha no
> não-padrão; B-std como território restante.**
>
> **Estado:** FECHADO (P) na parte E1; ABERTO (C) em B-std e (E-v) alt-total.
>
> **Conteúdo (P):**
> - `Fals_par` fixada como `Fals_par^∀` (toda extensão total falsifica);
>   `Compat` retida como noção auxiliar; ambiguidade 6 (índice sob merge).
> - Trap de `N_s` fechado sob `Fals_par^∀` (P) — fechamento parcial da
>   célula merge/não-padrão da tabela 3×2.
> - Nome de evitação `N_{i₀}` com `W_{N_{i₀}} = {i*}` calculado exatamente
>   (Teorema E-W, P); Lema E-α (P); lemas E-range/E-sat (P).
> - **E-flex provado (P):** existe `G` universal com `s(ν_G) = i₀` — poset
>   `B(p)`, filtro próprio por colagem padrão-finita, Claims 1–2; ambiguidade
>   7 (finito = padrão-finito); ressalva G2 §2.3 resolvida.
> - **Teorema E1 (P, incondicional sob R1):** ¬(C-coord)^tot — Q1-b
>   respondida negativamente no alcance não-padrão; direção ⟹ do "Sentido"
>   falha para `N_{i₀}`.
> - **Cobertura falha para `N_{i₀}` (P):** `i₀ ∈ S^univ ∖ W` — o lema de
>   cobertura é falso em geral; rota B delimitada ao padrão (B-std).
> - **Direção ⟸ do "Sentido" refutada (P):** por `N_s`, sob R1, alt-total e
>   merge+(a); passo (2) do no-G (H1 Thm 1.1) com lacuna genuína —
>   conclusão não-provada, não refutada.
>
> **Aberto (C):**
> - B-std: cobertura para nomes padrão ⟺ `Φ_{N,i}` satisfazível (§2 deste
>   documento); caso disjunto (P); resto aberto.
> - (E-v) sob a alternativa-total: aberta pending desambiguação G vs. L
>   (§1 deste documento); E-flex⁺ provado (P).
> - N.2/N.3, R-α, R-β, H-χ, Q-compactness: (C), inalterados (§4).
>
> **Arquivos:** `c-coord-forcing-contraexemplo.md`;
> `c-coord-rota-e.md` (§§1–8); `c-coord-abertos.md` (este documento).
>
> **Próximos passos:** (1) B-std — testar `Φ_{N,i}` num nome padrão
> concreto; (2) (E-v) alt-total — fixar a condição de disparo (G vs. L);
> (3) registrar DD16 no `INDICE.md` e adendo no `RELATORIO_CONSOLIDADO.md`
> — **feito neste commit (INDICE v6.63, 10/12/2026), após aprovação de Euzébio**.
>
> **Relação com DD7:** DD16 **não** altera DD7 (M.2/N.1 firmes sob R1*):
> E1 é sobre coordenação (passo (2) do no-G), não sobre M.2/N.1.

---

## 6. Referee hostil interno (deste documento)

| # | Objeção | Resposta |
|---|---|---|
| H-16 | "A desambiguação G vs. L é uma fuga — J2 §1 já fixa a condição de disparo." | Não (P): J2 §1 diz que a alternativa faz `τ_N` depender de `v` e que J.6-a colapsa; não enuncia a condição de disparo de um disjuncto sob `v`. `c-coord-rota-e.md` §3 registra a mesma lacuna. As duas leituras são compatíveis com o texto de J2; decidir exige ler H1 §1.1 contra a definição de `τ_N(v)`. |
| H-17 | "A refutação de ⟸ é rápida demais — talvez o SAT do Sentido deva ser por testemunha estendendo `ν_G`." | O Sentido como escrito (H1 §1.1; plano §8.4 item 5) é SAT plano em `M[G]`; a refutação vale para o enunciado como escrito (P). Se o RHS pretendido fosse "SAT por testemunha estendendo `ν_G`", seria outro enunciado — e, sob ele, ⟸ colapsa no problema de ⟹ (§3.6). O reparo está registrado, não escondido. |
| H-18 | "A redução de B-std a `Φ`-satisfatibilidade é trivial e não avança nada." | A redução é o avanço (P): transforma uma pergunta de cobertura aberta numa família padrão-finita de perguntas concretas de satisfatibilidade, isola a obstrução exata (overlap `sup(N) ∩ at(α_i)`) e entrega o caso disjunto (P) e o teste dos nomes constantes. |
| H-19 | "O lema da transferência assume a correspondência de espelhos; se os espelhos forem átomos frescos fora de `At(α)`, a testemunha (S4) não transfere." | H1 §1.1 afirma que todos os átomos de `α_i` estão entre os `a_s` — os espelhos enumeram os átomos; a testemunha espelhada é definível em `M_0` (P). Se outro formalismo de espelhos fosse o pretendido, o lema precisaria de nova prova — dependência registrada em §3.2. |
| H-20 | "E-flex não muda nada em N.2/N.3/R-α/R-β/H-χ/Q-compactness — o item 4 é vazio." | Correto que nenhum estado muda (P); o conteúdo é o bloqueio de rota (H1/passo (2) condicional a (C-coord)) e a auditoria metodológica (`B(p)`/padrão-finito) para R-α/H-χ — registrado precisamente para o dossiê não continuar perseguindo uma rota bloqueada. |
| H-21 | "O Teorema do ramo L usa E-flex⁺ — e se a semente estendida `T⁺` for imprópria quando `i₀` é não-padrão?" | A prova de E-flex⁺ usa só subconjuntos padrão-finitos de `T⁺` (dois elementos, no caso `i₀ = 0`); a não-padronidade de `i₀` é irrelevante para o filtro externo — o mesmo argumento de `c-coord-rota-e.md` §8.3/§8.5 (P). |
| H-22 | "A tabela §3.4 afirma ⟸ trivial no padrão sob R1 — mas K-FP′ exige a guarda `R(N) ⊆ m`." | Correto e registrado: a guarda é automática para `m` não-padrão (M.0) — o caso do artigo. Para `m` padrão, a guarda é explícita (J2 §2 Notação, contraexemplo do referee) e a trivialidade valeria só sob ela. |

---

## 7. Fontes

`c-coord-forcing-contraexemplo.md` §§0–8; `c-coord-rota-e.md` §§0–8;
`q1-plano-fechamento.md` §§1–8; `R1_LEMA_INVARIANCIA_COORD.md` §§1–5;
`J2_ponto_fixo.md` §§1–3 (K-FP′, construtor-joint, Nota de sobrevivência);
`H1_colecao_refutacao.md` §§1–3 (Sentido §1.1; no-G Thm 1.1; Q-compactness
§1.3; redução §3.3); `N1_refutacao_interna_CN_s.md` §§0–4 (N.1, N.2, N.3,
R-α, R-β); `N2_residuals_RA_RB.md` §§0–7 ((∗′), N2.3′); `N3_construction_compactness_chi_top.md`
§0.1, §2 (H-χ, H-separ, lift); `M_canto_adversarial.md` §§1–3 (M.2, seletor);
`F2_versao_finita.md` §0 ((S1)–(S4), `Ref_P`); `G2_semente_Fsent.md` §2.3;
Kra95 §4.2 p. 25, §9.4 Teo. 9.4.2 p. 175 (errata 17/07/2025); Kra19 §1.1 p. 12,
cap. 5 pp. 96–98; [K19] arXiv:2506.20221; [Kra98] §4, Claims 1–2, Teo. 4.1.
---

## Adendo 30/12/2026 — (Q-τ-lit) registrada (Amb. 9 decidida)

**Decisão de Euzébio (30/12/2026):** H1 §1.1 fixa a convenção operativa de `[τ_N]`
(elemento de `B(p)` com representante constante, `[τ_N] = 1 ⟺ W_N ≠ ∅`).
A leitura literal deixa de ser "a outra leitura de H1 §1.1" e passa a ser questão
aberta separada:

> **(Q-τ-lit) (C).** Existe em `M_0` uma prova EF de `¬(big-OR)`, onde big-OR é a
> disjunção literal sobre todos os `q`? A prova ingênua custa `~2^t`; se `2^t ∉ M_0`,
> a própria disjunção pode não estar em `M_0`. Nenhuma prova uniforme/simbólica está
> exibida e nenhuma obstrução está provada.

Q-compactness, no-G, (B) refutada e M.4 refutada permanecem, com escopo explícito:
vereditos no nível de `B(p)`. Q1 (semântica de `τ_N` / totalidade de `q` no artigo)
segue aberta — esta decisão fixa a convenção do dossiê, não substitui Q1.
