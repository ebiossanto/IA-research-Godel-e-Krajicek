# (Q-aut) por construção de modelos — nenhum dos dois modelos construído; os dois travam em pontos precisos

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "continue o desenvolvimento em segundo plano", trabalhar (Q-aut) por construção de modelos.
**Documentos anteriores:** `c-coord-fixar-d.md` (§§1–3 — D fixado, Ambiguidade 11, a independência plena como trabalho aberto);
`c-coord-q-aut.md` (§5 — (Q-aut), Ambiguidade 10); `c-coord-q-reach.md` (§§2–4 — (Q-reach) SIM, K-equiv exato).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Regras da casa respeitadas: taxonomia A/P/C em todo enunciado, referee hostil (§6), nenhum resultado retraído usado, nenhuma afirmação sobre Lean.

---

## 0. Vereditos em uma tabela

| Item | Veredito |
|---|---|
| Modelo SIM ((Q-aut) SIM) | **NÃO CONSTRUÍDO (C)** — trava no levantamento do código (§2.3) |
| Modelo NÃO ((Q-aut) NÃO) | **NÃO CONSTRUÍDO (C)** — trava no controle uniforme (§3.2) |
| Realização de tipos para SIM | **IMPOSSÍVEL (P)** — o tipo não é finitamente satisfatível em `M_0` (§2.1) |
| Compactness com predicado do modelo-base | **CIRCULAR (P)** — satisfatibilidade finita = o mesmo problema (§2.2) |
| Computação CRT na extensão | **PROVADA (P)** — existe código em `M[G]` com o comportamento prescrito (§2.3) |
| Rota vacua para NÃO | **FECHADA (P)** — o Teorema G0 garante índices novos abaixo de `m` (§3.1) |
| Rota viva para NÃO | **Falsificadores periódicos (C)** — esquema enunciado, construção aberta (§3.3) |
| (Q-aut), N.2/N.3 | **(C), inalteradas** — a decisão (K1)/(K3) continua de Euzébio (§5) |

---

## 1. O que se tentou

(Q-aut) pergunta se existe índice novo `i < m` em `M[G]`, `i ∉ M_0`, com
`(α)_i` sem falsificador em `M_0`. Com `D` fixado como projeção de lista
`(α)_i` (`c-coord-fixar-d.md` §1) e a não-decisão pelos axiomas provada
(§3.1), a independência plena exigiria dois modelos: um com (Q-aut) SIM
e um com NÃO. A construção informaria a decisão (K1)/(K3), não a
dispensaria. Tentaram-se, para cada lado: realização de tipos sobre
`M_0`, compactness (com predicado do modelo-base), construção direta do
código via liberdade da codificação β (CRT), overspill e subestrutura.

**Hipótese de codificação usada no §2.3 (C, a verificar).** A computação
CRT abaixo assume a forma β padrão da projeção: `(x)_i = rem(c, d_i)`
com `d_i = 1 + (i+1)b`, `b` o parâmetro β do código, e os `d_i`
dois a dois coprimos para `i < m` (o que vale quando `b` é múltiplo de
todos os números `< m` — a condição padrão da construção β). [K19] §4
passo (3) só nomeia `(y)_i` como "a i-ésima string na lista"; a forma β
não está fixada no dossiê. O §4 registra o que falta para fixá-la.

---

## 2. Modelo SIM — o que funciona e onde trava

### 2.1 Realização de tipos: impossível (P)

> **Teorema (tipo não realizável, (P)).** O tipo sobre `M_0`
> `{x < m} ∪ {x ≠ a : a ∈ M_0} ∪ {∀y ¬Fals(y, (α)_x)}` não é
> finitamente satisfatível em `M_0` — logo nenhuma extensão elementar
> de `M_0` realiza uma entrada tautológica.

*Prova.* Um subconjunto finito contém `∀y ¬Fals(y, (α)_x)` mais
`x < m` e `x ≠ a_1, …, a_k`. Satisfazê-lo em `M_0` exigiria
`b ∈ M_0` com `b < m` e `∀y ∈ M_0 ¬Fals(y, (α)_b)` — mas (S4),
interna a `M_0`, dá um falsificador em `M_0` para todo `b < m`.
Contradição. ∎

Isto é o conteúdo exato do obstáculo: a entrada tautológica **não é
realizada em `M_0` em nenhum índice** — ela só pode aparecer num índice
que não está em `M_0`, e a propriedade "sem falsificador em `M_0`" não
é expressável como tipo sobre `M_0` (o quantificador `∀y` mudaria de
alcance na extensão). Nenhuma extensão elementar resolve SIM.

### 2.2 Compactness com predicado do modelo-base: circular (P)

A versão com um predicado `U` para o modelo-base (teoria com `U`
subestrutura, `U ⊨ T_S`, `c < m`, `¬U(c)`,
`∀y (U(y) → ¬Fals(y, (α)_c))`) tem satisfatibilidade finita igual ao
mesmo problema: exibir um fragmento finito satisfeito exige exibir um
par `(B, U)` com o código já controlado no índice novo — que é o que se
quer construir. É a mesma circularidade localizada na auditoria de R-α
(`c-coord-r-alfa.md` §3): a compactness não reduz a dificuldade.

### 2.3 Computação CRT na extensão: provada (P) — e o travamento

> **Lema (código com valor prescrito na extensão, (P)).** Sob a hipótese
> de codificação do §1, dados `M ⊨ T_S` e `M[G]` com índice novo
> `j < m`, existe `c' ∈ M[G]` com `(c')_i = (α)_i` para todo `i < m`,
> `i ≠ j`, e `(c')_j = ⊤`.

*Prova.* Seja `(c, b)` o código `α`, `d_i = 1 + (i+1)b`,
`P = ∏_{i<m, i≠j} d_i` (produto PV-definível em `M[G]` a partir de
`m, j`). Para `c' = c + s·P`: se `i ≠ j`, `d_i | P`, logo
`c' ≡ c (mod d_i)` e `(c')_i = (α)_i`. Como `gcd(P, d_j) = 1`
(coprimalidade dos módulos), `c + s·P` percorre todos os resíduos
`mod d_j` quando `s` varia; escolha `s` com `c' ≡ t (mod d_j)`,
`t = code(⊤)` (e `t < d_j`, pois `d_j ≥ 1 + b` e `t` é padrão).
Então `(c')_j = ⊤`. ∎

> **Travamento — o levantamento do código (C).** O código `c'` vive em
> `M[G]`, não em `M_0`. Para fechar SIM falta um modelo-base `A ∋ c'`
> com `j ∉ A` e `A ⊨ T_S` (com `α := c'`). A subestrutura de `M[G]`
> gerada por `M_0 ∪ {c'}` não serve como está: (S4) em `A` exigiria
> falsificadores para as entradas nos índices novos de `A` — e os
> índices novos de `A` (termos PV em `c'` abaixo de `m`) têm entradas
> descontroladas, `(c')_i = (α)_i`, que podem ser tautológicas. O gap
> exato é o **code-lifting**: trazer o código da extensão para o
> modelo-base preservando `T_S` e a novidade de `j`.

---

## 3. Modelo NÃO — onde trava

### 3.1 A rota vacua está fechada (P)

(Q-aut) não é vacuamente NÃO: o Teorema G0
(`c-coord-n2-n3-k1-k3.md`) garante um `G` universal com `s(ν_G)`
necessariamente um índice **novo** abaixo de `m` — logo índices novos
abaixo de `m` existem em algum `M[G]`. O modelo NÃO precisa controlar o
código neles, não contar com a ausência deles.

### 3.2 Nenhum esquema uniforme PV controla os índices novos (P)

> **Teorema (sem controle uniforme, (P)).** Nenhuma prescrição
> PV-definível pode fixar os valores de `(α)_i` exatamente nos índices
> novos, deixando os antigos como estão.

*Prova.* Prescrever valores "nos índices novos" exige distinguir
velho de novo — impossível por fórmula limitada
(`c-coord-fixar-d.md` §2.3: "`x ∈ M_0`" não é definível em `M[G]`).
Logo todo esquema uniforme que vale nos novos vale também nos velhos,
onde (S2)/(S3)/(S4) já fixam as entradas: repetição de valores antigos
viola (S2) (disjunção — dois disjuntos iguais satisfatíveis seriam
simultaneamente verdadeiros), e prescrição `⊥` exige o corte. ∎

> **Overspill falha (P).** As aproximações finitas (CRT) controlam só
> standard-finitamente muitos índices; o overspill dá um limite
> não-padrão `n*` sem garantia de `n* ≥ m` — não cobre todos os
> `i < m`.

### 3.3 Rota viva — falsificadores periódicos (C, construção aberta)

O esquema que escapa ao Teorema §3.2 não prescreve **valores** nos
índices novos, e sim **falsificadores**: tome `k` padrão e

> `(α)_i = φ_i ∧ ψ_{i mod k}`, com `ψ_j := ⋁_{i≡j (mod k)} φ_i`
> falsificável por `y_j ∈ M_0`.

- (S2): `(α)_i ∧ (α)_{i'} = φ_i ∧ φ_{i'} ∧ …` — insatisfatível se os
  `φ_i` são dois a dois disjuntos. ✓
- (S3): `φ_i → ψ_{i mod k}` é tautológico por construção (`φ_i` implica
  a disjunção que o contém), logo `⋁_i (α)_i ≡ ⋁_i φ_i` — tautologia se
  `⋁ φ_i` o for. ✓
- (S4): `y_{i mod k}` falsifica `ψ_{i mod k}`, logo falsifica
  `(α)_i` — e `y_j ∈ M_0` para **todo** `i`, novo ou antigo. ✓
- `ψ_j` é falsificável se algum `φ_{i'}` com `i' ≢ j (mod k)` for
  satisfatível: um satisfator de `φ_{i'}` falsifica todos os `φ_i`
  com `i ≡ j`, por disjunção.

Falta construir `α` assim — exige cada `φ_i` satisfatível (ou, por
classe `j`, algum membro satisfatível fora da classe) e a realização
do código via o lema de codificação β (§4). Não feito aqui; é o próximo
passo concreto do lado NÃO.

---

## 4. O lema que falta para os dois — o toolkit da codificação β

As duas construções hingeiam no mesmo toolkit, não estabelecido no
dossiê:

- **(C-β1)** Toda sequência PV-definível limitada de comprimento `m` tem
  código (lema β de `S^1_2`/PV).
- **(C-β2)** Independência dos valores em índices distintos (CRT, módulos
  coprimos) — usada no Lema §2.3.

Ambos são fatos padrão da aritmética limitada, mas o dossiê não os
estabeleceu e [K19] não fixa a codificação. **Próximo passo concreto:**
fixar a codificação lendo a definição de sequência/projeção em Kra95
(§2, codificação β) e Kra19 (§1), e provar (C-β1)/(C-β2) para ela.
Isso desbloqueia a parte de codificação dos dois modelos; o levantamento
(SIM, §2.3) e a construção periódica (NÃO, §3.3) continuam como trabalho
separado. (Q-reach) não ajuda nenhuma das duas: alcançabilidade de
índices não é controle de conteúdo (`c-coord-q-reach.md` §5, H-R4).

---

## 5. Consequências para (Q-aut), (K1)/(K3) e N.2/N.3

- **(Q-aut) segue ABERTA (C).** Nenhum dos dois modelos foi construído;
  os travamentos estão localizados exatamente: levantamento do código
  (SIM) e controle uniforme (NÃO).
- **K-equiv exato inalterado (P).** A decisão (K1)/(K3) continua sendo
  exatamente a decisão sobre (Q-aut) — as construções a informariam,
  não a dispensariam.
- **N.2/N.3 segue ABERTA (C).** Os travamentos independentes continuam
  (Q-aut), (∗′_fin) e R-β.
- **Próximos passos registrados:** fixar a codificação β e provar
  (C-β1)/(C-β2); depois, o levantamento (SIM) e os falsificadores
  periódicos (NÃO); em paralelo, (D-loc) para `N_id` e a consolidação
  do material fechado em artigo.

---

## 6. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-M1 | "O Lema §2.3 já constrói o modelo SIM — basta tomar `A` como o modelo gerado por `M_0 ∪ {c'}`." | Não (P): `A` precisa satisfazer (S4), e os índices novos de `A` têm entradas descontroladas. O lema dá o código na extensão, não o modelo-base — e é exatamente essa a lacuna registrada. |
| H-M2 | "O tipo do §2.1 falha só porque o quantificador `∀y` muda de alcance — basta quantificar sobre `M_0` com um predicado." | É o que o §2.2 tenta (P): com predicado `U`, a satisfatibilidade finita é o mesmo problema — circular, como em R-α. Não há atalho por linguagem. |
| H-M3 | "O Teorema §3.2 prova demais: se nenhum esquema uniforme controla os novos, então (Q-aut) = NÃO é impossível de forçar — e SIM seria o default." | Não (P): o teorema barra prescrição de **valores** por esquema uniforme; o §3.3 escapa prescrevendo **falsificadores** — e SIM também não está forçado, pois o levantamento (§2.3) trava. Os dois lados seguem abertos. |
| H-M4 | "Os falsificadores periódicos violam (S2): `ψ_j` repete `φ_i` em vários disjuntos." | Não (P): `ψ_j` não é um disjunto — é um **fator** dentro de cada `(α)_i`. A disjunção é entre os `φ_i`, que são dois a dois disjuntos; repetir o fator `ψ_j` não cria dois disjuntos verdadeiros. |
| H-M5 | "Se (C-β1)/(C-β2) são fatos padrão, por que não usá-los como provados?" | Porque o dossiê não fixou a codificação a que se aplicam (P): [K19] nomeia `(y)_i` sem definir a codificação, e a forma β é uma hipótese a verificar contra Kra95/Kra19. Usá-los sem a verificação seria afirmar sobre a fonte o que não foi lido. |
| H-M6 | "Este documento não decidiu nada — devolve a pergunta." | Localizou exatamente onde cada construção trava (P): tipo irrealizável, compactness circular, CRT na extensão com levantamento em aberto (SIM); sem controle uniforme, overspill curto, esquema periódico em aberto (NÃO). "Dois travamentos precisos e um toolkit em falta" é o conteúdo — e é o que torna o próximo passo (fixar a codificação β) um passo, não um desejo. |

---

## 7. Fontes

`c-coord-fixar-d.md` §§1–3 (D fixado, Ambiguidade 11, não-decisão,
indefinibilidade do modelo-base §2.3, independência plena como trabalho
aberto §3.2); `c-coord-q-aut.md` §§1, 5 ((Q-aut), Ambiguidade 10);
`c-coord-q-reach.md` §§2–4 (nome-identidade, K-equiv exato, H-R4);
`c-coord-n2-n3-k1-k3.md` (Teorema G0, K-equiv); `c-coord-r-alfa.md` §3
(circularidade da compactness); [K19] arXiv:2506.20221 §4 passo (3)
(projeção `(y)_i`); [Kra98] §4, Thm 4.1 (extensão `M[G]`); Kra95 §4.2,
Kra19 §1.1 (atribuição total).
