# (∗′_fin) — a versão finita de R-α

Data: 10/12/2026. Estado: ABERTA (C).

## 1. Enunciado

Dado `M ⊨ T_S` com testemunha `e₀` de `ValidDer(e₀, Taut(α))`, existe uma escolha
de falsificadores `y_i` (um por `i < m`) cujo fecho PV evita
`D = {e : ValidDer(e, Taut(α))}`?

Isto é, com `X = {α, π, m} ∪ {y_i : i < m}`, o fecho PV de `X` satisfaz
`T_PV + (S1)–(S4)` e evita `D` se e somente se vale
`∀x ¬ValidDer(x, Taut(α))` — a condição (b) de (∗′).

## 2. Veredito: ABERTA (C)

A rota do submodelo de R-α só fecha se essa escolha existe. Não há argumento
visível nem obstrução visível:

- Cada `y_i` interage com os demais via termos PV, que podem cair em `D`.
- K.2 bloqueia só a coleção interna, não a externa. A versão externa da
  coleção fica como questão de evitação aberta, sem argumento nem obstrução
  visíveis.

A separação de tamanhos de N2 §2.4 dá plausibilidade, não prova.

## 3. O que isso significa

- **R-α** segue aberto exatamente nesse ponto de evitação.
- **N.2/N.3** segue ABERTA (C), com (Q-aut) e (∗′_fin) como travamentos
  independentes.
- Próximos passos: R-β; (D-loc); Ambiguidades 9 e 11; a decisão (K1)/(K3),
  de Euzébio.

## Classificação epistêmica

- (A) Fonte: N2 §2.4 (separação de tamanhos); N3 §2.4 (a lacuna);
  `c-coord-r-alfa.md` §4.1 (a questão de evitação).
- (P) O enunciado de (∗′_fin) como formulado acima; a equivalência entre
  evitar `D` e valer `∀x ¬ValidDer(x, Taut(α))` no fecho PV.
- (C) A existência da escolha de falsificadores; qualquer obstrução finita.
