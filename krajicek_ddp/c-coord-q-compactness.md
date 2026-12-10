# Q-compactness — enunciado, equivalência com no-G, casos concretos e veredito

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "faça a Q-compactness".
**Documentos anteriores:** `c-coord-dicotomia-rota-d.md` (§§2–3, 6);
`c-coord-abertos.md` (§§3.5, 4.5); `c-coord-q-alfa-k.md` (§§3–5, lemas FA/M/W);
`c-coord-disparo-phi.md` (§2); `H1_colecao_refutacao.md` (§§1.3, 2.1–2.2, 3.3, 4),
lido na íntegra em clone de leitura (`/tmp/gk-qcomp`, INDICE v6.65).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura.

---

## 0. Vereditos em uma tabela

| Item | Veredito |
|---|---|
| Q-compactness (standard-finita) | **ABERTA (C)** — não decidida; reenquadrada (P) |
| (Q-std) ⟺ Thm 1.1 (no-G) | **PROVADO (P)** — Teorema Q-equiv, §2 |
| Correção de D-3 | **(C-coord) ⟹ Q-compactness (P)** — a independência afirmada em D-3 vale só para a extração |
| Ultrapoderes de N como modelos de T_S | **EXCLUÍDOS (P)** — nenhum ultrapoder de N satisfaz T_S (§3) |
| Refutação barata via nome padrão | **IMPOSSÍVEL (P)** — Teorema W-não-vazio, §4 |
| Thm 2.1 de H1 (ponte para (C1′)) | **PROVA COM LACUNA (P)** — gap de compatibilidade; versão corrigida em §5 |
| Cor 2.2 (autologia em índice novo) | **NÃO SE OBTÉM de T_f refutante pela rota de H1 (P)** — fica como questão independente (Q-aut) |
| Dicotomia N.2/N.3 | **(C), inalterada** |
| (A) vs. (B) de H1 §3.3 | **Reenquadradas (§6)** — (A) precisa de no-G + (Q-aut) + extração; (B) ⟺ ¬no-G |

---

## 1. Q-compactness precisada

Trabalha-se em `M_0 ⊨ T_S` (`T_PV` + (S1)–(S4)), com `m` não-padrão,
`φ(r) = ⋀_{i<m} ¬(r_i : P ⊢ α_i)` sem prova em `M_0` (item (1), (A)),
e a semente de H1 §1.1:

> **𝒯 := {¬φ} ∪ { δ_N → τ_N : N ∈ Names } ∪ { C : C ≡ 1 em M_0 }.**

> **Questão Q-compactness (H1 §1.3, (C)).** Existe `T_f ⊆ 𝒯`
> **finito** com refutação EF **interna** em `M_0`? Alternativa: toda
> parte finita de `𝒯` é EF-consistente em `M_0` e ainda assim nenhuma
> `G` universal existe — falha genuína de compactude dentro de `M_0`.

**O que é "refutação interna" (P, H1 §§1.3, 2.2).** Uma derivação EF
de `⊥` a partir das premissas de `T_f`, codificada como elemento de
`M_0` (comprimento possivelmente não-padrão). Pelo teorema da dedução
para EF (usado no próprio H1 §2.2), equivale a
`M_0 ⊨ EF ⊢ ¬⋀T_f`, i.e., `[⋀T_f] = 0` em `B(p)`.

**Ambiguidade 8 (P, registrada).** "Finito" em Q-compactness tem duas
leituras: **(Q-std)** `T_f` padrão-finito (externamente finito);
**(Q-int)** `T_f` M-finito (elemento de `M_0`, possivelmente com
não-padrão-muitos elementos). **Fixa-se (Q-std) como a leitura
operativa:** a extração de H1 §3.3 precisa de uma refutação
`P`-bounded (`≤ poly(|α|)`), i.e., de um objeto padrão-finito; uma
refutação M-finita não alimenta o estudante. (Q-int) fica como questão
separada, mais fraca, e não é tratada aqui.

**Papel na reductio e em (C1′) (P, H1 §§2.2, 3.3; rota-d §§2–3).**
O Thm 2.1 (condicional) diz: se `T_f` refutante existe e todos os
`N_j` são cobertos, então `EF ⊢ φ` em `M_0` — contradizendo (1).
O Cor. 2.2 extrairia daí uma autologia em índice novo, e a Prop. 3.1
reduz o fecho da reductio a **(A)** Q-compactness afirmativa +
extração, **ou (B)** aceitar a alternativa. Decidir (C1′) passa por
essa cadeia — e a cadeia tem mais elos do que H1 registra (§5).

---

## 2. Teorema Q-equiv: Q-compactness ⟺ no-G (P)

> **Teorema Q-equiv (P).** Q-compactness (Q-std) vale em `M_0` se e
> somente se vale o Thm 1.1 (no-G) em `M_0` — i.e., nenhuma `G`
> universal realiza `𝒯`.

*Prova.* (⟹) Suponha `T_f` padrão-finito com refutação interna.
Então `M_0 ⊨ EF ⊢ ¬⋀T_f`, logo `[⋀T_f] = 0` em `B(p)`. Se `G`
universal realizasse `𝒯`, `G` conteria cada `[c]`, `c ∈ T_f`, e,
sendo filtro, `[⋀T_f] ∈ G` — contradizendo `0 ∉ G`. Logo nenhum
tal `G` existe.
(⟸) Suponha o no-G. Considere o filtro `F` em `B(p)` gerado por `𝒯`
(meets padrão-finitos). Se `F` fosse próprio, o teorema do ideal
primo booleano (A, teoria de conjuntos padrão) o estenderia a um
ultrafiltro `G ⊇ 𝒯`. Tal `G` é automaticamente fechado sob
EF-provabilidade (`[C] ≤ [D]` em `B(p)` quando `EF ⊢ C→D` em `M_0`,
logo o fecho para cima dá o fecho), contém todas as constantes-1
(`[C] = 1`), tem `ν_G(¬φ) = 1` e `ν_G(δ_N → τ_N) = 1` para todo `N`
— contradizendo o no-G. Logo `F` é impróprio: algum meet
padrão-finito é `0`, i.e., algum `T_f` padrão-finito tem
`[⋀T_f] = 0`, i.e., refutação interna. ∎

**Corolário — correção de D-3 (P).** Sob (C-coord) como hipótese,
D-1 dá o no-G, logo **Q-compactness vale**. A afirmação de
`c-coord-dicotomia-rota-d.md` §3 (D-3) de que Q-compactness "não
segue de (C-coord)" está **errada**; o que permanece independente de
(C-coord) é só a extração (ii) — e o reparo do Thm 2.1 (§5). O
registro de D-3 deve ser corrigido no dossiê (a implicação isola o
gargalo do mesmo jeito, mas o isolamento muda: sob rota D, o que
falta para (C1′) é a autologia + extração, não Q-compactness).

**Corolário (P).** Decidir Q-compactness **é** decidir o no-G, com a
mesma dificuldade. Em particular, a lacuna do passo (2) (§3.5 de
abertos) é também a lacuna de Q-compactness: nenhum dos dois está
provado, e nenhum pode ser provado sem o outro.

---

## 3. Caso concreto 1: ultrapoderes de N não modelam T_S (P)

H1 §4 sugere decidir Q-compactness num caso concreto: "modelos de
`PV` não-padrões contáveis — ultrapoderes de `N`?". A parte
"ultrapoderes" fecha negativamente.

> **Lema da colagem (P).** Uma disjunção disjunta finita de fórmulas
> falsificáveis não é tautologia.

*Prova.* Colem-se falsificadores de cada disjuncto: são compatíveis
por disjunção de variáveis ((S2)), e a colagem falsifica todos os
disjunctos, logo a disjunção. É o mesmo argumento do Lema (átomo
fora) de `c-coord-disparo-phi.md` §2, generalizado. ∎

> **Teorema (P).** Nenhum ultrapoder `N^U/U` (`U` não-principal)
> satisfaz `T_S`.

*Prova.* Suponha `M = N^U/U ⊨ T_S`, com `α = [α^n]`, `m = [m_n]`.
(S1)–(S4) e `π : P ⊢ α` são sentenças de primeira ordem em
`L_PV + {π, α}`; por Łoś, valem para `U`-quase todo `n` sobre
`(α^n, m_n, π^n)`: `α^n` é disjunção disjunta de `m_n` fórmulas,
cada uma falsificável ((S4)), e `α^n` é tautologia (por (S3) +
solidez de `P`). Mas `m_n` é padrão, logo o Lema da colagem diz
que `α^n` não é tautologia — contradição. ∎

**Consequências (P).** (i) O caso concreto "ultrapoder" de H1 §4
está fechado negativamente — não há modelo de `T_S` para testar
ali. (ii) Isto é coerente com a exclusão de ultrapoderes em N3
(I1 A.7/B.2, (A)). (iii) A parte "contável" da sugestão sobrevive:
modelos contáveis de `T_S` existem por Löwenheim–Skolem, dada a
consistência de `S` sob (ST) ([K19] passo (2), (A)) — mas não são
ultrapoderes. A cirurgia de `c-coord-q-alfa-k.md` vive nesses
modelos contáveis.

---

## 4. Caso concreto 2: nomes padrão — Teorema W-não-vazio (P)

Seja `N = ⟨C_1,…,C_ℓ⟩` um nome **padrão** (ℓ padrão, circuitos
padrão, `R(N) ⊆ m` — `c-coord-abertos.md` §2.1). Seja `R = sup(N)`
(padrão-finito), `f(v) = code(N,v)` para `v` atribuição a `R`
(codificada em `M_0`), e `S_N` a imagem de `f`. Como ℓ é padrão,
`2^ℓ < m` (m não-padrão), logo `S_N ⊆ [0,m)`, `S_N ≠ ∅`,
padrão-finito. `W_N` é o conjunto dos índices testemunhados:
`i ∈ W_N` sse existe `q ∈ M_0` com `code(N,q) = i` e
`Fals(q, (α)_i) = 1`.

> **Teorema W-não-vazio (P).** Para todo nome padrão `N` (com
> `2^ℓ < m`), `W_N ≠ ∅`.

*Prova.* Suponha `W_N = ∅`. Para cada `i ∈ S_N`, tome um
falsificador `y_i ∈ M_0` de `α_i` ((S4)). Para cada `i`, seja `S_i`
o subcubo dos padrões `v` em `R` que concordam com `y_i` nos
espelhos de `at(α_i)` (os demais átomos de `R` — espelhos fora de
`at(α_i)` e átomos-`r` — livres). **Afirmação:** `f(v) ≠ i` para
todo `v ∈ S_i`. De fato, dado `v ∈ S_i`, estenda `y_i` a `q ∈ M_0`
com `q(a_s) = y_i(s)` para `s ∈ at(α_i)` e `q = v` no resto de `R`
(construção p-tempo); então `q` falsifica `(α)_i` (concorda com
`y_i` em seus átomos) e `code(N,q) = f(v)`; se `f(v) = i`, `q`
testemunha `i ∈ W_N` — contradição. Agora
`⋂_{i∈S_N} S_i`: as partes fixas estão em conjuntos disjuntos de
átomos ((S2): os `at(α_i)` são dois a dois disjuntos, logo seus
espelhos também), portanto são compatíveis; `S_N` é padrão-finito,
logo a interseção é um subcubo não-vazio (colagem padrão-finita,
em `M_0`). Tome `v` nele. `f(v) ∈ S_N` (`v` codificado em `M_0`),
mas `v ∈ S_i` para todo `i`, logo `f(v) ≠ i` para todo `i ∈ S_N`.
Contradição. ∎

**Corolário (P).** Nenhum nome padrão dá refutação **barata**:
para `N` padrão, `[τ_N] = 1` (pois `W_N ≠ ∅`) e `[δ_N] = 1`
(todos os códigos `< m`), logo `[δ_N → τ_N] = 1`. Uma `T_f`
refutante — se existir — precisa de um nome **não-padrão**.

**Observação (P).** O argumento usa só (S2) + (S4) + padronidade
de `N` — não usa (S3). E é exato no sentido seguinte: a cirurgia
de (Q-α_k) bloqueia **um** código (`W_N = {1}`); o teorema diz que
bloquear **todos** é impossível para nomes padrão. A extensão a
nomes não-padrão exigiria colagem M-finita (coleção) — o obstáculo
conhecido do Teorema K — e fica aberta (C).

---

## 5. A lacuna do Thm 2.1 de H1 (P) e a versão corrigida

> **Lacuna (P, por inspeção de H1 §2.2 contra §2.1).** A prova do
> Thm 2.1 usa, para `x` arbitrário, falsificadores `y_j` de
> `(α)_{code(N_j,x)}` e forma "a extensão de `x` por essa união".
> Isso supõe que `x` e os `y_j` sejam compatíveis nos overlaps —
> i.e., que `Φ_{N_j,code(N_j,x)}` seja satisfazível. Essa é
> exatamente a obstrução de B-std (`c-coord-abertos.md` §2.3),
> **não** fornecida pela definição de "coberto" (§2.1), que dá
> falsificadores isolados, não conjuntos com `x`. A cobertura de H1
> **não** implica o que a prova usa.

**Condição (J) (P, a hipótese exata).** Existe `x*` (atribuição aos
átomos dos `N_j` e espelhos, codificada em `M_0`) tal que, para todo
`j`, `[τ_{N_j}] = 1` ou `code(N_j,x*) ≥ m`. Note-se que (J) é
implicada por "`W_{N_j} ≠ ∅` para todo `j`" (pois
`[τ_{N_j}] = 1 ⟺ W_{N_j} ≠ ∅`), e **não** é implicada por
"cobertura": cobertura ⇏ (J) ⇏ B-std — (J) está estritamente entre
as duas.

> **Teorema 2.1-corrigido (P).** Se `T_f` padrão-finito tem
> refutação EF interna, com condições `δ_{N_j} → τ_{N_j}`
> (`j ≤ k`), e vale (J), então `EF ⊢ φ` em `M_0` — contradizendo
> o item (1).

*Prova.* Como em H1 §2.2, a refutação dá uma derivação EF real de
`Φ := φ ∨ ⋁_j ¬(δ_{N_j} → τ_{N_j})`. Substituindo `x*`: cada
disjuncto `¬(δ_{N_j} → τ_{N_j})` avalia `0` sob `x*` (se
`[τ_{N_j}] = 1`, então `δ → τ ≡ 1` qualquer que seja `δ`; se
`code ≥ m`, `δ` avalia `0`). A derivação substituída é uma
derivação EF de `φ(p↾r) ∨ ⊥`, com `p↾r` livre — logo `EF ⊢ φ`.
(EF é fechado por substituição; a substituição é parcial e fixa,
`k` finito.) ∎

**Corolário (P).** Toda `T_f` refutante viola (J) — em particular,
contém algum `N_j` com `W_{N_j} = ∅` (e, pelo §4, não-padrão).
Isto é o conteúdo correto do "candidato não-coberto" de H1 §2.2.

**Cor 2.2 — status (P).** A derivação da autologia em índice novo
a partir de `T_f` refutante, como escrita em H1 §2.2, **não se
sustenta**: ela passa pelo Thm 2.1 com lacuna, e um nome com
`W = ∅` (códigos em `M_0`) não dá autologia em índice novo
(`i ∈ M[G] ∖ M_0`). A autologia fica como questão independente:

> **Questão (Q-aut) (C, nova).** Existe `N` e `v` (externa) com
> `i = code(N,v) ∉ M_0`, `i < m` (em `M[G]`), tais que `(α)_i`
> não tem falsificador em `M_0`?

**Ambiguidade 8, segunda parte (P).** H1 §§2.1–2.2 não fixa o
alcance de `v` em "coberto" (atribuições em `M_0`? externas em `V`?)
nem o sentido de "real" em "falsificador real"; e o Cor. 2.2 escreve
`i := code(N_j,v) ∈ M` e, na mesma frase, `(i ∉ M: …)` — os dois
`M` não podem ser o mesmo. A leitura adotada aqui: o primeiro é
`M[G]` (ou erro de notação) e o segundo é `M_0`. O dossiê precisa
desambiguar antes que o Cor. 2.2 seja usado.

---

## 6. Veredito: Q-compactness aberta (C), reenquadrada (P)

**Q-compactness (Q-std) permanece ABERTA (C).** O que este
documento decide é o seu estatuto, não a sua resposta:

1. **Equivalência (P, §2):** (Q-std) ⟺ no-G. Não há caminho para
   Q-compactness que não passe pelo passo (2) do no-G — e vice-versa.
2. **Ultrapoderes mortos (P, §3):** o caso concreto sugerido por H1
   §4 não existe como modelo de `T_S`.
3. **Sem refutação barata padrão (P, §4):** qualquer `T_f`
   refutante usa nome não-padrão com `W = ∅`. A pergunta concreta
   que resta do lado afirmativo é:

> **Questão (Q-W) (C, nova).** Existe um nome `N` (necessariamente
> não-padrão) com `W_N = ∅` e `[δ_N] = 1` (i.e., `S_N ⊆ [0,m)`)?
> Se sim, `T_f = {δ_N → τ_N}` refuta barato e Q-compactness vale.

4. **Ponte quebrada (P, §5):** mesmo com Q-compactness, a rota
   para (C1′) precisa do Thm 2.1 corrigido — e nenhuma `T_f`
   refutante satisfaz (J) (dado (1)) — logo o Cor. 2.2 não se obtém
   de `T_f` refutante por essa rota. A cadeia (A) tem **três**
   gaps, não dois: no-G/Q-compactness, (Q-aut), extração.

**(A) vs. (B) (P).** (B) — só refutações globais, não-padrões —
equivale a ¬no-G, i.e., a ¬Q-compactness (§2). (A) precisa de
no-G **e** (Q-aut) **e** extração sob p-boundedness. Uma
Q-compactness "barata" (via (Q-W)) daria o primeiro item e
**nada** para os outros dois: a refutação barata não produz a
autologia de (Q-aut) nem alimenta o estudante.

**Dicotomia N.2/N.3 (C, inalterada).** Nada aqui decide (C1′).
O que muda é o mapa: a rota H1 para (C1′) não é "Q-compactness +
extração", e sim "no-G + (Q-aut) + extração, com o Thm 2.1
corrigido como ponte" — e o primeiro item é equivalente a
Q-compactness, o segundo é novo e independente, o terceiro segue
aberto.

**Próximos passos concretos (para decisão de Euzébio).**

1. **(Q-W):** atacar a existência de nome não-padrão com
   `W = ∅` e `[δ] = 1` — a rota afirmativa concreta. O obstáculo
   técnico é a colagem M-finita (coleção).
2. **(Q-aut):** atacar a autologia em índice novo
   independentemente de `T_f` — a rota que a extração precisa.
3. **(D-loc):** a forma local de (C-coord) para os nomes de um
   `T_f` dado (`c-coord-dicotomia-rota-d.md` §4) — ortogonal a
   Q-compactness, mas convergente: se um dia `T_f` for exibido,
   (D-loc) é o que o passo (2) precisa.
4. **Correções no dossiê:** D-3 (Q-compactness segue de
   (C-coord)); H1 §2.1–2.2 (ambiguidade 8; Thm 2.1 com (J)).

---

## 7. Referee curto

| Objeção | Resposta |
|---|---|
| "Q-equiv torna Q-compactness trivial — por que H1 não viu?" | Não a torna trivial (P): a equivalência passa pelo teorema do ideal primo **externo** e por Thm 1.1, que é justamente o item não-provado. A equivalência reenquadra, não decide. |
| "O filtro gerado por 𝒯 pode não ser próprio por outra razão?" | A prova é por casos (P): próprio ⟹ ultrafiltro ⟹ ¬no-G; impróprio ⟹ meet padrão-finito `0` ⟹ (Q-std). Não há terceiro caso. |
| "W-não-vazio contradiz a cirurgia de (Q-α_k)?" | Não (P): a cirurgia dá `W_N = {1}` — não-vazio. O teorema proíbe `W_N = ∅`, não `W_N ⊉ S_N^univ`. |
| "A interseção de subcubos é não-vazia em `M_0`?" | Sim para `S_N` padrão-finito (P): as partes fixas são compatíveis por (S2) e a colagem é padrão-finita. Para `S_N` não-padrão, a colagem é M-finita — obstáculo registrado, não assumido. |
| "A lacuna de Thm 2.1 não é só o referee S2, já corrigido?" | Não (P): S2 corrigiu o arranjo `x*` (substituir uma vez, `p↾r` livre). A lacuna aqui é outra: a compatibilidade de `x` com os `y_j` (Φ-satisfatibilidade), que o arranjo `x*` não resolve — é a obstrução de B-std. |
| "Cor 2.2 não segue da T_f barata via (S4)?" | Não (P): (S4) dá falsificadores para `i ∈ M_0`; a autologia é para `i ∉ M_0`. Nenhuma ponte foi exibida. |

---

## 8. Fontes

`H1_colecao_refutacao.md` §§1.1–1.3, 2.1–2.2, 3.1–3.3, 4–5 (lido na
íntegra, clone `/tmp/gk-qcomp`, INDICE v6.65); `c-coord-dicotomia-rota-d.md`
§§2–4, 6 (D-1, D-2, D-3, (D-loc)); `c-coord-abertos.md` §§2.1–2.3, 3.5,
4.5 (redução B-std, no-G, Q-compactness); `c-coord-q-alfa-k.md` §§3–5
(lemas FA/M/W, cirurgia, `W_N = {1}`); `c-coord-disparo-phi.md` §2
(Lema átomo-fora, `S_N^univ`); `c-coord-forcing-contraexemplo.md` §2.2
(redução); [K19] arXiv:2506.20221 (Teorema 3, passo (2); (ST));
[Kra98] §4, Claims 1–2 (poset `B(p)`, ultrafiltro); Kra95 §4.2.
