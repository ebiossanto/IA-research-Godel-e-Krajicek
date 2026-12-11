# Auditoria de R-α — a lacuna de N3 §2.4 contra o arcabouço B(p)/padrão-finito

**Data:** 10/12/2026. **Status:** R-α segue **ABERTA (C)** — a lacuna não fecha, mas é
relocalizada com precisão: o que era "omissibilidade do tipo" vira **H-om-fin**,
e a colagem padrão-finita fecha só a parte proposicional. Nada no GitHub;
Krajíček não contatado.

**Documentos anteriores:** `c-coord-extracao-reformulada.md` (§§5–7 — (A) bloqueada;
R-α como rota viva); `c-coord-q-compactness.md` (§§2, 5 — Q-equiv; Thm 2.1-corrigido;
(J)); `c-coord-q-aut.md` (§§2–5 — Cor. 2.2 quebrado; (Q-aut) como fato sobre `D`);
`c-coord-rota-e.md` §8.3 (lema do fecho padrão-finito; E-flex); `c-coord-q-w.md` §4
(`T_f` de `N_s`; Q-compactness provada); `c-coord-n2-n3-k1-k3.md` (K-equiv; G0);
`H1_colecao_refutacao.md` §§1.3, 2.2, 3.3; `N2_residuals_RA_RB.md` (v5);
`N3_construction_compactness_chi_top.md` (§§1–2, 6–7); `N3_rodada2_referee.md`.

**Classificação:** **(A)** = afirmação de fonte; **(P)** = leitura própria verificada
a partir da fonte; **(C)** = conjectura / questão aberta. Nada marcado (P) aqui é
"provado" fora do escopo indicado.

---

## 0. Veredito em uma tabela

| Item | Veredito |
|---|---|
| R-α = lema (∗′) (N2 §2.4) | **ABERTA (C)** — inalterada; gap relocalizado |
| Lacuna de N3 §2.4, como enunciada | **PERGUNTA ERRADA (P)** — "omissível em todo `M`" é mais forte que o necessário; a correta é H-om-fin |
| Subconjuntos finitos **sem** `χ≡⊤` | **CONSISTENTES (P)** — lema novo, §3.2 |
| Subconjuntos finitos **com** `χ≡⊤` | Consistência ⟺ (∗′_fin) **(P)** — o gap não fecha; é a mesma dificuldade em forma finita |
| Colagem padrão-finita (rota-e §8.3) | Fecha a parte **proposicional** (P, condicional, §3.4); não toca a parte Der/ValidDer |
| H-χ (canto `χ≡⊤`) | Sob a reconstrução do §2, **é (∗′) (P)** — não é hipótese independente |
| Rota do submodelo (evitar o testemunho) | Trava na **escolha dos falsificadores** (P, §4) — coleção M-finita indispensável ali; versão externa aberta (C) |
| Level-2 de N3 §7.6 (model-checker) | Como enunciado, **INVIÁVEL (P)** — nenhum `α` padrão existe; corrigido: só regressão do mecanismo |
| Regressão §7.4 (`n3_hsepar_certificate.json`) | **Mecanismo apenas (P)** — confirmação do referee A2; nenhuma regressão proposicional toca o lift |
| N.2/N.3 (dicotomia) | **(C), inalterada** — §5 |

---

## 1. O que é R-α

### 1.1 O lema (∗′) (N2 §2.4, (C))

> **Lema (∗′) (C).** Existe modelo `M_0` de `T_PV` (**só** universais verdadeiras —
> **não-elementar**: extensões elementares de `ℕ` forçam o testemunho via
> completude `Π₂` verdadeira, I1 A.7) contendo `α̂, π̂, m̂` tal que:
> **(a)** `(S2)(S3)(S4)` verdadeiras neles; **(b)** **nenhum** `e ∈ M_0` tem
> `ValidDer(e, Taut(α̂))` — daí, por (U1), `M_0 ⊭ σ` (R-α realizada).

Aqui `σ :≡ ∃e Der(e, Taut(α̂))` é a sentença-alvo fixa (N2 §1), `Der` é o predicado
padrão de derivação EF, `ValidDer` é a checagem explícita da mesma relação, e (U1)
(`Der → ValidDer` por construção) faz a omissão do nível `ValidDer` bastar para
`¬σ`. `Taut(α̂)` é a fórmula que exprime "α̂ é tautologia" (o big-and sobre as
atribuições — exponencial em tamanho; N2 §2.4 registra que `Taut(α̂)` **não é
termo** da linguagem). R-α é, portanto, a afirmação de que **a completude de EF
falha na fórmula não-padrão `Taut(α̂)` em algum modelo de `T_S`**: `Taut(α̂)` é
tautologia (por (S3)) e mesmo assim não tem prova EF **no modelo**. A
plausibilidade vem de que a construção da prova por tabela-verdade é exponencial
em `|α̂|` — não é função PV — logo `T_PV` não tem razão para provar a existência
da prova; mas "não tem razão para provar" não é "existe modelo sem ela" (C).

### 1.2 O que (∗′) entregaria (N2 §4, (P)+(C))

> **N2.3′ (P)+(C em (∗′)).** Sob (∗′) e **Σ₁-sonoridade de ZFC**: **(i)** existe
> `M_0 ⊨ T_S` com `M_0 ⊭ σ` — o chifre **(β)** de N.2 é **realizável**;
> **(ii)** `ZFC ⊭ G_eff`, com `G_eff :≡ ∀M ⊨ T_S^eff (M ⊨ σ)` — o global
> **(α)-efetivo** não é demonstrável.

E o que N2.3′ **não** diz (honestidade, FATAL-2 corrigido): **(a)** nada sobre o
global sobre o `T_S` **completo** (co-r.e., não r.e.); **(b)** o lado oposto —
"ZFC prova que **todo** modelo de `T_S` omite" — é **compatível** com (i)+(ii) e
**não foi excluído**; **(c)** logo o que (i)+(ii) entregam é: o chifre (β) é
realizável, e a rota "ZFC decide pelo **global (α)**" está **bloqueada no escopo
efetivo** — a dicotomia N.2 não fecha por ZFC **nessa rota**.

### 1.3 A construção tentada: N3 via compactness + Henkin + canto χ≡⊤

N3 tenta construir (∗′) por compacidade: linguagem expandida
`ℒ_S^* = ℒ_S + { x_l : l ∈ ℕ }`, teoria
`T_S^χ = T_S ∪ { χ_⊥(x_l) → ⊥ : l ∈ ℕ } ∪ { χ≡⊤ }`, onde `χ_⊥` é o tipo
adversarial a omitir e `χ≡⊤` é a sentença de canto `∀x (χ(x) = ⊤)` (N3 §§2.1–2.2).
Por compacidade (Łoś, (A)), bastaria que **todo subconjunto finito** de `T_S^χ`
fosse consistente; o modelo viria por Henkin (§3.1). O que N3 já fechou: o
**mecanismo** de H-separ (projeção/separação finita) é **(P) executável** —
Teorema 4.3 via `gk_dd_cert.py`, regressão `n3_hsepar_certificate.json` (§7.4) —
e o **lema de constantes frescas** (§7.3, (P)): um subconjunto finito com `k`
universais e `L` cantos usa `≤ Σ_j a_j + L` constantes novas. O que permanece
(C): o **lift** (§2.4) e **H-χ** (a consistência de `χ≡⊤` com `T_S`).

> **A lacuna de N3 §2.4, como escrita (A).** A compacidade exige checar todo
> subconjunto finito de `T_S^χ`. A verificação para subconjuntos que **exigem
> χ≡⊤ global** — por exemplo `{ T_S ; χ_⊥(x_1)→⊥ ; χ≡⊤ }` — é o problema: a
> consistência do lado leal do tipo `χ_⊥` é a pergunta fundamental: "`χ_⊥` é
> omitível em toda `M ⊨ T_S`? Em particular, quando a linguagem contém funções
> que silenciosamente produzem `χ_⊥` via (S3)+(S4)?"

---

## 2. Primeiro passo da auditoria: o que é χ — reconstrução e dilema

N3 nunca escreve a definição de `χ`. O texto usa `χ` ora como **tipo** (`χ_⊥`,
§1.2: "o tipo consistente (singleton sem conclusão de ValidDer/Der — ver N2
§2.2 (i))"), ora como **predicado** (`χ≡⊤`, §1.1: "o predicate de canto que
assume 0/1"), sem uma definição que ligue os dois usos. Para auditar, é preciso
fixar a leitura — e a leitura que torna o documento coerente é única:

> **Reconstrução (P, leitura deste documento — N3 não a escreve).**
> `χ_⊥(x) :≡ ValidDer(x, Taut(α̂))` — a fórmula adversarial; o "tipo" `χ_⊥` é
> o singleton `{ ValidDer(x, Taut(α̂)) }`, e omiti-lo é exatamente a condição
> (b) de (∗′). `χ(x) :≡ ¬ValidDer(x, Taut(α̂))`, e `χ≡⊤ :≡ ∀x ¬ValidDer(x,
> Taut(α̂))` — a sentença de canto é a condição (b) universalizada. As sentenças
> de canto `χ_⊥(x_l) → ⊥` são então `¬ValidDer(x_l, Taut(α̂))` — instâncias de
> `χ≡⊤`.

A reconstrução é corroborada por N2 §2.4: o "canto χ≡⊤" é ali o caso das universais
com antecedente trivial (`∀x ValidDer(f(x),g(x))`), em que a construção deve evitar
a coincidência denotacional `g(t̄)^{M_0} = Taut(α̂)` — ou seja, o canto é
precisamente o lugar onde um `ValidDer` de `Taut(α̂)` poderia aparecer sem
antecedente a falsificar. E N2 §2.2 registra que a omissão do nível `ValidDer`
basta para `¬σ`, via (U1).

> **Dilema (P).** Ou `χ` é o predicado **definido** acima, via `ValidDer` — e
> então **H-χ é (∗′)**: a consistência de `T_S + χ≡⊤` é a consistência de
> `T_S^¬ := T_S + ¬σ` (N2 §1), a menos da identificação Der/ValidDer (U1).
> Ou `χ` é um símbolo de predicado **novo**, sem axiomas que o liguem a `Der` —
> e então H-χ é **trivial** (dado `T_S` consistente, interprete `χ` como `⊤`),
> mas **vácua**: um modelo de `T_S + ∀x χ(x)` nada diz sobre `ValidDer`, e N3
> não prova nada sobre R-α. Não há terceira leitura no texto. Em qualquer dos
> dois ramos, **N3 não tem dois itens independentes** ("lift" + "H-χ"): sob a
> leitura definida, H-χ **é** o alvo e o lift é o meio; sob a leitura nova, H-χ
> é trivial e o lift é todo o conteúdo — mas o conteúdo é a própria (∗′)
> reescrita. O mapa de N3 §6 ("dois itens localizados") é corrigido aqui: **um
> item, H-om-fin (§3.3)**.

**Consequência imediata (P).** A resposta de Krajíček a Q4 (30/11, (A):
Condition 1 é hipótese sobre o modelo-base `M`) sanciona o **padrão** "impor
condições como hipóteses sobre `M`" — mas não prova H-χ, como N3 §0 já registra
honestamente. Adotar `χ≡⊤` como hipótese (estilo rota D) daria uma (∗′)
**condicional**, e N2.3′ condicional — não um fecho de R-α. A decisão de adotar
ou não é de Euzébio, como a decisão (K1)/(K3); não é um teorema.

---

## 3. A auditoria contra o arcabouço B(p)/padrão-finito

### 3.1 "Finito" em N3 é padrão-finito (P)

A mesma desambiguação das Ambiguidades 7 e 8 vale aqui: "finito" na compacidade
de N3 é **padrão-finito** (uso ordinário; linhagem Kra95 §9.4; o lema de
constantes frescas §7.3 já opera com bounds padrão-finitos — `≤ Σ_j a_j + L`).
A leitura M-finita é rejeitada pelos mesmos motivos de rota-e §8.3: um filtro
é fechado sob meets padrão-finitos, não sob meets internos. Cada subconjunto
finito `F ⊆ T_S^χ` menciona, portanto, **padrão-finitamente** muitas sentenças,
com termos **sintaticamente padrão** (cada termo de `F` é uma string padrão —
grau e tamanho padrão). Este fato é o que torna aplicável o argumento de
separação de tamanhos de N2 §2.4 (`2^{at(α̂)} > |t̄|^d` para todo termo `t̄` de
grau padrão `d`): os termos que podem gerar a coincidência `g(t̄) = Taut(α̂)`
num dado `F` são padrão-finitos em número e padrão-limitados em tamanho — ver
§3.5.

### 3.2 Lema novo: subconjuntos finitos sem χ≡⊤ são consistentes (P)

> **Lema (F-sem-canto, (P)).** Todo subconjunto finito `F ⊆ T_S^χ` com
> `χ≡⊤ ∉ F` é consistente.

*Prova.* `F` consiste em finitas sentenças de `T_S` (finitas universais de `T_PV`
e possivelmente (S2)(S3)(S4)) mais finitas sentenças de canto
`χ_⊥(x_l) → ⊥`, `l ∈ L` finito. Tome `M ⊨ T_S` — existe, dada a consistência
de `S` sob (ST) ([K19] passo (2), (A); modelos contáveis por Löwenheim–Skolem,
`c-coord-q-compactness.md` §3). Interprete cada constante nova `x_l` como `0`.
Sob a reconstrução do §2, a sentença de canto é `¬ValidDer(0, Taut(α))`, e
`ValidDer(0, ·)` é falsa — `0` não codifica derivação alguma (fato padrão da
codificação, (A)). As sentenças de `T_S` em `F` valem em `M` por `M ⊨ T_S`. Logo
`M`, com essa interpretação, modela `F`. ∎

N3 não registra este lema: a §2.4 trata "todo subconjunto finito" como um bloco
uniformemente problemático. Não é: **só os subconjuntos que contêm `χ≡⊤` são
problemáticos**. O lema estreita a lacuna a um único tipo de subconjunto.

### 3.3 Lema: subconjuntos com χ≡⊤ reduzem-se a (∗′_fin) (P)

> **Lema (F-com-canto, (P)).** Seja `F ⊆ T_S^χ` finito com `χ≡⊤ ∈ F`, e seja
> `A_F` o conjunto das sentenças de `T_S` em `F` (finitas universais de `T_PV`
> mais (S2)(S3)(S4), se presentes). Então `F` é consistente se e somente se
> `A_F + ∀x ¬ValidDer(x, Taut(α̂))` é consistente.

*Prova.* Sob a reconstrução do §2, `χ≡⊤` implica cada sentença de canto
(instância universal); logo todo modelo de `A_F + χ≡⊤` modela `F` (interpretando
os `x_l` arbitrariamente), e todo modelo de `F` modela `A_F + χ≡⊤`. ∎

> **Definição — H-om-fin (C, nova).** Para toda subteoria finita `A ⊆ T_PV`,
> `A + (S2)(S3)(S4) + ∀x ¬ValidDer(x, Taut(α̂))` é consistente.

> **Teorema (relocalização, (P)).** A consistência de todo `F ⊆ T_S^χ` finito
> equivale a H-om-fin. Em particular, a compacidade de N3 **não reduz a
> dificuldade**: H-om-fin ⟺ (∗′) por compacidade (a própria compacidade que N3
> invoca). O argumento de N3 é, portanto, **circular no sentido preciso**: os
> subconjuntos que ele precisa modelar para construir (∗′) são consistentes
> exatamente quando (∗′) vale em forma finita — que é o que se queria provar.

**Correção da pergunta de §2.4 (P).** "χ_⊥ é omitível em **toda** `M ⊨ T_S`?"
pergunta se `T_S ⊢ ¬σ` — estritamente mais forte que (∗′), que só pede **um**
modelo omitente. Um modelo de `T_S` pode perfeitamente realizar o tipo (ter um
`e` com `ValidDer(e, Taut(α̂))`) sem que isso toque (∗′). A pergunta correta
para a compacidade é H-om-fin — não a omissibilidade universal. Se a resposta à
pergunta de N3 fosse NÃO (algum modelo realiza o tipo), (∗′) poderia ainda valer
por outro modelo; se fosse SIM, seria um teorema muito mais forte que (∗′).
N3 §2.4 confunde as duas perguntas.

### 3.4 O que a colagem padrão-finita fecha — e o que não fecha (P)

O arcabouço novo dá o **lema do fecho padrão-finito** (rota-e §8.3, (P)): dada
uma semente `T` de condições proposicionais sobre `p`, se toda sub-conjunção
**padrão-finita** é satisfazível em `M_0` (por colagem de testemunhas locais,
possível por (S2) — átomos disjuntos — e (S4)), então o filtro externo gerado
é próprio, e o teorema do ideal primo booleano (externo) o estende a ultrafiltro
`G` — sem nenhum fecho M-finito, sem coleção. O padrão é o mesmo de Q-equiv
(`c-coord-q-compactness.md` §2) e do Teorema W-não-vazio (§4, interseção de
subcubos padrão-finita).

> **Lema condicional (parte proposicional, (P)).** Se todas as instâncias de um
> `F ⊆ T_S^χ` finito fossem **proposicionais sobre `p`** — isto é, se as
> condições de canto e as instâncias de (S2)(S3)(S4) em `F` se reduzissem a
> condições em `B(p)` — então `F` seria consistente pelo padrão de rota-e §8.3:
> cada sub-conjunção padrão-finita é satisfazível por colagem (S2)+(S4), o filtro
> é próprio, e o ideal primo dá o modelo. **A colagem padrão-finita fecha o
> gap para a parte proposicional.**

Mas as instâncias que importam para o gap **não** são proposicionais: as
conclusões (ii)/(iii) de N2 §2.2 — `ValidDer(t̄', Taut(α̂))` e
`Der(t̄', Taut(α̂))` — são instâncias **de primeira ordem** sobre o predicado
`Der`, e o antecedente `χ(t̄)` que a construção precisa falsificar é uma
condição de primeira ordem sobre códigos de derivações, não um subcubo de `B(p)`.
O lema do fecho padrão-finito não se aplica a elas: não há "testemunha local"
`w ∈ M_0` a colar, porque falsificar `χ(t̄)` não é satisfazer uma fórmula
proposicional — é exibir um modelo de `T_PV` em que um certo cálculo (a checagem
`Der`) dá `0` nos termos dados. **O gap estreita-se, portanto, a um ponto exato:
a parte proposicional está fechada pela colagem padrão-finita; o que resta é
puramente a parte Der/ValidDer — isto é, H-om-fin.** Nenhuma colagem de
condições proposicionais pode decidir se `A_F + χ≡⊤` é consistente, porque a
consistência ali é sobre o predicado `Der`, fora de `B(p)`.

### 3.5 O argumento de separação de tamanhos — plausibilidade, não prova (P/C)

N2 §2.4 propõe evitar a coincidência denotacional `g(t̄)^{M_0} = Taut(α̂)` por
contagem: `at(α̂) ≈ |α̂|` dá `2^{at(α̂)} > |t̄|^d` para todo termo `t̄` de grau
padrão `d`. Com §3.1, os termos de um dado `F` finito são padrão-finitos em
número e de grau padrão — logo a contagem se aplica a eles: **nenhum termo de
`F` pode "alcançar" o código de `Taut(α̂)` por tamanho** (P, como argumento de
contagem sobre os termos de `F`). Mas "nenhum termo de `F` alcança o código" não
é "existe modelo de `F`": a contagem mostra que a obstrução **não é de
contagem** — um modelo genérico evitaria a coincidência — mas não exibe o modelo.
A contagem é um argumento de plausibilidade para H-om-fin, não uma prova: ela
diz por que H-om-fin **deveria** valer, não que vale. O estatuto correto é:
**a separação de tamanhos remove a obstrução de contagem; a obstrução de
existência de modelo (H-om-fin) permanece (C)**.

### 3.6 A regressão §7.4 é mecanismo apenas — confirmação do referee A2 (P)

O referee de N3 (A2) já registra: a equivalência "lado1 SAT ≡ tipo `χ_⊥`
consistente" é uma **abstração proposicional** (as cláusulas `[3,4],[-3]` não são
as fórmulas (S2)(S3)(S4) reais). A auditoria confirma e explica o porquê: a
regressão demonstra o **mecanismo** de separação (Teorema 4.3 — projeção de
resolução), que é proposicional; o **lift** é de primeira ordem (Der/ValidDer) e
**nenhuma** regressão proposicional pode tocá-lo — nem esta, nem qualquer
instância futura do mesmo formato. A regressão está correta no que demonstra e
não deve ser citada como evidência para o lift. Pendência r3 do referee (frase
de abstração no JSON) mantida.

---

## 4. Tentativa de avançar a construção — onde trava, com precisão

### 4.1 A rota do submodelo: o ponto exato onde a coleção M-finita é indispensável

A rota natural para (∗′_fin), dado um modelo `M ⊨ T_S` em que `σ` vale (testemunha
`e₀` com `ValidDer(e₀, Taut(α))`), é **cortar `M` para um submodelo que evite
`e₀`**: seja `M'` a subestrutura gerada (fecho PV) por
`X = {α, π, m} ∪ { y_i : i < m }`, onde cada `y_i` é um falsificador de `α_i`
escolhido em `M`. Então:

- `M' ⊨ T_PV` (P): sentenças universais descem a subestruturas.
- `M' ⊨ (S1)(S2)(S3)` (P): (S1) (`π : P ⊢ α`) é checagem limitada — fórmulas
  `Δ^b_0` são absolutas entre subestruturas; (S2) é propriedade limitada de `α`;
  (S3) (tautologia) é universal.
- `M' ⊨ (S4)` (P, **dada a escolha dos `y_i`**): para `i ∈ M'`, `i < m`, o
  falsificador `y_i ∈ X ⊆ M'`.
- `M' ⊨ ∀x ¬ValidDer(x, Taut(α))` (C): vale **se e somente se** `M' ∩ D = ∅`,
  onde `D = { e ∈ M : ValidDer(e, Taut(α)) }` — isto é, se o fecho PV de `X`
  **evita** `D`.

> **O travamento exato (P).** A rota trava na **escolha dos `y_i`**: é preciso
> escolher falsificadores para **todos** os `i < m` — não-padrão-muitos —
> simultaneamente, de modo que o fecho PV do conjunto escolhido evite `D`. Cada
> `y_i` tem que ser escolhido entre os falsificadores de `α_i` (o conjunto
> `F_i` pode ser pequeno — até unitário), e cada escolha interage com as demais
> via os termos PV (um termo aplicado a `y_{i_1},…,y_{i_k}` pode cair em `D`).
> Isto é um problema de **evitação sobre não-padrão-muitos passos com injúria
> finita** — e é exatamente o lugar onde a **coleção M-finita é indispensável**:
> para montar `M'` é preciso ter, de uma só vez, um falsificador por índice, e
> a frente K registra que essa coleção **falha internamente**: K.2
> (`T_PV+BB+(S2)(S3)(S4) ⊢ ⊥`, (A)) diz que nenhum modelo de `T_S` satisfaz
> o esquema de coleção — os falsificadores não podem ser reunidos num conjunto
> codificado **dentro** do modelo.

Distinção precisa (P): K.2 bloqueia a versão **interna** da coleção (o conjunto
dos `y_i` como elemento de `M`); a construção de `M'` acima é **externa** (o
conjunto `X` vive na meta-teoria, e `M'` é uma subestrutura externa de `M`), de
modo que K.2 não a refuta diretamente. O que fica aberto é a versão externa: a
**questão de evitação** — existe escolha dos `y_i` cujo fecho PV evita `D`? —
para a qual não há argumento visível nem obstrução visível. **Estatuto: (C)**,
com o obstáculo localizado: a escolha simultânea de falsificadores com evitação
de `D`.

### 4.2 Por que a rota por compacidade não contorna o §4.1 (P)

A compacidade de N3 (§3.1, Henkin) constrói o modelo por fora, sem escolher os
`y_i` explicitamente — mas o preço reaparece nos subconjuntos finitos com `χ≡⊤`
(§3.3): a consistência deles **é** (∗′_fin), e nenhuma instância finita dela foi
exibida. A compacidade transfere a dificuldade, não a resolve: o modelo-limite
satisfaz (S4) porque a teoria o exige, mas cada subconjunto finito que exige
`χ≡⊤` exige, em forma finita, o mesmo modelo que se quer construir. O círculo é
exato: **(∗′) ⟺ H-om-fin**, e H-om-fin é o que falta.

### 4.3 O que os resultados já provados não dão (P)

- **Q-compactness / no-G (P):** teoremas sobre `M[G]` e sobre `T_f` padrão-finito;
  não dão modelo de `T_S + ¬σ`, nem falsificadores, nem evitação de `D`.
- **(Q-W) (P):** dá `T_f = {δ_{N_s} → τ_{N_s}}` refutado — matéria-prima sobre
  `B(p)`; nada sobre `ValidDer` de `Taut(α̂)`.
- **G0 (P):** dá índice novo **satisfeito** em `M[G]` — satisfatibilidade, não
  infalsificabilidade de derivações; silente sobre (∗′).
- **(Q-reach) (P):** alcançabilidade de índices novos como `code(N_id, v)` com
  `v ∈ M[G]` — externa; não dá computabilidade em `M_0` nem modelo omitente.
- **E*-S impossível (P):** nenhum estudante vence `DD_P` — é sobre o protocolo
  S-T, não sobre a existência de modelo omitente; não implica nem refuta (∗′).
- **H-separ / Teorema 4.3 (P):** mecanismo de separação proposicional; o lift é
  de primeira ordem e fica fora do seu alcance (§3.6).

Nenhum dos resultados do programa (C-coord) implica (∗′) ou H-om-fin — nem
positiva nem negativamente. R-α é **independente** deles, no estado atual do
conhecimento (C).

---

## 5. Veredito — e o que significa para N.2/N.3

### 5.1 Veredito da auditoria

> **R-α permanece ABERTA (C).** A auditoria **não** fecha a construção — mas
> entrega o mapa exato do gap, mais estreito que o de N3 §2.4: (i) a pergunta de
> §2.4 estava errada (omissibilidade universal, mais forte que o necessário) e é
> substituída por **H-om-fin**; (ii) os subconjuntos finitos sem `χ≡⊤` são
> **consistentes (P)** — lema novo; (iii) a colagem padrão-finita fecha a parte
> **proposicional** do gap (P, condicional); (iv) o restante é puramente
> Der/ValidDer — H-om-fin — e trava na escolha simultânea de falsificadores com
> evitação de `D`, onde a coleção M-finita é indispensável (§4.1); (v) H-χ,
> sob a reconstrução do §2, **é (∗′)** — não é hipótese independente.

### 5.2 Para N.2/N.3 (dicotomia)

- **N.2/N.3 segue ABERTA (C).** (C1′) não se decide por esta rota. Nada aqui muda
  o veredito de `c-coord-n2-n3-k1-k3.md` e `c-coord-q-reach.md`: (Q-aut) continua
  sendo o único travamento *da rota H1* — e R-α é a rota viva *fora* de H1.
- **Mesmo que R-α fechasse**, a dicotomia **não** fecharia por inteiro (P, N2 §4):
  N2.3′ realiza o chifre (β) e bloqueia a rota "ZFC decide pelo global (α)
  efetivo" — mas o lado (β)-global ("ZFC prova que todo modelo omite") segue não
  excluído, e nada sobre o global sobre `T_S` completo é provado. R-α é uma
  realização de chifre, não uma decisão da dicotomia.
- **R-α e (Q-aut) são independentes no estado atual (C).** (Q-aut) é sobre
  falsificabilidade de `(α)_i` em índice novo (fato sobre o código `α`,
  Ambiguidade 11); R-α é sobre derivabilidade de `Taut(α̂)` em `M_0` (fato sobre
  `Der` no modelo). Nenhuma implicação entre elas foi exibida em nenhum sentido.
- **A decisão (K1)/(K3) continua sendo de Euzébio.** Adotar (K1) é adotar
  (Q-aut) = NÃO (K-equiv exato) e mata a rota H1 na premissa; R-α sobrevive a
  essa decisão — é uma rota para (C1′) que não passa por (Q-aut) nem pela
  extração. É, no momento, a rota viva mais direta para o chifre (β).

### 5.3 Correções ao dossiê registradas por esta auditoria (P)

1. N3 §2.4: a pergunta "omitível em todo `M`" é substituída por H-om-fin.
2. N3 §6: os "dois itens localizados" (lift + H-χ) colapsam em um (H-om-fin),
   sob a reconstrução do §2; o mecanismo (H-separ) já é (P) e fica fora do gap.
3. N3 §7.6-2 (Level-2): como enunciado, inviável — ver §5.4.
4. N2 §2.4: a separação de tamanhos é argumento de plausibilidade para H-om-fin,
   não prova; seu estatuto é registrado como tal.

### 5.4 Level-2 corrigido (P)

O plano de N3 §7.6-2 — "encoder SAT de (S2)(S3)(S4) instanciados + canto, buscar
modelo para cada F pequeno" — **não pode, nem em princípio, retornar um modelo
de `F` contendo (S2)(S3)(S4)**: nenhum `α` padrão existe
(`c-coord-alfa-concreto.md`, (P): disjunção disjunta finita de fórmulas
falsificáveis não é tautologia; em todo modelo de `S`, `m` é não-padrão). Um
buscador SAT, que trabalha com atribuições finitas, retornaria UNSAT para todo
`F` com (S2)(S3)(S4) — **pela razão errada** (a obstrução do `α` padrão), sem
nada dizer sobre o canto `χ`. A correção: Level-2 só pode testar o **mecanismo**
(separação/gluing proposicional — já (P) pelo lema condicional do §3.4); para
H-om-fin, o teste finito informativo teria de relativizar (S3) — tratando `α`
como parâmetro estipulado, não derivado — e mesmo assim seria evidência, não
prova. O plano deve ser reescrito nesses termos antes de executado.

---

## 6. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-R1 | "A reconstrução de χ é inventada — N3 não define χ assim." | Admitido como reconstrução (P, §2): N3 não define χ. Mas é a **única** leitura que torna H-χ não-trivial e o documento coerente: com χ novo, H-χ é trivial e N3 é vácuo; com χ definido via ValidDer, H-χ = (∗′). O dilema é o conteúdo da auditoria — e qualquer leitura alternativa cai num dos dois ramos. |
| H-R2 | "O lema F-sem-canto é trivial — interpretar constantes como 0 sempre funciona." | É trivial **depois** de fixada a reconstrução (P, §3.2) — e é justamente por isso que N3 deveria tê-lo registrado: ele mostra que a lacuna tem um único tipo de subconjunto problemático. Trivialidade não é irrelevância: ela localiza o gap. |
| H-R3 | "H-om-fin ⟺ (∗′) é só compacidade — a auditoria não acrescentou nada." | Acrescentou (P): (a) a correção da pergunta de §2.4; (b) o lema F-sem-canto; (c) o fechamento condicional da parte proposicional pela colagem padrão-finita; (d) o ponto exato onde a coleção M-finita é indispensável (§4.1); (e) o colapso H-χ = (∗′). A equivalência por compacidade é o pano de fundo, não o conteúdo. |
| H-R4 | "A rota do submodelo pode funcionar — a evitação de D pode ser sempre possível." | Pode (C, §4.1): a questão de evitação está aberta nos dois sentidos — sem argumento e sem obstrução. O que a auditoria prova é **onde** ela trava (escolha simultânea com evitação), não que ela falha. Se alguém exibir a escolha, (∗′_fin) fecha. |
| H-R5 | "K.2 não bloqueia a construção externa — então a coleção não é indispensável." | K.2 bloqueia a versão **interna** (P, §4.1); a externa fica aberta como questão de evitação. "Indispensável" aqui significa: sem alguma forma de escolha simultânea de falsificadores (interna ou externa), a rota não anda — e a forma interna está provadamente fora. A forma externa é o (C) restante. |
| H-R6 | "Se R-α é independente de tudo, por que auditar — não é só outro (C)?" | Porque o mapa estava errado (P): N3 §2.4 perguntava demais, §6 contava dois itens onde há um, §7.6-2 planejava um teste inviável. Um (C) com o obstáculo localizado vale mais que um (C) com o mapa errado — é o que permite o próximo passo (§7). |
| H-R7 | "A separação de tamanhos pode bastar — 2^{at(α̂)} > \|t̄\|^d fecha H-om-fin." | Não (P, §3.5): a contagem vale para os termos de um `F` dado, mas H-om-fin pede um **modelo** de `F`, e a contagem não o exibe. Contagem remove obstrução de tamanho; existência de modelo é outra questão. |

---

## 7. Próximos passos e registro no dossiê

**Próximos passos (ordem sugerida, nada decidido):**

1. **(∗′_fin) — o próximo passo de R-α:** atacar a versão finita diretamente.
   Duas sub-rotas: (a) a questão de evitação do §4.1 — exibir a escolha dos
   `y_i` com fecho PV evitando `D`, ou uma obstrução a ela; (b) buscar uma
   obstrução finita — um `A ⊆ T_PV` finito com `A + (S2)(S3)(S4) ⊢ σ`, o que
   refutaria (∗′). Nenhuma das duas tem rota visível hoje.
2. **R-β** — a outra rota viva para (C1′): compressão `P→EF` e montagem
   particular; inalterada (C).
3. **(D-loc)** — a forma local de (C-coord), restrita aos nomes de um `T_f`
   dado; aberta; para o `T_f` de (Q-W) vale vacuamente.
4. **Ambiguidade 9** — convenção operativa de `[τ_N]` vs. leitura literal de
   H1 §1.1; os veredictos que a usam (Q-compactness, no-G, Thm 2.1 refutado)
   herdam-na.
5. **Ambiguidade 11** — os valores de `D(α,i)` para `i` novo; (Q-aut) é a
   pergunta sobre eles.
6. **Decisão (K1)/(K3)** — de Euzébio, não um teorema; adotar (K1) é adotar
   (Q-aut) = NÃO.

**Registro no dossiê (após aprovação de Euzébio; nada no GitHub até lá):**

- DD16 atualizada: R-α auditado — lacuna de N3 §2.4 relocalizada como H-om-fin;
  lema F-sem-canto (P); parte proposicional fechada por colagem padrão-finita
  (P, condicional); H-χ = (∗′) sob reconstrução; Level-2 corrigido; N.2/N.3
  inalterada (C).
- Correções: N3 §2.4 (pergunta), N3 §6 (dois itens → um), N3 §7.6-2 (Level-2),
  N2 §2.4 (separação de tamanhos como plausibilidade).
- Novo documento: `krajicek_ddp/c-coord-r-alfa.md` (este); INDICE v6.73 → v6.74;
  adendo §22 no relatório consolidado.

---

## 8. Fontes

`N2_residuals_RA_RB.md` v5 (§§0–2, 4–7 — (∗′); quatro formas; N2.3′; K.2);
`N3_construction_compactness_chi_top.md` (§§1–3, 5–7 — `T_S^χ`; lacuna §2.4;
H-separ (P); lema de constantes; regressão §7.4);
`N3_rodada2_referee.md` (A1–A5; proibição mantida);
`H1_colecao_refutacao.md` §§1.1–1.3, 2.2, 3.3, §4 (semente; no-G;
Q-compactness; Thm 2.1/Cor. 2.2; Prop. 3.1);
`c-coord-rota-e.md` §8.3 (lema do fecho padrão-finito; Ambiguidade 7);
`c-coord-q-compactness.md` §§2–5 (Q-equiv; W-não-vazio; Thm 2.1-corrigido; (J));
`c-coord-q-w.md` §4 (`T_f` de `N_s`; Q-compactness provada; Ambiguidade 9);
`c-coord-q-aut.md` §§2–5 (Cor. 2.2 quebrado; (Q-aut); Ambiguidade 10);
`c-coord-fixar-d.md` (D como projeção de lista; Ambiguidade 11);
`c-coord-q-reach.md` ((Q-reach) SIM; K-equiv exato);
`c-coord-extracao-reformulada.md` §§4–5 (E*-S impossível; (A) bloqueada);
`c-coord-alfa-concreto.md` (α genérico; nenhum α padrão);
[K19] arXiv:2506.20221; [Kra98] §4, Claims 1–2; Kra95 §9.4.
