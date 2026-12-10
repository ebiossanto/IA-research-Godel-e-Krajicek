# (C-coord): resposta a (Q-α_k) — B-std falha e E1 estende-se ao padrão

**Data:** 10/12/2026
**Tarefa:** responder (Q-α_k), o passo que `c-coord-alfa-concreto.md` §5 deixou
como decisivo para B-std. Rota concreta (c) primeiro; rota (b) (lema estrutural)
só se a construção travar.
**Base:** `c-coord-alfa-concreto.md` (§§3–5), `c-coord-disparo-phi.md` (§2),
`c-coord-abertos.md` (§2), `c-coord-rota-e.md` (§8), `c-coord-forcing-contraexemplo.md`
(§2.2), e os arquivos do dossiê `H1_colecao_refutacao.md`, `J2_ponto_fixo.md`,
`M_canto_adversarial.md`, `N2_residuals_RA_RB.md`, `N3_construction_compactness_chi_top.md`
(clone de leitura em `/tmp/gk-dd16`, dossiê em INDICE v6.63, sem nenhuma alteração
no GitHub). Leitura direta de [K19] v5 (arXiv:2506.20221v5), §§1 e 3, feita em
10/12/2026.
**Classificação:** (A) = afirmação de fonte / axioma; (P) = provado;
(C) = conjectura / aberto. Nada neste documento toca o GitHub nem Krajíček.

---

## §0. Vereditos

| Questão | Veredito |
|---|---|
| **(Q-α_k)** — S + "todo falsificador de α_k tem a_1 = ¬b" é consistente? | **SIM (P)** — Teorema §5. |
| **B-std** — para todo nome padrão N, W_N ⊇ S_N^univ? | **FALHA (P)** — para N = ⟨a_c⟩, W_N = {1} ⊉ {0,1} = S_N^univ (§5). |
| **E1 estende-se ao padrão?** | **SIM (P)** — ¬(C-coord)^tot vale com nome padrão (§5). |
| **Rota (b)** (lema estrutural sobre padrões de falsificadores) | **Não necessária** — a construção (c) venceu (§7). |
| **Rota (c)** (construção de modelo) | **Sucesso** — cirurgia em dois passos: átomo fresco (§3) + modificação (§4). |

**O que decide (Q-α_k).** Não é um lema estrutural sobre os falsificadores
de um α dado — é uma **cirurgia**: a partir de qualquer modelo de S,
constrói-se um modelo de S em que a prescrição vale. O ingrediente novo é
o **átomo fresco** (§3): acrescentar a α_0 um átomo que não ocorre em α
torna os falsificadores de α_0 livres nesse átomo (F = {0,1}), e aí a
modificação (§4) aplica-se diretamente. Nenhum E-flex novo é preciso;
nenhuma hipótese sobre P além de P ser forte (extensão de EF — [K19] §1, (A)).

**Hipótese ambiente.** Tudo abaixo é sob **(ST)** — a hipótese de [K19] §1
sobre a qual a consistência de S é provada (passo (2) do Teorema 3, via KPT):
"se S fosse inconsistente, o KPT aplicado à teoria universal dos três
primeiros axiomas daria funções p-tempo que resolvem DD_P em número
constante de rodadas, violando (ST)". Modelos de S existem, portanto, sob
(ST); a cirurgia transforma um modelo em outro, sem tocar em (ST).

---

## §1. A pergunta, precisada

Seja k padrão (k ∈ {0,1} no teste de `c-coord-disparo-phi.md` §2) e
b = bit_1(k). A pergunta (Q-α_k) (`c-coord-alfa-concreto.md` §5) é:

> A teoria S⁺ := S + "((a_1 ↔ b) → (α)_k) ∈ TAUT" — isto é, S mais
> "todo falsificador de α_k tem a_1 = ¬b" — é consistente?

Precisando a teoria. Os axiomas de S (`c-coord-alfa-concreto.md` §1, a partir
de [K19] Teorema 3, passo (2)):

- **(S1)** α é uma disjunção disjunta ⋁̇_{i<m} α_i;
- **(S2)** os α_i são dois a dois disjuntos em variáveis;
- **(S3)** π : P ⊢ α;
- **(S4)** ∀i<m, (¬α_i) ∈ SAT (cada disjuncto é falsificável).

A teoria S vive na linguagem L_PV + {π, α}. A prescrição é uma sentença
nessa linguagem acrescida de uma constante c (o átomo):

> **Presc(c, k, b):** ((c ↔ b) → (α)_k) ∈ TAUT,

isto é, ∀v (v(c) = b → v ⊨ (α)_k) — todo falsificador de α_k tem c = ¬b.
A teoria S⁺ é S + "c ∈ at((α)_k)" + Presc(c, k, b). A questão é se S⁺ tem
modelo — ou, equivalentemente, se S⁺ é consistente.

**Caso degenerado (resolvido).** Se at((α)_k) = ∅ num modelo (α_k = ⊥),
a prescrição é vacua — não há átomo a ler. Mas isso não bloqueia (Q-α_k):
o Lema do átomo fresco (§3) **cria** um átomo em α_0 (ou em α_1) a partir
de qualquer modelo de S. A pergunta (Q-α_k) é, portanto, respondida para
k = 0 (e, pelo mesmo argumento, k = 1) sem supor que o modelo original
tenha átomo em α_k.

---

## §2. Lema (enfraquecimento de disjunção, P)

O único ingrediente de teoria de provas que a cirurgia usa é o seguinte.

**Lema W (P).** Sejam D = ⋁̇_{i<m} α_i e D′ = ⋁̇_{i<m} α′_i disjunções
disjuntas em M_0 ⊨ T_PV, com α′_i = α_i para i ≠ k e α′_k = α_k ∨ β
(β qualquer fórmula). Então existe uma P-prova (em M_0) de D → D′,
construída por uma função PV de (D, D′, k), e T_PV prova a correção da
construção.

*Prova.* Indução sobre a lista. Para cada prefixo j, seja D_j = ⋁_{i<j} α_i
e D′_j = ⋁_{i<j} α′_i. Base j = 0: ⊥ → ⊥. Passo: D_{j+1} = D_j ∨ α_j,
D′_{j+1} = D′_j ∨ α′_j. De D_j → D′_j e de α_j → α′_j (identidade para
j ≠ k; a tautologia A → A ∨ B para j = k), obtém-se D_{j+1} → D′_{j+1}
por duas aplicações da regra derivada de Frege "de A → B, infere
(C ∨ A) → (C ∨ B)" (∨-monotonicidade, derivação de tamanho constante
com fórmulas de tamanho O(|α_j| + |α′_j|)), encadeadas por modus ponens.
A derivação total tem tamanho polinomial em |D| (O(m·|D|), m ≤ |D|),
é uma função PV da lista (itera e concatena padrões fixos), e a
afirmação "a derivação construída até j é uma prova de Frege válida de
D_j → D′_j" é um predicado PV em j, provado em T_PV por indução aberta
sobre j. Logo é uma prova de EF de D → D′; como P estende EF
([K19] §1: P forte é extensão de EF por um conjunto p-tempo de
tautologias como axiomas extras — (A), verificado por leitura direta
de v5), é uma P-prova. ∎

**Observação.** O lema usa **apenas** que P estende EF. Os axiomas extras
de P não entram: a derivação é de EF puro. Em particular, não se usa
a p-limitação de P (passo (3) de [K19]) nem nenhuma hipótese de
fechamento por substituição. Isto é o que torna a cirurgia robusta:
o único fato de P que ela precisa é a definição de "forte" em [K19] §1.

---

## §3. Lema (átomo fresco, P)

**Lema FA (P).** Seja (M_0, π, α) ⊨ S. Então existe um modelo
(M_0, π′, α′) ⊨ S com um átomo fresco c ∈ at((α′)_0), isto é, c ∉ At(α)
(o átomo não ocorre em α), e tal que os falsificadores de (α′)_0
realizam **ambos** os valores de c (F = {0,1} no sentido de §6).

*Prova.* Tome c = |α| (o código-tamanho de α, um número de M_0).
**Fato de codificação (A):** na codificação padrão de fórmulas
proposicionais, todo átomo que ocorre em φ tem código < |φ|
(subfórmulas têm códigos menores que a fórmula; cf. [Kra95] cap. 4 /
[Kra19] §1.1). Logo c ∉ At(α) — c é fresco. Defina α′ por
α′_0 = α_0 ∨ (c ∧ ¬c) e α′_i = α_i para i ≠ 0; defina π′ como π
seguido da derivação de EF de D → D′ dada pelo Lema W (com β = (c ∧ ¬c))
e modus ponens.

- **(S1)** α′ é a lista α com a componente 0 substituída — continua
  disjunção disjunta. ✓
- **(S2)** at(α′_0) = at(α_0) ∪ {c}; c é fresco, logo {c} é disjunto
  dos átomos de todos os outros disjunctos. ✓
- **(S3)** π′ : P ⊢ α′: a derivação D → D′ é de EF (Lema W) e P
  estende EF; modus ponens fecha. ✓
- **(S4)** (α′_0) é falsificável: (c ∧ ¬c) é insatisfazível, logo
  v falsifica α′_0 ⟺ v falsifica α_0. Os falsificadores de α′_0 são
  exatamente as extensões dos falsificadores de α_0 a
  at(α′_0) = at(α_0) ∪ {c}. Dado um falsificador y_0 de α_0 (S4,
  em M_0), a extensão com c = 0 e a extensão com c = 1 são ambas em
  M_0 (função PV de (y_0, c)). Logo (α′_0) é falsificável, e os dois
  valores de c são realizados: F = {0,1}. Os demais disjunctos não
  mudam. ✓ ∎

**Corolário (Q-átomo, P).** Para todo k padrão, existe modelo de S com
um átomo em (α)_k — basta aplicar o Lema FA a α_k em vez de α_0.
O caso degenerado de §1 está resolvido: a existência de átomo em α_k
não precisa ser suposta, é construída.

**Por que o átomo fresco resolve o problema.** O obstáculo da rota (b)
era que os falsificadores de α_k podiam ter um padrão fixo no átomo
a_1 (todos com a_1 = b — o Caso 2 de §6), e aí nenhuma modificação
funciona. O átomo fresco **não tem padrão**: como ele não ocorre em α_0,
os falsificadores de α′_0 são livres nele — F = {0,1} por construção.
A cirurgia escolhe o átomo em vez de recebê-lo.

---

## §4. Lema (modificação, P)

**Lema M (P).** Seja (M_0, π, α) ⊨ S, k < m, a ∈ at((α)_k) e b ∈ {0,1}.
Suponha que existe um falsificador y de (α)_k com y(a) = ¬b.
Então existe um modelo (M_0, π′, α′) ⊨ S com (α′)_k tautologia sob
a = b — isto é, todo falsificador de (α′)_k tem a = ¬b.

*Prova.* Defina α′ por α′_k = α_k ∨ (a ↔ b) e α′_i = α_i para i ≠ k;
defina π′ como π seguido da derivação de EF de D → D′ (Lema W,
β = (a ↔ b)) e modus ponens.

- **(S1)** lista preservada. ✓
- **(S2)** at(α′_k) = at(α_k) ∪ {a} = at(α_k), pois a ∈ at(α_k). ✓
- **(S3)** π′ : P ⊢ α′ pelo Lema W (α_k → α_k ∨ (a ↔ b) é
  A → A ∨ B) e P ⊇ EF. ✓
- **(S4)** (α′_k) é falsificável: o falsificador y dado falsifica
  α_k e falsifica (a ↔ b) (pois y(a) = ¬b), logo falsifica α′_k.
  Os demais disjunctos não mudam. ✓
- **Prescrição:** qualquer v com v(a) = b satisfaz (a ↔ b), logo
  satisfaz α′_k. Todo falsificador de α′_k tem a = ¬b. ∎

---

## §5. Teorema (Q-α_k): SIM (P) — B-std falha, E1 estende-se ao padrão

**Teorema (Q-α_k, P).** Seja k ∈ {0,1} padrão e b = bit_1(k).
A teoria S⁺ = S + "c ∈ at((α)_k)" + Presc(c, k, b) é consistente.
Em particular, Φ_{N,k} é insatisfazível no modelo construído, para
N = ⟨a_c⟩, e **B-std falha** e **E1 estende-se ao alcance padrão**.

*Prova.* Parte-se de qualquer modelo (M_0, π, α) ⊨ S (existe sob (ST),
[K19] passo (2)).

1. **Átomo fresco.** Aplique o Lema FA a α_0 (k = 0, b = 0):
   obtém-se (M_0, π′, α′) ⊨ S com c ∈ at((α′)_0) fresco e
   falsificadores de (α′)_0 realizando c = 0 e c = 1. (Para k = 1,
   o mesmo argumento com α_1 e b = 1.)
2. **Modificação.** Como há falsificador de (α′)_0 com c = 1 = ¬b,
   o Lema M dá (M_0, π′′, α′′) ⊨ S com (α′′)_0 tautologia sob
   c = 0 — isto é, Presc(c, 0, 0) vale. O modelo final satisfaz S⁺.
   Logo S⁺ é consistente. ∎

**Consequência 1 — Φ insatisfazível (P).** No modelo final,
Φ_{N,0} = ¬a_c ∧ ¬(α′′)_0 é insatisfazível: todo falsificador de
(α′′)_0 tem c = 0 (prescrição), logo nenhum falsificador tem c = 1,
e Φ_{N,0} exige c = 1 (via o espelho a_c). Pela caracterização exata
de `c-coord-alfa-concreto.md` §4 (Φ_{N,k} insatisfazível ⟺
((a_1 ↔ bit_1(k)) → α_k) ∈ TAUT), isto é exatamente a prescrição.

**Consequência 2 — B-std falha (P).** Seja N = ⟨a_c⟩ o nome que lê o
espelho do átomo fresco c. N é padrão (ℓ = 1, sup(N) = {a_c}
padrão-finito — `c-coord-disparo-phi.md` §2.1). R(N) = {0,1} ⊆ m
(m não-padrão) e S_N^univ = {0,1} (mesmo argumento de disparo-phi
§2.2: [a_c] ≠ 0 e [¬a_c] ≠ 0 em B(p), pois a_c = 1 falsifica ¬a_c
e a_c = 0 falsifica a_c; não depende de α). Afirma-se:

> **W_N = {1} no modelo final (P).**
>
> - **0 ∉ W_N:** um q com code(N,q) = 0 tem q(a_c) = 0; pela
>   correspondência de espelhos (H1 §1.1, (A)), a atribuição
>   correspondente em At(α′′) tem c = 0, logo satisfaz (α′′)_0
>   (prescrição), logo Fals(q, (α′′)_0) = 0.
> - **1 ∈ W_N:** tome um falsificador y de (α′′)_1 = α_1 (S4;
>   α_1 não foi tocado pelas cirurgias) e estenda-o com c = 1
>   (montagem p-tempo; localidade, pois c ∉ at(α_1)). O q
>   correspondente tem code(N,q) = 1 e Fals(q, (α′′)_1) = 1.

Logo W_N = {1} ⊉ {0,1} = S_N^univ. Pela redução
(`c-coord-abertos.md` §2.1; provada em
`c-coord-forcing-contraexemplo.md` §2.2): sob R1, (C-coord)^tot
para N ⟺ W_N = ∅ ou W_N ⊇ S_N^univ; para N padrão, W_N ≠ ∅ por
K-FP′ (J2 §2). Aqui W_N ≠ ∅ e ⊉ S_N^univ — logo **(C-coord)^tot
falha para o nome padrão N**, e **B-std falha (P)**.

**Consequência 3 — E1 estende-se ao padrão (P).** A falha de
(C-coord)^tot para N significa: existe G universal com ν_G(N) = 0
(0 ∈ S_N^univ), ν_G(δ_N) = 1 (0 < m), ν_G(τ_N) = 1 (W_N ≠ ∅,
logo [τ_N] = 1 — a disjunção tem um disjuncto constante 1), e
nenhum q ∈ M_0 com code(N,q) = 0 e Fals(q, (α′′)_0) = 1
(0 ∉ W_N). Isto é ¬(C-coord)^tot com **nome padrão** — o Teorema E1
(`c-coord-rota-e.md` §8, provado para o nome não-padrão N_{i₀})
estende-se ao alcance padrão, sem nenhum E-flex novo, exatamente
como `c-coord-alfa-concreto.md` §5 previa no caso (Q-α_k) = sim.

**Escopo.** O resultado é sob **R1** (a redução usada é R1-específica).
Sob a leitura alternativa-total, a questão análoga (B-std-alt) segue
aberta (C) — a extensão de E1-alt ao padrão não foi testada aqui.

---

## §6. A tricotomia geral e o lema do flip (complemento)

A cirurgia dos §§3–4 pode ser vista contra o pano de fundo de uma
tricotomia geral, que vale para **qualquer** modelo e qualquer átomo
— e que mostra por que o átomo fresco é o movimento decisivo.

**Tricotomia (P, análise meta-teórica).** Seja (M_0, π, α) ⊨ S,
a ∈ at((α)_k) e b ∈ {0,1}. Seja F ⊆ {0,1} o conjunto dos valores de
a realizados pelos falsificadores de (α)_k em M_0 (F ≠ ∅ por (S4);
F é definido na meta-teoria, não internamente). Três casos:

1. **F = {¬b}:** a prescrição já vale no modelo dado (α_k é
   tautologia sob a = b). Nada a fazer.
2. **F = {b}:** α_k é tautologia sob a = ¬b. A prescrição falha, e
   nenhuma modificação funciona (não há falsificador com a = ¬b).
   Precisa-se do flip (abaixo).
3. **F = {0,1}:** há falsificador com a = ¬b — o Lema M aplica-se
   e a prescrição é construída.

O Lema FA **aterra no Caso 3 por construção**: o átomo fresco é livre
nos falsificadores. A tricotomia explica também por que a rota (b)
(§7) não era o caminho: o padrão de falsificadores de um α dado pode
ser qualquer um dos três casos — não há obstrução estrutural, e sim
liberdade de cirurgia.

**Lema do flip (P, condicional a fecho por substituição).** No Caso 2,
seja α^flip a lista α com o átomo a substituído por ¬a em todas as
fórmulas, e π^flip a prova π com a mesma substituição em todas as
linhas. Então (M_0, π^flip, α^flip) ⊨ S e (α^flip)_k é tautologia
sob a = b.

*Prova (esboço).* (S1): a lista e a disjunção são preservadas; a
substituição não muda os conjuntos de átomos. (S2): at((α^flip)_i) =
at((α)_i). (S3): π^flip : P ⊢ α^flip — **isto exige que P seja
fechado por substituição**: a substituição de ¬a por a numa prova
de EF dá uma prova de EF (os axiomas de Frege são esquemáticos; a
construção é função PV, verificável em T_PV por indução aberta no
comprimento da prova). Para P = EF + axiomas extras, a substituição
preserva os axiomas de EF, mas os axiomas extras substituídos
precisam estar no conjunto p-tempo — o que é exatamente uma das
"nice properties" de pps fortes: [K19] §1 cita [Kra25, Thm. 2.4.4]
para as boas propriedades dos pps fortes. (S4): um falsificador y
de α_i dá um falsificador y^a (y com a trocado) de (α^flip)_i.
Prescrição: v satisfaz (α^flip)_k ⟺ v^a satisfaz α_k; como α_k é
tautologia sob a = ¬b (Caso 2), (α^flip)_k é tautologia sob a = b. ∎

**Status honesto do flip.** A definição de pps forte e a citação de
[Kra25, Thm. 2.4.4] foram verificadas por leitura direta de [K19] v5
§1 (A). O **conteúdo** de Thm. 2.4.4 (se inclui fecho por substituição)
**não** foi verificado diretamente — [Kra25] é livro (CUP 2025), sem
acesso aberto aqui. O flip fica, portanto, marcado como
**(P) condicional a (A)**: se o fecho por substituição de pps fortes
for confirmado em [Kra25, Thm. 2.4.4], o Caso 2 está resolvido; se
não for, o Caso 2 permanece aberto (C) para um modelo dado — **sem
afetar o Teorema §5**, que não usa o flip (o átomo fresco evita o
Caso 2). Verificação do texto de Thm. 2.4.4 fica como item de checagem
futura, de baixo custo e sem urgência.

---

## §7. Rota (b): o lema estrutural — não necessária

A rota (b) (`c-coord-alfa-concreto.md` §5) pedia um lema estrutural
sobre padrões de falsificadores a partir de (S1)–(S4) que decidisse
(Q-α_k). **Não foi necessária: a construção (c) venceu.** Registra-se
o que ela diria, para fechar o programa das três rotas:

- O que um lema estrutural diria: "para todo modelo de S e todo
  átomo a ∈ at((α)_k), o conjunto F dos valores realizados pelos
  falsificadores é {0,1}" — isto é falso em geral (o Caso 2 da
  tricotomia é realizável a priori: α_k pode ser tautologia sob
  a = ¬b sem violar (S1)–(S4)).
- O que a cirurgia mostra no lugar: **não há obstrução estrutural** —
  os padrões de falsificadores são livres: dado qualquer modelo,
  pode-se construir outro em que o padrão desejado vale. A liberdade
  vem da cirurgia (modificar α), não de uma propriedade de α dado.
- Rota (b) encerrada como **moot (P)**: a pergunta que ela faria
  ("(S1)–(S4) forçam algum padrão?") tem resposta **não (P)** —
  a cirurgia é a prova de que não forçam.

---

## §8. Afinidades e diferenças com a construção de R-α

A tarefa pedia registrar afinidades e diferenças com R-α. R-α é o
lema (∗′) (N2 §2.4): construir M_0 ⊨ T_S que **omite** o tipo
∃e ValidDer(e, Taut(α̂)), via compacidade + Henkin (N3 §3.1), com o
canto χ≡⊤ e o gap de §2.4 (a separação entre subconjuntos finitos que
exigem χ≡⊤ global).

**Afinidades.**

1. **Mesma forma de pergunta.** Ambas são construções de modelo com
   prescrição: R-α pede um modelo de T_S que *omite* um tipo
   (uma sentença Σ sobre α̂); (Q-α_k) pede um modelo de S que
   *satisfaz* uma sentença Π^b_1 sobre α_k (a prescrição). Em ambos
   os casos, a teoria de base (T_S, resp. S) é consistente sob (ST)
   e a questão é o que mais se pode impor a um modelo dela.
2. **Mesma fonte de modelos.** Ambas partem de modelos dados por
   compacidade/KPT sob (ST); nenhuma constrói o modelo "do zero" a
   partir de modelos finitos elementares — o trabalho é sobre um
   modelo já existente.
3. **O framework E-flex como pano de fundo.** Ambas vivem no mesmo
   universo (M_0 ⊨ T_S, B(p), padrão-finito) e usam o mesmo vocabulário
   de montagem p-tempo e colagem por (S2).

**Diferenças.**

1. **Técnica: cirurgia vs. compacidade/Henkin.** R-α constrói o
   modelo por **compacidade**: mostrar que todo subconjunto finito
   de T_S^χ é satisfazível e aplicar Henkin — o que exige verificar
   modelos finitos e esbarra no gap de N3 §2.4 (a separação χ≡⊤
   global). (Q-α_k) constrói o modelo por **cirurgia interna**:
   modifica-se (π, α) dentro de um modelo dado, por funções PV.
   Não há verificação de subconjuntos finitos, não há Henkin, não
   há canto χ≡⊤ — e, portanto, nenhum análogo do gap de N3 §2.4.
2. **O que é difícil é diferente.** Em R-α, o difícil é a **omissão**
   (evitar que um tipo seja realizado — uma condição negativa sobre
   todos os elementos do modelo). Em (Q-α_k), o difícil aparente era
   a **prescrição** (forçar um padrão de falsificadores) — mas a
   cirurgia mostra que ela é fácil: basta enfraquecer o disjuncto
   (A → A ∨ B), uma operação que EF faz de graça.
3. **O preço é diferente.** R-α paga com o canto χ≡⊤ (C) e o gap
   de separação (C). (Q-α_k) paga apenas com o Lema W — uma
   derivação de EF — e com o fato de codificação (A) (átomos <
   |φ|). O preço é ordens de grandeza menor; é por isso que
   (Q-α_k) fecha e R-α segue aberto.
4. **Coleção.** A cirurgia é **livre de coleção**: cada passo modifica
   um único disjuncto por uma função PV; não há colagem de
   não-padrão-muitos pedaços (o obstáculo do Teorema K e da prova
   original do ramo-L, reparado em `c-coord-disparo-phi.md` §1.4).
   A rota de compacidade de R-α, ao contrário, é justamente onde a
   coleção morde (subconjuntos finitos arbitrários de uma teoria
   com o canto global).
5. **Status.** (Q-α_k): **fechado (P)**. R-α: **aberto (C)**,
   inalterado por este documento — a cirurgia não se transfere para
   a omissão (enfraquecer um disjuncto não omite um tipo; e o tipo
   de R-α é sobre *derivações*, não sobre falsificadores).

**Lição metodológica (P).** Quando a prescrição é uma sentença sobre
α que pode ser realizada por **enfraquecimento** de um disjuncto
(A → A ∨ B), a cirurgia interna resolve — não é preciso compacidade.
Quando a prescrição é uma **omissão** (R-α), o enfraquecimento não
ajuda e a compacidade é o caminho — com o seu gap. A distinção
enfraquecimento/omissão é o critério que decide qual técnica usar.

---

## §9. O que muda: DD16, B-std, E1, e o que fica aberto

**DD16 — atualização proposta (não aplicada ao GitHub; aguardar
aprovação de Euzébio).** Em `c-coord-abertos.md` §5, DD16 registrava
"B-std e (E-v) alt-total abertas (C)". Com este documento e com
`c-coord-disparo-phi.md`:

- **(E-v) alt-total:** provada (P) — disparo-phi §1.5.
- **B-std:** **refutada (P)** — este documento, §5. A cobertura falha
  para o nome padrão N = ⟨a_c⟩ (W_N = {1} ⊉ {0,1}).
- **E1:** estende-se ao padrão (P) — este documento, §5. O Teorema E1
  (rota-e §8, nome não-padrão N_{i₀}) vale agora também com nome
  padrão.
- **DD16 (nova formulação):** "E1 fechado (P) e estendido ao padrão
  (P); B-std refutado (P); (E-v) alt-total provada (P). Abertos (C):
  N.2/N.3, R-α, R-β, H-χ, Q-compactness (inalterados); B-std-alt
  (leitura alternativa-total) aberto."

**O que fica aberto (C), inalterado:**

- N.2/N.3, R-α, R-β, H-χ, Q-compactness — nada neste documento os toca.
- **B-std-alt** — o análogo de B-std sob a leitura alternativa-total:
  a redução usada (§5) é R1-específica; a extensão de E1-alt ao padrão
  não foi testada.
- **(Q-α_k) sob a alternativa-total** — a prescrição faria sentido
  análogo, mas a redução B-std-alt ⟺ (C-coord)^tot-alt não foi
  estabelecida.
- **O flip (Caso 2)** — condicional ao fecho por substituição de
  pps fortes (§6); item de checagem em [Kra25, Thm. 2.4.4].

**Próximos passos sugeridos (para decisão de Euzébio):**

1. Registrar a atualização de DD16 no dossiê (INDICE v6.64) — após
   aprovação do conteúdo deste documento.
2. Registrar a restrição de escopo do "Sentido" de H1 §1.1 (já
   refutado nas duas direções no alcance não-padrão; agora também
   no padrão, via E1 estendido) — item pendente desde
   `c-coord-abertos.md` §5.
3. Auditoria do gap de N3 §2.4 contra o framework B(p)/padrão-finito
   (item pendente desde `c-coord-abertos.md` §5) — inalterada, mas
   agora com a lição metodológica de §8 (enfraquecimento vs. omissão)
   como guia.
4. O modelo Lean toy (`lean4/CcoordToy.lean`, proposto, não tentado)
   — agora com um teorema a mais para modelar (a cirurgia é
   elementar: enfraquecimento de disjunção + átomo fresco).

---

## §10. Referee hostil interno

**H-34 — O fato de codificação (átomos < |φ|).** O Lema FA usa
c = |α| ∉ At(α). Se a codificação do dossiê não tiver essa
propriedade, o lema precisa de outro átomo fresco. *Resposta:* a
propriedade é padrão em toda codificação de Gödel de fórmulas
(subfórmulas têm códigos menores); e mesmo sem ela, basta *algum*
número fora do conjunto codificado At(α) — que existe porque At(α)
é limitado por |α| e M_0 tem números maiores. O ponto é (A), não
(C); a verificação contra a codificação exata do dossiê é um item
de checagem, não um gap.

**H-35 — A derivação de D → D′ é mesmo de EF?** A regra derivada
"de A → B, infere (C ∨ A) → (C ∨ B)" é uma derivação de Frege de
tamanho constante; a indução sobre a lista concatena derivações
de Frege. Nenhum axioma extra de P é usado. *Resposta:* sim — o
Lema W é EF puro, e P ⊇ EF por definição de forte. O único ponto
que exige cuidado é a formalização em T_PV (indução aberta sobre
o predicado PV "a derivação até j é válida") — padrão em aritmética
limitada, e a construção é uma função PV explícita.

**H-36 — A cirurgia preserva o resto do framework?** Modificar α
muda τ_N, code, W_N — que são definidos *relativos* a α. *Resposta:*
é exatamente o ponto: o teorema é sobre a existência de *um* modelo
de S com a prescrição, e os objetos do dossiê adaptam-se a α.
O que é preservado: m (não-padrão), a estrutura da lista, T_PV,
(S1)–(S4). Nada mais é suposto.

**H-37 — O flip depende de [Kra25, Thm. 2.4.4], não verificado.**
*Resposta:* registrado honestamente em §6. O Teorema §5 não usa o
flip. O item é de checagem futura, não bloqueia nada.

**H-38 — B-std é universal sobre modelos?** A refutação por um
modelo só vale se B-std quantifica sobre modelos. *Resposta:* sim —
(C-coord)^tot é "para todo M_0 ⊨ T_S, todo G universal, todo N"
(`q1-plano-fechamento.md` §8), e B-std ⟺ (C-coord)^tot para nomes
padrão (`c-coord-abertos.md` §2.1). Um contra-modelo refuta a
afirmação universal. O modelo construído é um modelo de S
legítimo (sob (ST)), logo a refutação vale.

**H-39 — A tricotomia é meta-teórica, não interna.** F é definido
na meta-teoria (o conjunto de padrões realizados pelos falsificadores
em M_0). *Resposta:* correto — e é suficiente. Cada caso é tratado
por uma construção interna; a tricotomia é apenas a análise de casos
que organiza as construções. Nenhuma afirmação interna sobre F é
usada.

**H-40 — A prescrição usa "TAUT" no sentido semântico?** *Resposta:*
sim, e é o sentido do dossiê: a caracterização de
`c-coord-alfa-concreto.md` §4 (Φ_{N,k} insatisfazível ⟺
((a_1 ↔ bit_1(k)) → α_k) ∈ TAUT) já usa TAUT semanticamente.
A prescrição como escrita (§1) é ∀v (v(c) = b → v ⊨ (α)_k) —
equivalente.

**H-41 — O átomo fresco c é mesmo um "átomo" no sentido do nome?**
O nome N = ⟨a_c⟩ lê o *espelho* a_c de c. *Resposta:* c ∈ At(α′′)
é um átomo da fórmula; o espelho a_c é o átomo correspondente no
poset B(p), exatamente como a_1 em `c-coord-disparo-phi.md` §2.1.
A correspondência de espelhos (H1 §1.1) transporta a prescrição
de c para a_c. O argumento de S_N^univ = {0,1} é idêntico ao de
disparo-phi §2.2 (não depende de α).

---

## §11. Fontes

- **[K19] v5, §1 (A, verificado por leitura direta em 10/12/2026):**
  "we define a strong pps to be an extension of EF (Extended Frege,
  cf. [CR79]) by a p-time set of tautologies as extra axioms (see
  [Kra25, Thm.2.4.4] for their nice properties). Every pps can be
  p-simulated by a strong one." Hipótese (ST) para P forte;
  "(ST) holds for all strong proof systems (equivalent to saying
  that it holds for EF)".
- **[K19] v5, §3 (A, verificado por leitura direta):** "Take a strong
  pps P that satisfies the condition in (ST) and is also p-bounded."
  "For a pps P let Ref_P be the universal valid L_PV formula
  x:P⊢y → (¬y)∉SAT." Passo (2): "If S were inconsistent then
  applying the KPT theorem ... to the universal theory with axioms
  listed in the first three items would give p-time functions
  computing moves of a student that solves DD_P in a constant number
  of rounds, thus violating (ST). Let M be a model (necessarily
  non-standard) of S."
- **[Kra25, Thm. 2.4.4] (A via citação em [K19] §1; conteúdo não
  verificado diretamente):** boas propriedades dos pps fortes —
  usado apenas para o flip (§6), não para o Teorema §5.
- **Dossiê (clone `/tmp/gk-dd16`, INDICE v6.63):** H1 §1.1
  (definição de τ_N, correspondência de espelhos); J2 §2 (nomes,
  K-FP′, Nota sobre compatibilidade); M §2 (N_s); N2 §2.4
  (lema (∗′) = R-α); N3 §§2.4, 3.1 (compacidade + Henkin + χ≡⊤,
  gap de separação).
- **Documentos da meta:** `c-coord-alfa-concreto.md` (§§3–5:
  α genérico, caracterização de Φ_{N,k}, (Q-α_k), três rotas);
  `c-coord-disparo-phi.md` (§2: nome N = ⟨a_1⟩, R(N), S_N^univ,
  dicotomia de Φ); `c-coord-abertos.md` (§§1–5: (E-v), B-std,
  redução, DD16); `c-coord-rota-e.md` (§8: E-flex, Teorema E1);
  `c-coord-forcing-contraexemplo.md` (§2.2: redução).
