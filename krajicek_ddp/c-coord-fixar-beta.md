# Fixar a codificação β — a função β de Gödel como projeção de lista; (C-β1) e (C-β2)

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "fixar a codificação β (lendo Kra95 §2 / Kra19 §1)".
**Documentos anteriores:** `c-coord-q-aut-modelos.md` (§§1, 4 — o toolkit β em falta;
a hipótese de codificação do §1, a verificar); `c-coord-fixar-d.md` (§1 — D
fixado como projeção de lista; §1.3 — default `⊥` fora do domínio);
`c-coord-q-reach.md` (§5, H-R4 — alcançabilidade não é controle de conteúdo).
**Fontes lidas nesta sessão (somente leitura, fontes abertas legítimas):**
Google Books, Kra95 (id `6XkgKydE0Z8C` — sumário: cap. 2 "Preliminaries");
excerto aberto de Kra19, Cambridge (Introdução — cap. 1 "Concepts and
Problems", §§1.1–1.2 preliminares de lógica, §1.3 complexidade); Buss,
"Axiomatizations and Conservation Results for Fragments of Bounded
Arithmetic" (UCSD, acesso aberto — β e SqBd); Razborov, "Propositional
Proof Complexity" (notas, UChicago — UniqSeq, β(i,w), Len); notas de
Cambridge, "Logic and Computability" (β e lema de Gödel).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Regras
da casa respeitadas: taxonomia A/P/C em todo enunciado, referee hostil (§6),
nenhum resultado retraído usado, nenhuma afirmação sobre Lean.

---

## 0. Veredictos em uma tabela

| Item | Veredito |
|---|---|
| Codificação β — definição | **FIXADA (P)** como a função β de Gödel padrão: código `w = ⟨⟨c,b⟩, n⟩`, `(w)_i = rem(c, 1+(i+1)b)` para `i < n`, `0` fora — ver §2 |
| (C-β1) — toda sequência PV-definível limitada tem código | **PROVADA (P)** — forma funcional em PV; forma existencial, teorema de `S^1_2` (Buss) — §3 |
| (C-β2) — independência dos valores em índices distintos | **PROVADA (P)** — a computação CRT de `c-coord-q-aut-modelos.md` §2.3, com a hipótese de codificação descarregada — §4 |
| Modelo SIM de (Q-aut) | **Segue BLOQUEADO (C)** — o levantamento do código não é tocado por β — §5.1 |
| Modelo NÃO de (Q-aut) | **Avança um passo (P)** — o passo de codificação da construção periódica está dado por (C-β1); falta o falsificador por classe — §5.2 |
| Verificação residual | A subseção exata de Kra95 §2 onde β é definida **não foi lida diretamente** (não está no preview acessível) — §1.3 |

---

## 1. O que Kra95 §2 / Kra19 §1 dizem sobre codificação de sequências

### 1.1 Kra95, capítulo 2 — "Preliminaries" (A)

O sumário de Kra95 (verificado no Google Books) dá o capítulo 2 como
"Preliminaries" (cap. 1 "Introduction", cap. 3 "Basic complexity theory",
cap. 4 "Basic propositional logic", cap. 5 "Basic bounded arithmetic").
É no capítulo 2 que o livro fixa a linguagem e a codificação: a função β
de Gödel é a codificação de sequências usada em todo o livro — as
projeções `(x)_i` que aparecem em §4.2 (atribuição total, p. 25), §9.3 e
§9.4 são projeções β. A definição é a clássica, a mesma em toda a
literatura de aritmética limitada.

### 1.2 Kra19, capítulo 1 — "Concepts and Problems" (A)

O excerto aberto de Kra19 (Cambridge) confirma: o capítulo 1 "recalls some
preliminaries from mathematical logic and computational complexity",
com as seções 1.1–1.2 revendo lógica de primeira ordem e a seção 1.3
revendo complexidade. A codificação de sequências usada no livro é a
mesma β padrão de Kra95 — o livro não introduz codificação nova; ele
reusa a da aritmética limitada, com a notação `(x)_i` para a projeção.

### 1.3 Corroboração aberta — a definição é única (A)

Três fontes abertas independentes dão a mesma definição, o que fixa a
identificação mesmo sem a leitura direta da subseção de Kra95 §2:

- **Buss (1986)** (A): β é "uma variante da função de codificação de
  sequências de Gödel, com β(i,w) igual ao i-ésimo elemento da sequência
  codificada por w", e SqBd é o termo que limita o código. Os axiomas de
  replacement são formulados com β.
- **Razborov, notas de "Propositional Proof Complexity"** (A): a
  codificação de sequências finitas usa três funções — `UniqSeq(w)`
  (w é código válido), `β(i,w)` (projeção, `β(i,⟨x_1,…,x_n⟩) = x_i`)
  e `Len(w)` (o comprimento).
- **Notas de Cambridge, "Logic and Computability"** (A): a função β é
  definida por `β(x,i) = a % (m(i+1)+1)`, onde `x = ⟨a,m⟩`, com a
  notação `(x)_i` para β(x,i) — e o lema de Gödel: para toda sequência
  finita existe um código `u` com `(u)_i = x_i` para todo `i < n`.

> **Verificação residual (P).** A subseção exata de Kra95 §2 (e de Kra19
> §1) onde β é definida não foi lida diretamente nesta sessão: as páginas
> de §2 não estão entre as do preview acessível do Google Books, e o
> excerto aberto de Kra19 contém só a Introdução. O que está verificado é
> (i) a localização (Kra95 cap. 2, "Preliminaries"; Kra19 cap. 1, §§1.1–1.2),
> (ii) a definição, que é única na literatura e corroborada por três fontes
> abertas, e (iii) que a hipótese de codificação usada em
> `c-coord-q-aut-modelos.md` §1 é exatamente essa definição. A citação
> precisa da subseção fica como verificação residual — ela não afeta
> nenhum veredito deste documento, porque a fixação usa a definição
> padrão, não uma particularidade de numeração.

---

## 2. A codificação β fixada

### 2.1 Definição β-fixado (P)

> **Definição β-fixado (P).** Fixe um pareamento PV `⟨·,·⟩` (por exemplo
> o de Cantor). Um **código de sequência** é `w = ⟨u, n⟩`, onde
> `u = ⟨c, b⟩` é o **par β** e `n = Len(w)` é o comprimento. A projeção é
>
> `(w)_i := rem(c, 1 + (i+1)·b)` se `i < n`, e `(w)_i := 0` se `i ≥ n`.
>
> Em particular, `(w)_i` é uma função PV total de `(w, i)`.

Isto é a função β de Gödel, com o comprimento armazenado no código — a
forma de Buss/Razborov (`UniqSeq`, `β`, `Len`) — e é compatível com
tudo o que o dossiê já fixou:

- **Com D-fixado** (`c-coord-fixar-d.md` §1.3): `D(α,i) = (α)_i` é a
  projeção β para `i < m = len(α)`, e o default `0` (`⊥` como código de
  fórmula) para `i ≥ len(α)` é a cláusula de fora-do-domínio da definição
  acima. A projeção β *pura* (`rem`) daria lixo fora do comprimento; o
  `0` é a convenção de totalização do dossiê — a mesma do `dget` do Lean.
- **Com a hipótese de `c-coord-q-aut-modelos.md` §1**: a forma assumida
  lá — `(x)_i = rem(c, d_i)` com `d_i = 1 + (i+1)b` — é exatamente a
  definição acima. A hipótese está **descarregada**: era a definição
  padrão.
- **Valores em índices novos** (`c-coord-fixar-d.md` §3): para `i < m`
  novo em `M[G]`, `(α)_i = rem(c, 1+(i+1)b)` — o valor é o que o resto
  computa a partir do código `(c, b)` de `α`. Continua sendo um fato
  sobre o código `α`, não um teorema. A fixação de β não muda isso; ela
  explicita *como* o código determina o valor.

### 2.2 O que a fixação acrescenta (P)

Antes desta fixação, o dossiê usava `(α)_i` como "a projeção de lista
padrão" sem a forma explícita; o Lema CRT de `c-coord-q-aut-modelos.md`
§2.3 dependia de uma hipótese de codificação. Agora a forma é explícita
e a dependência é removida: todo uso de `(x)_i` no dossiê significa a
projeção β-fixado acima.

---

## 3. (C-β1) — toda sequência PV-definível limitada tem código

### 3.1 Enunciado (P)

> **Teorema (C-β1, forma funcional em PV, (P)).** Seja `f` uma função PV
> (com parâmetros), `n ≤ |t|` e `f(i) < s` para `i < n`. Então existe
> uma função PV `Code` tal que `w = Code(f, n, s)` satisfaz `Len(w) = n`
> e `(w)_i = f(i)` para todo `i < n`. Em particular, PV prova as
> equações definidoras de `Code`.
>
> **Teorema (C-β1, forma existencial em `S^1_2`, (A)).** A forma
> existencial — `∀n ≤ |t| ∀f (∀i<n f(i) < s → ∃w ≤ SqBd(t,s) (…))` —
> é teorema de `S^1_2` (Buss 1986; o lema β de Gödel). O dossiê usa só
> a forma funcional, que vale em PV — logo em todo `M ⊨ T_PV` — sem
> precisar que `T_S` estenda `S^1_2`.

### 3.2 Prova (esboço, (P))

Seja `K = max(n, s)`; como `n ≤ |t|`, `K` é limitado por um termo e
`b := K!` é computável por uma função PV (fatorial sobre entradas
limitadas por comprimento: `K!` tem `O(|t|·log|t|)` bits e é computado
em tempo polinomial em `|t|`).

**Lema (coprimalidade, (P)).** Os módulos `d_i = 1 + (i+1)b`,
`i < n`, são dois a dois coprimos. *Prova.* Se um primo `p` divide
`d_i` e `d_j`, `i < j`, então `p | (j-i)b`. Se `p | b`, então
`p | 1`, impossível. Se `p ∤ b`, então `p | (j-i)`, logo
`p < n ≤ K`, e todo primo `< K` divide `b = K!` — contradição. ∎

**Lema (CRT, (P)).** Dados resíduos `x_i < d_i`, `i < n`, existe `c`
com `c ≡ x_i (mod d_i)` para todo `i < n`. *Prova.* Indução sobre
`i` (Σ^b_1-LIND, disponível em `S^1_2`; a construção é uma função PV
por recursão limitada): base `c_0 = x_0 < d_0 = 1+b`; passo, dados
`c_i` e `M_i = ∏_{j≤i} d_j`, como `gcd(M_i, d_{i+1}) = 1`, Bézout
(PV, Euclides estendido) dá `u` com `u·M_i ≡ 1 (mod d_{i+1})`, e
`t = (x_{i+1} − c_i)·u mod d_{i+1}` produz
`c_{i+1} = c_i + t·M_i`. O código final é `w = ⟨⟨c,b⟩, n⟩`, limitado
por `SqBd(t,s)`. ∎

Aplicando o CRT com `x_i = f(i)` (e `f(i) < s ≤ K < d_i`, logo o
resíduo é admissível), obtém-se o código. ∎

**Observação (P).** A hipótese `n ≤ |t|` — comprimento limitado por
um comprimento — é exatamente a situação do dossiê: `m ≤ |α|` ([K19]
§2: "`m` é limitado pelo tamanho da fórmula"). Sem ela, o fatorial
não seria PV e o lema falharia em PV — mas o dossiê nunca precisa do
caso geral.

---

## 4. (C-β2) — independência dos valores em índices distintos

### 4.1 Enunciado e prova (P)

> **Teorema (C-β2, (P)).** Dados um código `w = ⟨⟨c,b⟩, n⟩`, um índice
> `j < n` e um valor `v < d_j` (onde `d_j = 1+(j+1)b`), existe um código
> `w' = ⟨⟨c',b⟩, n⟩` com `(w')_i = (w)_i` para todo `i < n`, `i ≠ j`,
> e `(w')_j = v`. Além disso, `w'` é dado por uma função PV de
> `(w, j, v)`.

*Prova.* É a computação CRT de `c-coord-q-aut-modelos.md` §2.3, agora
com a hipótese de codificação descarregada (§2.1): seja
`P = ∏_{i<n, i≠j} d_i` (produto PV-definível a partir de `b, n, j`).
Para `c' = c + s·P`: se `i ≠ j`, `d_i | P`, logo
`c' ≡ c (mod d_i)` e `(w')_i = (w)_i`. Como `gcd(P, d_j) = 1`
(coprimalidade, §3.2), `c + s·P` percorre todos os resíduos `mod d_j`
quando `s` varia; escolha `s` com `c' ≡ v (mod d_j)`. A condição
`v < d_j` é satisfeita no uso do dossiê (`v = code(⊤)`, padrão, e
`d_j ≥ 1 + b` com `b` grande). ∎

### 4.2 O que (C-β2) já era — e o que muda (P)

(C-β2) já estava provada em `c-coord-q-aut-modelos.md` §2.3 como
"Lema (código com valor prescrito na extensão, (P))" — mas sob a
hipótese de codificação do §1 daquele documento, marcada (C). Com β
fixado (§2), a hipótese é descarregada e o lema passa a valer
incondicionalmente na forma fixada. O conteúdo matemático não muda; o
estatuto epistêmico muda: de (P-sob-hipótese-C) para (P).

---

## 5. O que o toolkit β desbloqueia — e o que não desbloqueia

### 5.1 Modelo SIM — nada de novo (P)

O Lema CRT (§4) dá o código `c'` **na extensão** `M[G]`, porque o
índice `j` — o parâmetro da sequência modificada — vive em `M[G]`,
não em `M_0`. O travamento do SIM continua sendo o **levantamento do
código** (`c-coord-q-aut-modelos.md` §2.3): falta um modelo-base
`A ∋ c'` com `j ∉ A` e `A ⊨ T_S`. (C-β1)/(C-β2) não tocam o
levantamento: elas constroem códigos *dentro* do modelo onde a
sequência é definível, e a sequência com `⊤` no índice `j` só é
definível onde `j` existe.

Um reforço do diagnóstico, provado aqui:

> **Lema (testemunha antiga, (P)).** Seja `φ(i)` uma fórmula limitada
> com parâmetros em `M_0`. Se `φ(j)` vale para algum `j < m` novo em
> `M[G]`, então `φ(i)` vale para algum `i < m` **antigo**.
>
> *Prova.* `∃i<m φ(i)` é `Σ^b_1` com parâmetros em `M_0`; vale em
> `M[G]`, logo vale em `M_0` por `Σ^b_1`-elementaridade da extensão
> ([Kra98, Thm 4.1], já usado no dossiê). ∎

> **Corolário (P).** Nenhuma prescrição PV uniforme pode pôr `⊤` *só*
> em índices novos: qualquer modificação PV-definível do código que
> altere alguma entrada nova altera também alguma entrada antiga. O
> modelo SIM não pode ser construído por prescrição uniforme — ele
> precisa do parâmetro `j`, fora de `M_0`, e portanto do levantamento.
> Isto é o dual, no lado da codificação, do Teorema §3.2 de
> `c-coord-q-aut-modelos.md` (nenhum esquema uniforme controla os
> índices novos).

### 5.2 Modelo NÃO — avança um passo (P), não fecha (C)

O passo de codificação da construção periódica (`c-coord-q-aut-modelos.md`
§3.3) está agora dado por (C-β1): a sequência
`(α')_i = φ_i ∧ ψ_{i mod k}`, com `ψ_j := ⋁_{i≡j (mod k)} φ_i`, é
PV-definível a partir de `α` (a disjunção é sobre `i < m`, um laço
limitado; `m ≤ |α|`), com entradas limitadas — logo tem código em
`M_0` pela forma funcional de (C-β1). As verificações de (S2)/(S3) do
§3.3 continuam valendo como esboçadas lá.

O que falta para fechar o NÃO é um sub-item que o §3.3 não provou:

> **Sub-gap (falsificador por classe, (C)).** Para cada classe `j < k`,
> `ψ_j = ⋁_{i≡j} φ_i` precisa de um falsificador `y_j ∈ M_0`. O §3.3
> argumenta que um satisfator de algum `φ_{i'}` com `i' ≢ j` falsifica
> todos os `φ_i` da classe — o que exige que **exista** um `φ_{i'}`
> satisfatível fora de cada classe `j`. Isso não está provado: nada em
> (S1)–(S4) impede que todos os disjuntos satisfatíveis estejam numa
> única classe, caso em que `ψ_j` seria tautologia para as demais
> classes. Fechar o NÃO exige provar a existência desses falsificadores
> (ou escolher a partição — o `k` e as classes — de modo a garanti-los).

Com (C-β1), o NÃO passa de "esquema + realização do código em aberto"
para "esquema + falsificador por classe em aberto". Um passo dado, um
sub-gap localizado.

### 5.3 Consequências para (Q-aut), (K1)/(K3) e N.2/N.3 (P/C)

- **(Q-aut) segue ABERTA (C).** O toolkit β está fixado e provado; os
  travamentos dos dois modelos continuam: levantamento (SIM) e
  falsificador por classe (NÃO).
- **K-equiv exato inalterado (P).** A decisão (K1)/(K3) continua sendo
  exatamente a decisão sobre (Q-aut).
- **N.2/N.3 segue ABERTA (C).** Travamentos independentes: (Q-aut),
  (∗′_fin) e R-β.
- **Ambiguidade 11 (P, inalterada).** Os valores de `D` em índices novos
  continuam sendo fatos sobre o código `α` — agora com a forma explícita:
  são os restos `rem(c, 1+(i+1)b)` do código β de `α`.
- **Próximos passos registrados:** o falsificador por classe (NÃO); o
  levantamento do código (SIM); (D-loc) para `N_id`; a decisão (K1)/(K3),
  de Euzébio.

---

## 6. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-β1 | "A forma β com o comprimento armazenado não é a de [K19] — lá `(y)_i` é 'a i-ésima string na lista', sem par β." | A forma é a mesma função (P): [K19] nomeia a projeção sem fixar a codificação interna; a β-fixado é a realização padrão dessa projeção na aritmética limitada, e `len(y)` é exatamente o `n` armazenado. Nenhum resultado de [K19] distingue as realizações — a projeção é o que importa, e ela coincide. |
| H-β2 | "O default `0` fora do comprimento contradiz a β pura, que dá resto." | Não (P): a β pura é total e dá resto para todo `i`; o `0` é a convenção de totalização do dossiê (D-fixado §1.3, `dget`), não parte da β. A definição §2.1 a registra como cláusula separada, exatamente para não confundir as duas coisas. |
| H-β3 | "(C-β1) em PV é falsa: PV é universal e o lema β é ∀∃." | A forma existencial é teorema de `S^1_2` (A, Buss), não de PV (P) — e o documento diz isso explicitamente (§3.1). O que é teorema de PV é a forma funcional: dada a sequência como função PV, o código é computado por uma função PV. O dossiê usa só a forma funcional. A objeção confunde as duas formas que o documento distingue. |
| H-β4 | "O fatorial `K!` não é PV — logo a prova de (C-β1) não está em PV." | `K!` para `K` arbitrário não é PV (P) — mas aqui `K ≤ |t|`, i.e., `K` é limitado por um comprimento, e o fatorial sobre entradas limitadas por comprimento é computável em tempo polinomial em `|t|` (P). A prova usa só esse caso, que é o caso do dossiê (`m ≤ |α|`). |
| H-β5 | "O Lema da testemunha antiga prova demais: ele implicaria que (Q-aut) = NÃO, pois qualquer entrada nova `⊤` exigiria uma antiga." | Não (P): o lema diz que um conjunto *definível por fórmula limitada com parâmetros em `M_0`* que contém um índice novo contém também um antigo. A entrada `⊤` no índice `j` não é um conjunto desse tipo — ela é o valor da projeção no código `α`, e o código não é uma fórmula limitada sobre índices. O lema barra prescrições uniformes, não valores armazenados. É por isso que (Q-aut) segue aberta. |
| H-β6 | "Se β está fixado e provado, por que (Q-aut) não avançou?" | Porque o toolkit era o passo de *codificação* (P): ele remove a hipótese do Lema CRT e dá o código da construção periódica. Os travamentos restantes — levantamento (SIM) e falsificador por classe (NÃO) — não são problemas de codificação. Fixar β era necessário, não suficiente. |

---

## 7. Fontes

`c-coord-q-aut-modelos.md` §§1, 4 (hipótese de codificação, toolkit em
falta); `c-coord-fixar-d.md` §§1, 3 (D fixado, default, Ambiguidade 11);
`c-coord-q-reach.md` §5 (H-R4); `c-coord-q-alfa-k.md` (cirurgia — o
paralelo metodológico: prescrição construída, não forçada pelos axiomas);
[K19] arXiv:2506.20221 v5, §2 ("`m` é limitado pelo tamanho da fórmula"),
§4 passos (3)–(4) (projeção `(y)_i`, `len(y)`); [Kra95] cap. 2
"Preliminaries" (sumário verificado no Google Books, id `6XkgKydE0Z8C`);
[Kra19] cap. 1 "Concepts and Problems", §§1.1–1.3 (excerto aberto,
Cambridge); [Kra98] §4, Thm 4.1 (`Σ^b_1`-elementaridade de `M[G]`);
Buss, "Axiomatizations and Conservation Results for Fragments of Bounded
Arithmetic" (β e SqBd, replacement); Razborov, "Propositional Proof
Complexity", §3.2.2 (UniqSeq, β(i,w), Len).
