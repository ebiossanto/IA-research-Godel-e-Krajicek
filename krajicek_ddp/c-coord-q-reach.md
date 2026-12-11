# (Q-reach) — todo índice novo é alcançável; o Teorema K-equiv torna-se exato

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "faça o próximo passo — (Q-reach)".
**Documentos anteriores:** `c-coord-n2-n3-k1-k3.md` (§2.2 Teorema K-equiv; §2.3
(Q-reach) e o argumento condicional do nome-identidade; §5 próximo passo);
`c-coord-fixar-d.md` (§§1–3 — `D` fixado, Ambiguidade 11);
`c-coord-rota-e.md` (§8 — E-flex, poset `B(p)`, Claims 1–2, `Σ^b_1`-elementaridade);
`c-coord-q-w.md` (§§2–4 — `N_s`, `T_f`, Ambiguidade 9);
`c-coord-abertos.md` (§§2–3 — B-std, transferência, ⟸).
**Arquivos do dossiê lidos nesta sessão (cópia preservada, somente leitura):**
`H1_colecao_refutacao.md` §1.1 (`p`, `Names_M(p)`, `code`, `δ_N`, `τ_N`);
`G2_semente_Fsent.md` §§1–2 (`φ(r)`, `r = (r_i)_{i<m}`, `p ∈ M`);
`J2_ponto_fixo.md` §2 (Notação — nome padrão, `R(N)`, guarda);
`M_canto_adversarial.md` §§0–2 (M.0, M.1, `N_s`, seletor `s`);
`G1_log_forcing.md` §§1, 4 (`Circuit_M(p)`, `B(p)`, `Names_M(p)`, Claims 1–2).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Regras da casa
respeitadas: taxonomia A/P/C em todo enunciado, referee hostil (§5), nenhum resultado
retraído usado, nenhuma afirmação sobre Lean. A rotina de varredura pequalnp não foi
executada — fora do escopo desta tarefa de documento, só leitura, como nas
anteriores.

---

## 0. Vereditos em uma tabela

| Item | Veredito |
|---|---|
| **(Q-reach)** | **SIM (P)** — todo índice novo é alcançável; mais: todo `i < m` em `M[G]` é alcançável — §2 |
| Nome-identidade | **Construído (P)** — `N_id = ⟨r_1,…,r_ℓ⟩` com `ℓ = ⌈log2 m⌉`, circuitos = os átomos `r_j` de `p` — §2.1 |
| Caveat de `c-coord-n2-n3-k1-k3.md` §2.3 | **Dissolvido (P)** — a premissa vale via os `r_i`, não via espelhos; `\|at(α)\|` é irrelevante — §2.4 |
| Todo índice realizável por genérico | **Corolário (P)** — para cada `i < m`, existe `G` universal com `ν_G(N_id) = i`; logo `S^univ_{N_id} = {i < m}` — §3 |
| **Teorema K-equiv** | **EXATO (P)** — `(K1) ⟺ ¬(Q-aut)`, sem ressalva de alcançabilidade — §4 |
| N.2/N.3, (C1′) | **(C), inalteradas** — a decisão (K1)/(K3) é agora exatamente a decisão sobre (Q-aut) — §4 |

---

## 1. (Q-reach) — enunciado preciso e o seu papel

Trabalha-se em `M_0 ⊨ T_S`, com `m` não-padrão (M.0), numa extensão `M[G]`
dada, `G` universal. `p`, `Names_M(p)` e `code(N,v)` são os de H1 §1.1 / G1.

> **Questão (Q-reach) (C, `c-coord-n2-n3-k1-k3.md` §2.3).** Todo índice novo
> `i < m` em `M[G]` (isto é, `i ∉ M_0`) é alcançável — existe nome
> `N ∈ Names_M(p)` e atribuição externa `v ∈ M[G]` com `code(N,v) = i`?

**O papel no Teorema K-equiv (P, `c-coord-n2-n3-k1-k3.md` §2.2).** O teorema
diz: (K1) ⟹ (Q-aut) = NÃO, e (Q-aut) = NÃO ⟺ (K1) vale para os índices novos
**alcançáveis**. A equivalência plena (K1) ⟺ ¬(Q-aut) era **condicional** a
(Q-reach): a diferença entre (K1) plena e ¬(Q-aut) é exatamente a pergunta se
há índices novos **inalcançáveis**. Se (Q-reach) = SIM, a ressalva some e a
equivalência é exata — e a decisão (K1)/(K3) passa a ser *exatamente* a decisão
sobre (Q-aut), sem caveat. Se (Q-reach) = NÃO, a equivalência fica partida:
(K1) seria estritamente mais forte que ¬(Q-aut), e a decisão (K1)/(K3)
carregaria a ressalva dos índices inalcançáveis.

**O argumento condicional que faltava verificar (P, `c-coord-n2-n3-k1-k3.md`
§2.3).** *Se* existir um nome com `⌈log2 m⌉` circuitos de bit independentes
— o nome-identidade `N_id = ⟨a_1,…,a_ℓ⟩` com `ℓ = ⌈log2 m⌉`, cujos circuitos
são os próprios átomos — *então* todo `i < m` novo é alcançável: dada a
atribuição `v` com `v(a_j) = bit_j(i)`, tem-se `code(N_id, v) = i`. O caveat
registrado lá era: a premissa não está estabelecida — `|at(α)|` versus
`⌈log2 m⌉` não é controlado no dossiê (`m ≤ |α|` por [K19] §2 (A), mas
`|at(α)|` pode ser pequeno — os disjuntos podem reutilizar poucos átomos).
O §2 deste documento verifica a premissa — com átomos que o argumento
condicional não tinha usado.

---

## 2. (Q-reach) = SIM — o nome-identidade com os átomos `r_i`

### 2.1 Os átomos disponíveis: `p` contém `(r_i)_{i<m}` (P)

O caveat de `c-coord-n2-n3-k1-k3.md` §2.3 contava só os átomos-espelho `a_s`.
Mas `p` é maior que isso:

> **Lema (átomos `r_i`, (P)).** `p` contém os `m` átomos distintos
> `(r_i)_{i<m}`, e `ℓ := ⌈log2 m⌉ < m`.

*Prova.* H1 §1.1 (P): "Fixe os átomos `p := (r_i)_{i<m} ∪ (a_1,…,a_t) ∈ M`".
Os `r_i` são as variáveis livres de `φ(r) = ⋀_{i<m} ¬(r_i : P ⊢ α_i)`
(G2 §1 (P): "`r = (r_i)_{i<m}` variáveis livres") — variáveis de uma
tupla são distintas por definição do tuplo, logo são `m` átomos distintos
de `p`. E `ℓ = ⌈log2 m⌉ ≤ |m| < m` para `m > 2` (PV, (A) — `|m|` é o
comprimento binário de `m`; `2^{|m|-1} ≤ m`); `m` é não-padrão (M.0),
logo `m > 2` e `ℓ < m`. Em particular `ℓ < m` vale **em `M_0`**, e os
átomos `r_1,…,r_ℓ` existem em `M_0`. ∎

**Observação (P).** `ℓ` é não-padrão (pois `m` o é) — o nome-identidade
abaixo é um nome **não-padrão**, como `N_s`. Nada no dossiê exige nomes
padrão para (Q-reach): `Names_M(p)` contém tuplos de qualquer comprimento
em `M_0` (G1 §1 (P)).

### 2.2 O nome-identidade (P)

> **Definição (nome-identidade, (P)).** `N_id := ⟨r_1, …, r_ℓ⟩`, onde cada
> circuito `C_j` é o próprio átomo `r_j`.

`N_id ∈ Names_M(p)`: cada `r_j` é um circuito atômico de `Circuit_M(p)`
(G1 §1 (P): circuitos formados a partir dos átomos `p`), e o tuplo é
PV-definível a partir de `p` e `ℓ` — logo é elemento de `M_0`. Os
circuitos são **independentes** no sentido exigido pelo argumento
condicional: `code(N_id, v)` é o número cujos bits são
`⟨v(r_1), …, v(r_ℓ)⟩` — cada bit é lido de um átomo distinto, sem
interferência entre eles.

### 2.3 A atribuição externa está em `M[G]` (P)

> **Lema (atribuição testemunha, (P)).** Seja `i ∈ M[G]`, `i < m`. A
> atribuição `v` sobre `p` definida por `v(r_j) = bit_j(i)` para
> `j ≤ ℓ` e `v(x) = 0` para os demais átomos `x ∈ p` é um elemento de
> `M[G]`.

*Prova.* `v` é PV-definível a partir dos parâmetros `i`, `p`, `ℓ`:
extração de bits é PV (função `bit_j` p-tempo, (A) — aritmética limitada);
o teste "`x = r_j`" é PV (igualdade + busca limitada por `j ≤ ℓ`); a
definição por casos é PV. `M[G] ⊨ PV` é fechado sob funções PV ([Kra98,
Thm 4.1] (A), via `c-coord-rota-e.md` §8) e `i, p, ℓ ∈ M[G]` — logo
`v ∈ M[G]`. ∎

**Observação (P).** `v` é total sobre `p` (vale `0` fora dos `r_j`) e
`code(N_id, v)` lê só `sup(N_id) = {r_1,…,r_ℓ}` (`c-coord-rota-e.md`
§1.4 (P): `code(N,q)` lê só os átomos de `N`) — os valores `0` fora do
suporte são irrelevantes para o código, mas tornam `v` uma atribuição
total no sentido de Kra95 §4.2 / Kra19 §1.1 (A).

### 2.4 Teorema (Q-reach) = SIM (P)

> **Teorema (Q-reach), (P).** Para todo `i < m` em `M[G]` — novo ou
> antigo — existe nome `N ∈ Names_M(p)` e atribuição `v ∈ M[G]` com
> `code(N,v) = i`. Em particular, todo índice **novo** é alcançável.

*Prova.* Tome `N = N_id` (§2.2) e `v` como no Lema §2.3. A codificação
binária é uma bijeção entre strings de `ℓ` bits e números `< 2^ℓ`
(convenção de `δ_N`, H1 §1.1 (P): "o número codificado por
`⟨ν_G(C_1),…,ν_G(C_ℓ)⟩`"); e `i < m ≤ 2^ℓ` (por definição de
`ℓ = ⌈log2 m⌉`), logo os bits `bit_j(i)` determinam `i` univocamente
e `code(N_id, v) = i`. ∎

**Corolário (P) — o caveat de `c-coord-n2-n3-k1-k3.md` §2.3 está
dissolvido.** A premissa do argumento condicional — um nome com
`⌈log2 m⌉` circuitos de bit independentes — **vale**, e vale via os
átomos `r_i`, não via os espelhos `a_s`. O tamanho de `at(α)` é
**irrelevante** para (Q-reach): mesmo que `|at(α)|` seja pequeno (os
disjuntos reutilizando poucos átomos, ou disjuntos-`⊥` sem átomos),
`p` sempre contém os `m` átomos `r_i`. A pergunta "existe um nome com
`⌈log2 m⌉` circuitos independentes?" tem resposta SIM em **todo**
`M_0 ⊨ T_S` — não é uma propriedade contingente do modelo.

---

## 3. Corolário: todo índice é realizável por um genérico

(Q-reach) fala de atribuições `v ∈ M[G]` arbitrárias. O mesmo nome
dá mais: cada índice é realizável como `ν_G(N_id)` para **algum**
genérico universal `G`.

> **Corolário (realizabilidade por genérico, (P)).** Para cada `i < m`,
> existe `G` universal com `ν_G(N_id) = i`. Logo
> `S^univ_{N_id} = {i < m}` (todo índice é realizável).

*Prova.* O filtro em `B(p)` gerado pelos `ℓ` literais
`{[r_j ↔ bit_j(i)] : j ≤ ℓ}` e pelas constantes-1 é **próprio**: qualquer
subconjunção (internamente) finita é uma conjunção de literais sobre
átomos distintos — satisfazível por atribuição direta — logo não é
EF-refutável (soundness de EF, `Ref_EF ∈ T_PV` (A), G2 §2.3). É o mesmo
argumento de filtro próprio de `c-coord-rota-e.md` §8.3 (Ambiguidade 7
resolvida: o que importa é a satisfatibilidade de cada subconjunção,
não uma colagem M-finita). Claims 1–2 ([Kra98] (A), via
`c-coord-rota-e.md` §8) estendem o filtro a um ultrafiltro `G` com
`ν_G = 1` em todos os literais e nas constantes-1 — logo `G` é universal
e `ν_G(r_j) = bit_j(i)` para todo `j ≤ ℓ`, i.e., `ν_G(N_id) = i`. ∎

**Observação (P).** Isto generaliza a observação de
`c-coord-n2-n3-k1-k3.md` §2.3 — "o índice novo do Teorema G0 **é**
alcançável, via `N_s`" — a **todos** os índices novos (e antigos): o
caso fácil era um caso particular. Note a diferença de quantificadores:
(Q-reach) dá, para cada `i`, um `v ∈ M[G]` numa extensão **dada**; o
corolário dá, para cada `i`, **uma** extensão `M[G]` (um genérico)
que o realiza. Nenhum dos dois diz que um `G` fixo realiza todos os
`i` — isso seria falso em geral (um `G` dá um só valor a `N_id`).

---

## 4. Consequências — K-equiv exato, (K1)/(K3), N.2/N.3

### 4.1 Teorema K-equiv, versão exata (P)

> **Teorema (K-equiv exato, (P)).** **(K1) ⟺ ¬(Q-aut).**

*Prova.* (⟹) é `c-coord-n2-n3-k1-k3.md` §2.2: (K1) dá falsificador em
`M_0` para todo índice novo — em particular para os alcançáveis — logo
(Q-aut) = NÃO. (⟸): suponha ¬(Q-aut), i.e., todo índice novo
**alcançável** tem falsificador em `M_0`. Pelo Teorema §2.4, **todo**
índice novo é alcançável — logo todo índice novo tem falsificador em
`M_0`, que é (K1). ∎

**O que isto faz com a decisão (K1)/(K3) (P).** A decisão é agora
**exatamente** a decisão sobre (Q-aut), sem ressalva: adotar (K1) **é**
adotar (Q-aut) = NÃO; manter (K3) **é** deixar (Q-aut) aberta por modelo.
A frase de `c-coord-n2-n3-k1-k3.md` §2.2 — "a equivalência plena é
condicional a (Q-reach)" — fica **sem a condição**: a equivalência é
plena. A decisão continua sendo uma decisão de Euzébio, não um teorema
— mas o seu conteúdo é agora exato, e nenhum dos lados carrega a
ressalva dos índices inalcançáveis (que não existem).

### 4.2 N.2/N.3 segue aberta (C) — com o mapa estreitado

> **Veredito (P).** N.2/N.3 **não se decide** neste passo. (Q-reach)
> não decide (Q-aut) — que segue um fato sobre o código `α`
> (Ambiguidade 11) — nem (C1′).

O que (Q-reach) decide é a **forma** da bifurcação, não o seu desfecho:

| Rota para (C1′) | Estado depois de (Q-reach) |
|---|---|
| **H1 condicional** | (Q-aut) SIM + extração reformulada; a decisão (K1)/(K3) é exatamente a decisão sobre (Q-aut) — sem ressalva |
| **R-α** | (C); construir `M_0 ⊨ T_S` com (C1′) — única rota que decide o chifre (β) diretamente; não afetada por (Q-reach) |
| **Exibir `EF ⊢ Taut(α)`** | (C); sem rota atual |
| **R-β** | (C); relação com (C1′) indeterminada — não decide diretamente |
| **Teorema G0** | (P); nada sobre (C1′) — satisfatibilidade na extensão ≠ provabilidade EF em `M_0` |

**Onde o argumento trava, exatamente (P).** Num só ponto, e só nele:
**(Q-aut) como fato sobre `α`** (Ambiguidade 11) — nenhum argumento
de hoje decide se alguma entrada nova de `D(α,·)` é tautológica.
(Q-reach) removeu o segundo ponto de travamento
(`c-coord-n2-n3-k1-k3.md` §5: "(Q-reach): sem ela, nem a equivalência
(K1) ⟺ ¬(Q-aut) é exata") — a lista de travamentos de N.2/N.3 fica
com um só item. O próximo passo concreto é, portanto, a **extração
reformulada** (condicional a (Q-aut) SIM) e a **auditoria de R-α** —
os dois itens registrados em `c-coord-n2-n3-k1-k3.md` §5 depois de
(Q-reach).

---

## 5. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-R1 | "Os `r_i` são variáveis de prova de `φ`, não átomos livres para nomes — usá-los como circuitos confunde as variáveis de `φ` com os átomos de `p`." | Não (P): H1 §1.1 **define** `p` incluindo `(r_i)_{i<m}` como átomos, e nomes são tuplos de circuitos sobre `p` (G1 §1). Os `r_i` **são** átomos de `p` por definição — não há confusão; há uso da definição. |
| H-R2 | "A atribuição `v` é definida a partir de `i` — mas `i` é novo, fora de `M_0`; `v` não pode estar em `M[G]`." | Não (P): `v` é PV-definível a partir de `i`, e `i ∈ M[G]`; `M[G] ⊨ PV` é fechado sob funções PV ([Kra98, Thm 4.1] (A)). A novidade de `i` é irrelevante — o que importa é que `i` está na extensão, e `v` é computada a partir dele **dentro** da extensão. |
| H-R3 | "`ℓ = ⌈log2 m⌉` pode não ser `< m` em `M_0`, ou o tuplo `⟨r_1,…,r_ℓ⟩` pode não estar em `M_0`." | Não (P): `ℓ ≤ \|m\| < m` para `m > 2` é PV, e `m` é não-padrão (M.0); o tuplo é PV-definível a partir de `p` e `ℓ`, logo elemento de `M_0`. |
| H-R4 | "Se todo índice é alcançável, então (Q-aut) está decidida — basta tomar o índice novo e olhar o seu falsificador." | Não (P): alcançabilidade diz que o índice **existe como** `code(N,v)`; (Q-aut) pergunta se o disjunto **naquele índice tem falsificador em `M_0`**. A primeira é uma pergunta sobre códigos; a segunda, sobre o conteúdo de `α` (Ambiguidade 11). (Q-reach) = SIM não toca no conteúdo de `α`. |
| H-R5 | "O Corolário §3 prova demais: se todo `i` é `ν_G(N_id)` para algum `G`, então um só `G` realiza todos os índices — contradição com `ν_G` ser função." | Não (P): o quantificador é `∀i ∃G` — um genérico **por índice**. Nenhum `G` fixo realiza todos os `i`; cada `G` dá um só valor a `N_id`. A observação está registrada no §3. |
| H-R6 | "Os `r_i` podem se repetir na lista — e então não haveria `ℓ` átomos distintos." | Premissa verificada (P): `r = (r_i)_{i<m}` são as variáveis **livres** de `φ(r)` (G2 §1) — variáveis de um tuplo são distintas por definição. Se a lista tivesse repetições, `φ` não teria `m` variáveis livres. |
| H-R7 | "O filtro do Corolário §3 usa `ℓ` literais com `ℓ` não-padrão — o argumento padrão-finito de E-flex não cobre isso." | Não (P): o que o argumento precisa é que **toda subconjunção (internamente) finita** seja satisfazível — e qualquer conjunção de literais sobre átomos distintos é satisfazível por atribuição direta, qualquer que seja o seu tamanho interno. Não há colagem M-finita envolvida; cada literal é independente. É o mesmo padrão de E-flex §8.3, sem o passo de colagem. |
| H-R8 | "Este documento não decidiu nada sobre N.2/N.3 — devolve a pergunta." | Decidiu três coisas (P): (Q-reach) = SIM, com construção explícita (§2); o Corolário de realizabilidade por genérico (§3); e o Teorema K-equiv **exato** (§4.1), removendo um dos dois pontos de travamento de N.2/N.3. "Estreitar o mapa a um só ponto de travamento" é o conteúdo — e é o que torna a decisão (K1)/(K3) uma escolha exata, não aproximada. |

---

## 6. Fontes

`c-coord-n2-n3-k1-k3.md` §§2.2–2.3, §5 (K-equiv, (Q-reach), argumento
condicional, próximo passo); `c-coord-fixar-d.md` §§1–3 (D fixado,
Ambiguidade 11); `c-coord-rota-e.md` §§1.4, 8 (code lê só `sup(N)`,
E-flex, `B(p)`, Claims 1–2, `Σ^b_1`-elementaridade);
`c-coord-q-w.md` §§2–4 (`N_s`, `T_f`, M.1, M.2);
`H1_colecao_refutacao.md` §1.1 (`p`, `Names_M(p)`, `δ_N`, `τ_N`);
`G2_semente_Fsent.md` §§1–2 (`φ(r)`, `r = (r_i)_{i<m}`, `p ∈ M`);
`G1_log_forcing.md` §§1, 4 (`Circuit_M(p)`, `B(p)`, `Names_M(p)`,
Claims 1–2); `J2_ponto_fixo.md` §2 (nome padrão, `R(N)`, guarda);
`M_canto_adversarial.md` §§0–2 (M.0, M.1, `N_s`, seletor);
[K19] arXiv:2506.20221 §2 (`m ≤ |α|`); [Kra98] §4, Claims 1–2, Thm 4.1;
Kra95 §4.2 p. 25, Kra19 §1.1 p. 12 (atribuição total).
