# (Q-aut) — a autologia em índice novo: Cor. 2.2 não segue de `T_f`; a questão fica aberta, e `D` é o gargalo

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "continue com os abertos", começando por (Q-aut).
**Documentos anteriores:** `c-coord-q-compactness.md` (§§1, 5, 6 — Cor. 2.2, (Q-aut),
Ambiguidade 8, Thm 2.1-corrigido, (J)); `c-coord-q-w.md` (§§4, 6 — `T_f` de `N_s`,
violação de (J)); `c-coord-dicotomia-rota-d.md` (§§2–3 — D-1, D-2, D-3);
`c-coord-abertos.md` (§3.2–3.3 — lema da transferência, ⟸ refutada).
**Arquivos do dossiê lidos nesta sessão (cópia preservada, somente leitura):**
`H1_colecao_refutacao.md` §§1.1–1.3, 2.1–2.2, 3.1–3.3 (INDICE v6.68);
`J1_referee.md` §§1–2, §C (F2, MAJOR-R3 — `D(α,i)` lê lixo); `G2_semente_Fsent.md`
§2.3 (passo "falsificador real ⟹ não-refutação"); `L1_phi_insatisfativel.md` §3
(L.3′, falsificador real).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Regras da casa
respeitadas: taxonomia A/P/C em todo enunciado, referee hostil (§7), nenhum resultado
retraído usado, nenhuma afirmação sobre Lean.

---

## 0. Vereditos em uma tabela

| Item | Veredito |
|---|---|
| Cor. 2.2 (como escrito em H1 §2.2) | **NÃO SEGUE de `T_f` (P)** — derivação quebrada na raiz; "não-coberto" é impossível por (S4) |
| Thm 2.1 original de H1 | **REFUTADO (P)** — não só lacunar; testemunha: `T_f` de (Q-W) + `N_s` coberto + item (1) |
| "Coberto" (H1 §2.1) | **TRIVIAL (P)** — todo nome é coberto, por (S4) |
| Glosa do Cor. 1.2 (índice novo não-falsificado em `M[G]`) | **REFUTADA (P)** — testemunha: `N_s` + `G` de E-flex |
| **(Q-aut) como questão independente** | **ABERTA (C)** — depende do circuito-projeção `D`; Ambiguidade 10 (nova) |
| (A) e dicotomia N.2/N.3 | **(C), inalteradas** — a extração fica órfã de premissa |

---

## 1. (Q-aut) precisada, e o que o Cor. 2.2 afirma

Recordando o quadro (`c-coord-q-compactness.md` §§1, 5). Trabalha-se em `M_0 ⊨ T_S`
(`T_PV` + (S1)–(S4)), `m` não-padrão, `α = ⋁̇_{i<m} α_i` disjunção disjunta,
(S4): `∀i<m, ¬α_i ∈ SAT` em `M_0`; (S3): `α` tautologia em `M_0`. A semente é
`𝒯 := {¬φ} ∪ { δ_N → τ_N : N ∈ Names } ∪ { C : C ≡ 1 em M_0 }`, com
`φ(r) = ⋀_{i<m} ¬(r_i : P ⊢ α_i)` sem prova em `M_0` — item (1), (A).

> **Cor. 2.2 (H1 §2.2, condicional) (A).** *Sob a hipótese de existência de `T_f`
> refutante (não provada — §1.3):* existe `v` com `i := code(N_j,v) ∈ M`, `i < m`,
> tal que `(α)_i` **não tem falsificador real algum** — uma autologia real em índice
> novo (`i ∉ M`: senão (S4)+absolutidade daria falsificador **(P)**).

> **Questão (Q-aut) (`c-coord-q-compactness.md` §5, (C)).** Existe `N` e `v`
> (externa) com `i = code(N,v) ∉ M_0`, `i < m` (em `M[G]`), tais que `(α)_i`
> não tem falsificador em `M_0`?

"Falsificador real" é, no uso do dossiê, um falsificador **em `M_0`**
(G2 §2.3: passo "falsificador real ⟹ não-refutação EF em `M`"; L1 §3:
"cada parte teria falsificador real"). A questão (Q-aut) é a versão
**semântica** (não-falsificabilidade em `M_0`); a variante **provada**
(`M_0 ⊨ EF ⊢ Taut((α)_i)`) é estritamente mais forte e não é tratada aqui —
nenhum dos argumentos abaixo a toca.

### 1.1 O que o Cor. 2.2 precisaria para valer (P)

A derivação em H1 §2.2 tem quatro elos, e **todos** são necessários:

1. **Um `T_f` refutante existe.** Era a Q-compactness, aberta em H1 §1.3.
   **Este elo agora existe (P):** `T_f = {δ_{N_s} → τ_{N_s}}`, provado em
   `c-coord-q-w.md` §4 (sob a convenção operativa de `[τ_N]`, Ambiguidade 9).
2. **Thm 2.1 original.** De `T_f` refutante + "todos os `N_j` cobertos",
   concluir `EF ⊢ φ`, contradizendo (1); logo algum `N_j` é **não-coberto**.
   **Este elo é falso (§3).**
3. **"Não-coberto ⟹ autologia".** De `N_j` não-coberto, extrair `v` com
   `code(N_j,v) = i` e `(α)_i` sem falsificador real. **Este elo é
   impossível: não-coberto nunca ocorre (§2).**
4. **Coerência de "`i ∈ M` e `i ∉ M`".** O enunciado escreve os dois na
   mesma frase. **Incoerente como escrito (§4.1):** com `v ∈ M_0`, o
   código está em `M_0`; a leitura que salva o enunciado (primeiro `M` =
   `M[G]`, segundo `M` = `M_0` — Ambiguidade 8) **muda a questão**: exige
   `v` externa, que o Thm 2.1 nunca quantifica.

### 1.2 Por que o Cor. 2.2 não segue do `T_f` de (Q-W) (P)

O `T_f` exibido em (Q-W) tem um único nome, `N_s`. Pelo Teorema §2,
`N_s` **é coberto** — logo o contrapositivo do Thm 2.1 não produz nenhum
`N_j` não-coberto, e a cadeia para em (2). E pelo Teorema 2.1-corrigido
(`c-coord-q-compactness.md` §5), o `T_f` **viola (J)** (`[τ_{N_s}] = 0`
e `code(N_s,x*) = s(x*) < m` para todo `x*`), logo nem a versão corrigida
se aplica a ele. A autologia não é produzida por esta rota — e, pelo §2,
não é produzida por **nenhuma** rota que passe por "não-coberto".

---

## 2. Teorema: "coberto" é trivial — todo nome é coberto (P)

> **Teorema (cobertura trivial, (P)).** Para todo nome `N ∈ Names_M(p)`,
> `N` é coberto no sentido de H1 §2.1.

*Prova.* Seja `v` atribuição aos átomos de `N`, `v ∈ M_0`. O código
`i := code(N,v)` é computado pelos circuitos de `N` a partir de `v`,
logo `i ∈ M_0`. Se `i ≥ m` ou a condição de código falha, a implicação
da definição é vacua. Se `i ∈ M_0` e `i < m`, então (S4) — interna a
`M_0` — dá `y ∈ M_0` com `Fals(y, α_i) = 1`. Pela correspondência de
espelhos (H1 §1.1; lema da transferência, `c-coord-abertos.md` §3.2),
a atribuição espelhada `y*` (com `y*(a_s) = y(s)`) satisfaz
`Fals(y*, (α)_i) = 1`, e `y* ∈ M_0` — um falsificador **real** de
`(α)_i`. Logo a implicação vale para todo `v`. ∎

**Observação (P).** Isto é mais forte do que o diagnóstico de
`c-coord-q-compactness.md` §5 ("a cobertura de H1 não implica o que a
prova usa"): a cobertura não só não implica a compatibilidade com `x`
de que a prova precisa — ela é **automática**. A hipótese "todos os
`N_j` são cobertos" do Thm 2.1 original é **vacua**: vale sempre, para
todo `T_f`. O que a prova do Thm 2.1 realmente precisaria — falsificadores
`y_j` **compatíveis com `x`** — é exatamente a obstrução Φ de B-std
(`c-coord-abertos.md` §2.3), e a definição de "coberto" não a fornece.

---

## 3. Teorema: o Thm 2.1 original de H1 é falso, não só lacunar (P)

> **Teorema (Thm 2.1 original refutado, (P)).** O Thm 2.1 de H1 §2.2,
> como enunciado ("`T_f` refutante + todos os `N_j` cobertos ⟹ `EF ⊢ φ`"),
> é **falso**.

*Prova.* Tome o `T_f = {δ_{N_s} → τ_{N_s}}` de `c-coord-q-w.md` §4:
tem refutação EF interna em `M_0`. Seu único nome é `N_s`, que é
coberto pelo Teorema §2. O Thm 2.1 original concluiria `EF ⊢ φ` em
`M_0` — contradizendo o item (1) (A). Logo o teorema é falso; sua prova
falha no passo da "união compatível" (§2, Observação): para `N_s`, dado
`x`, o falsificador `y` de `(α)_{s(x)}` dado por (S4) é **incompatível**
com `x`, pois `x` satisfaz `(α)_{s(x)}` por definição do seletor
(`s(x)` é o menor índice **não-falsificado** por `x`). ∎

**Caveat (P, Ambiguidade 9).** A refutação vale **sob a convenção
operativa** de `[τ_N]` via representante constante, que é a que
`c-coord-q-w.md` §4 usa. Sob a **leitura literal** de `τ_N` em H1 §1.1
(a disjunção sobre todos os `q`), a refutação interna do `T_f` é aberta
(prova `~2^t`), e o Thm 2.1 original volta a ser apenas **lacunar**,
não refutado. O veredito do teorema herda a Ambiguidade 9.

**Corolário (P).** A versão **corrigida** do Thm 2.1
(`c-coord-q-compactness.md` §5, com a hipótese (J)) **sobrevive**: ela
não se aplica ao `T_f` de (Q-W) (que viola (J)), e seu corolário —
"toda `T_f` refutante viola (J)" — é confirmado, não contradito.

---

## 4. Corolários: a derivação do Cor. 2.2 e a glosa do Cor. 1.2

### 4.1 A derivação do Cor. 2.2 está quebrada na raiz (P)

O Cor. 2.2 deriva de "algum `N_j` não-coberto". Pelo Teorema §2, **nenhum**
nome é não-coberto — a premissa da derivação é impossível. O Cor. 2.2
não é "não-provado por falta de `T_f`": mesmo com o `T_f` de (Q-W) em
mãos, a derivação não anda um passo. A correção honesta do mapa é:

- O que H1 §2.2 **prova** (com a correção de `c-coord-q-compactness.md`
  §5): de `T_f` refutante + (J), `EF ⊢ φ` — e, como (1) vale, toda
  `T_f` refutante viola (J).
- O que H1 §2.2 **não prova**: nenhuma autologia em índice novo. O
  Cor. 2.2, como consequência de `T_f`, está **morto**; a autologia
  sobrevive só como questão independente — (Q-aut), §5.

### 4.2 A glosa do Cor. 1.2 está refutada (P)

> **Cor. 1.2 (H1 §1.2, (A)).** Para todo `G` universal, alguma condição
> de `𝒯` falha: ou `ν_G(φ)=1`, ou existe nome `N` com `ν_G(δ_N)=1` e
> `ν_G(τ_N)=0` "(um índice novo `i < m` em `M[G]` com `(α)_i`
> não-falsificado **em `M[G]`)".

A afirmação principal sobrevive (segue do no-G, agora provado via
Q-equiv + (Q-W)). A **glosa** entre parênteses não: ela é o contrapositivo
da direção ⟸ do "Sentido" (`(¬(α)_i) ∈ SAT` em `M[G]` ⟹ `ν_G(τ_N)=1`),
e ⟸ foi **refutada** (`c-coord-abertos.md` §3.3). Testemunha: `N = N_s`
com o `G` de E-flex (`s(ν_G) = i_0 ∈ M_0`): tem-se `ν_G(δ_{N_s})=1` e
`ν_G(τ_{N_s})=0` (M.2), mas `(¬(α)_{i_0}) ∈ SAT` em `M[G]` pelo lema da
transferência — ou seja, `(α)_{i_0}` **é** falsificado em `M[G]`,
contra a glosa. A glosa deve ser retirada ou reescrita como "índice
`i` com `ν_G(τ_N)=0`" — sem a alegação de não-falsificação.

---

## 5. (Q-aut) como questão independente — aberta (C)

Descartada a derivação, resta a pergunta por si mesma. O teste é o
`N_s` com o `T_f` de (Q-W), e a hipótese (J) como guia.

### 5.1 O teste `N_s`: não decide (Q-aut) (P)

Para `N = N_s` e `v` externa, o índice candidato é `i = s(v)`,
computado em `M[G]` (o menor `i < m` com `¬Fals(v, (α)_i)`, default `0`).
Dois fatos bloqueiam a rota:

- **O `G` de E-flex dá índice antigo (P).** Para o `G` construído em
  `c-coord-rota-e.md` §8, `s(ν_G) = i_0 ∈ M_0` (Lema E-α). O caminho
  óbvio — tomar `v = ν_G` — não produz índice novo.
- **Um `s(v)` novo exigiria o impossível visível (P).** Para `s(v)`
  ser novo, `v` teria de satisfazer `(α)_i` para algum `i` novo e
  falsificar `(α)_j` para todo `j ∈ M_0` com `j < i` (na ordem de
  `M[G]`). Os `j` antigos abaixo de `i` formam um corte externo
  (não-codificado em `M_0`); nenhuma construção de tal `v` em `M[G]`
  foi exibida, e nenhuma prova de impossibilidade a partir de
  (S1)–(S4) é visível. O teste `N_s` é **inconclusivo**.

### 5.2 A hipótese (J) não dá alavanca sobre (Q-aut) (P)

(J) (`c-coord-q-compactness.md` §5) quantifica sobre `x* ∈ M_0` e nomes
`N_j ∈ M_0`: existe `x*` tal que, para todo `j`, `[τ_{N_j}] = 1` ou
`code(N_j,x*) ≥ m`. Nada nela fala de `v` externa nem de índice novo:
(J) é uma condição para o Thm 2.1-corrigido se aplicar a um `T_f`
**dado**; (Q-aut) pergunta pela existência de um índice novo
**qualquer**. O `T_f` de (Q-W) viola (J) — e isso esgota o que (J) tem
a dizer aqui. (J) não decide (Q-aut) em nenhum dos dois sentidos.

### 5.3 O gargalo é `D`: Ambiguidade 10 (P)

`(α)_i` é obtido "pelo circuito-projeção PV `D` de `M`" (H1 §1.1) —
`D` é uma função p-tempo fixa em `M_0`, e `(Q-aut)` pergunta pelo valor
de `D(α, i)` para `i` **novo**. Ora:

- **(S1)–(S4) não restringem `D` em índices novos (P).** (S4) diz que
  `D(α,i)` é falsificável para `i ∈ M_0`; é uma afirmação sobre os
  índices antigos. A falsificabilidade de `D(α,i)` para `i` novo é uma
  afirmação `Π^b_2` sobre a extensão (`∀i<m` sobre matriz `Σ^b_1`),
  que não se transfere por `Σ^b_1`-elementaridade de `M[G]` sobre `M_0`.
- **O referee de J1 já registrou o ponto (A).** `J1_referee.md` §C
  (MAJOR-R3): "Para `α` que não é um big-or de `m` blocos, `D(α,i)`
  lê lixo e a implicação falha" — e a correção é o predicado de shape
  `S(α,m)`, cujo conteúdo é o axioma (S2). Mas o shape garante a forma
  de `α`, **não** o valor de `D(α,i)` em `i` novo: os blocos `β_i`
  são elementos de `M_0`; `D(α,i)` para `i` novo é o que o circuito
  computa sobre a entrada nova — um valor determinado pelo circuito,
  não pelos axiomas.
- **Os dois desfechos são ambos compatíveis com os axiomas (P).**
  Se `D(α,i)` devolve, para `i` novo, um disjunto antigo ou `⊥`
  (o comportamento das implementações por varredura, em que o contador
  só assume valores antigos e a busca cai num default falsificável),
  então **(Q-aut) = NÃO**. Se `D(α,i)` devolve `⊤` para algum `i`
  novo, então **(Q-aut) = SIM**. Nenhum axioma decide entre as
  implementações — e o dossiê **não define `D`** além de
  "circuito-projeção PV" (única menção: H1 §1.1).

> **Ambiguidade 10 (nova, (P)).** O comportamento de `D(α,i)` para
> `i < m` em `M[G]` com `i ∉ M_0` não é fixado no dossiê. A resposta
> a (Q-aut) é um fato sobre o circuito `D`, não sobre os axiomas
> (S1)–(S4).

### 5.4 Veredito (Q-aut)

> **Veredito: (Q-aut) permanece ABERTA (C).** Não por falta de `T_f`
> — o `T_f` existe — e sim porque a pergunta, despida da derivação
> quebrada, é uma pergunta sobre `D` em índices novos, e `D` não está
> especificado. A formulação precisa do que falta é: **fixar `D`**
> (exibir o circuito, ou adotar a convenção de codificação de
> [K19]/[Kra98] para a decodificação de sequências), e então computar
> `D(α,i)` nos índices novos. Até lá, (Q-aut) é **subdeterminada**,
> não apenas não-decidida.

---

## 6. Consequências para (A), a extração e a dicotomia

- **(A) (P, reenquadrada).** (A) precisava de no-G/Q-compactness (fechado
  por (Q-W)), (Q-aut) e extração. Com (Q-aut) aberta **e** subdeterminada,
  a extração — "da autologia em índice novo do Cor. 2.2, uma contradição
  sob p-boundedness" (H1 §3.3, ramo (A)) — fica **órfã de premissa**: não
  há autologia de onde extrair. A rota H1 para (C1′) não é "falta só a
  extração"; é "falta a autologia (questão sobre `D`) **e** a extração".
- **Se (Q-aut) = NÃO (C).** A rota H1 para (C1′) morre: sem autologia
  não há o que extrair. (C1′) só se decidiria por outras rotas (R-α, R-β).
- **Se (Q-aut) = SIM (C).** A autologia existe, mas (A) segue precisando
  da extração — gap independente e aberto.
- **Dicotomia N.2/N.3 (C, inalterada).** Nada aqui decide (C1′). O que
  muda é o mapa: D-2 (`c-coord-dicotomia-rota-d.md` §3) dizia que sob
  (C-coord) faltavam "Q-compactness + extração"; a lista correta, após
  (Q-W) e este documento, é "**(Q-aut) + extração**" — e (Q-aut) é uma
  questão sobre `D`, não sobre compactude.

**Próximos passos concretos.**

1. **Fixar `D`:** exibir o circuito-projeção (definição em [K19]/[Kra98]
   ou convenção de codificação de sequências adotada) e computar seu
   valor em índices novos — é o passo que decide (Q-aut).
2. **Extração:** reformular sem o Cor. 2.2 como premissa — o que a
   extração precisaria, dado (Q-aut) SIM, e se há outra fonte de
   autologia.
3. **(D-loc):** inalterada; para o `T_f` de (Q-W) vale vacuamente
   (`c-coord-q-w.md` §6.3).
4. **Correções no dossiê:** Thm 2.1 original (falso, não só lacunar);
   Cor. 2.2 (derivação quebrada); Cor. 1.2 (glosa refutada); D-2/D-3
   (lista de ingredientes); Ambiguidade 10 (registrar `D`).

---

## 7. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-A1 | "Se todo nome é coberto, o Thm 2.1 original é trivialmente aplicável a qualquer `T_f` — e (Q-W) o refuta. Mas (Q-W) usa a convenção operativa de `[τ_N]`; e se a leitura literal for a certa?" | Registrado no caveat do §3 (P): sob a leitura literal, a refutação interna do `T_f` é aberta e o Thm 2.1 volta a ser lacunar. O veredito herda a Ambiguidade 9 — não a esconde. |
| H-A2 | "A trivialidade da cobertura não pode estar certa — H1 a define como hipótese substantiva, e o referee S2/S3 a discutiu." | O referee S2/S3 discutiu a **tipagem** (átomos em `p`, código em `M`) e o **arranjo** da prova, não a vacuidade (P): com (S4) interna, a implicação da definição vale para todo `v`. Ninguém tinha instanciado a definição contra (S4). A trivialidade é o conteúdo novo do §2. |
| H-A3 | "`D(α,i)` para `i` novo tem de ser um disjunto antigo — os blocos são os subfórmulas de `α`, todos em `M_0`." | Não (P): os blocos **são** elementos de `M_0`, mas `D` é um circuito que **computa** sobre a entrada `i`; nada garante que sua saída para entrada nova coincida com um bloco. O referee de J1 (§C) já admite que `D` "lê lixo" fora do formato — e o formato (shape) não cobre índices novos. |
| H-A4 | "Se (Q-aut) é subdeterminada, o documento não decidiu nada — é só um 'depende'." | Decidiu três coisas (P): a derivação do Cor. 2.2 é impossível (§§2–3), a glosa do Cor. 1.2 é falsa (§4.2), e a questão restante é sobre `D`, não sobre compactude (§5.3). "Subdeterminada" é um veredito preciso sobre o estatuto da pergunta, não uma evasão — e vem com o passo que a decide (fixar `D`). |
| H-A5 | "O Cor. 1.2 não precisa da glosa — a afirmação principal segue do no-G." | Correto (P): a afirmação principal sobrevive, e o §4.2 diz isso. O que cai é só a glosa entre parênteses — que, como está escrita, é falsa (testemunha `N_s` + `G` de E-flex). |
| H-A6 | "A variante provada de (Q-aut) (`EF ⊢ Taut((α)_i)`) poderia ser o que H1 realmente precisa — e ela pode valer mesmo que a semântica falhe." | A variante provada é **mais forte** que a semântica (P): se `EF ⊢ Taut((α)_i)`, então nenhum `y ∈ M_0` falsifica `(α)_i` (solidez de EF). Logo SIM-provada ⟹ SIM-semântica; mas a recíproca falha. Decidir a semântica primeiro é a ordem certa — e é ela que está aberta. |

---

## 8. Fontes

`c-coord-q-compactness.md` §§1, 5, 6 (Q-compactness, Cor. 2.2, (Q-aut),
Ambiguidade 8, Thm 2.1-corrigido, (J), (A)/(B)); `c-coord-q-w.md` §§4, 6
(`T_f` de `N_s`, violação de (J), Ambiguidade 9); `c-coord-dicotomia-rota-d.md`
§§2–3 (D-1, D-2, D-3); `c-coord-abertos.md` §§2.3, 3.2–3.3 (obstrução Φ,
lema da transferência, ⟸ refutada); `c-coord-rota-e.md` §8 (E-flex, `i_0`);
`H1_colecao_refutacao.md` §§1.1–1.3, 2.1–2.2, 3.1–3.3 (semente, `D`,
Thm 1.1, Cor. 1.2, Thm 2.1, Cor. 2.2, Prop. 3.1); `J1_referee.md` §§1–2,
§C (F2, MAJOR-R3 — `D(α,i)` lê lixo, predicado de shape); `G2_semente_Fsent.md`
§2.3 (falsificador real); `L1_phi_insatisfativel.md` §3 (L.3′); [K19]
arXiv:2506.20221; [Kra98] §4, Claims 1–2.
