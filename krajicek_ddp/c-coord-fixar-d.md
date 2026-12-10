# Fixar `D` — o circuito-projeção como projeção de lista padrão de [K19]; e por que a fixação não decide (Q-aut)

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "continue com os abertos", fixar `D` (o passo que decidiria (Q-aut)).
**Documentos anteriores:** `c-coord-q-aut.md` (§§1, 5 — (Q-aut), Ambiguidade 10, os dois desfechos condicionais);
`c-coord-q-compactness.md` (§§1, 5 — Cor. 2.2, (Q-aut), Ambiguidade 8, (J));
`c-coord-q-w.md` (§§4, 6 — `T_f` de `N_s`, Ambiguidade 9);
`c-coord-alfa-concreto.md` (§§1–2 — α genérico; não existe α padrão).
**Arquivos do dossiê lidos nesta sessão (cópia preservada, somente leitura):**
`H1_colecao_refutacao.md` §1.1 (única menção de `D`); `F2_versao_finita.md` §0 ((S1)–(S4), (S4) é `Π^b_2`);
`J1_referee.md` §C (MAJOR-R3 — `D(α,i)` lê lixo; predicado de shape; reparo `W`/`Winv`);
`lean4/Gothic_Generators/DDP.lean` (convenção `dget`: acesso total, `⊥` fora do domínio);
`fontes/arxiv_2506.20221v5.html` ([K19] v5 — texto do artigo, verificado por leitura direta);
`INDICE.md` v6.69.
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Regras da casa
respeitadas: taxonomia A/P/C em todo enunciado, referee hostil (§6), nenhum resultado
retraído usado, nenhuma afirmação sobre Lean além da convenção `dget` (lida no arquivo).

---

## 0. Vereditos em uma tabela

| Item | Veredito |
|---|---|
| `D` — definição | **FIXADO (P)** como a projeção de lista padrão de [K19]: `D(α,i) := (α)_i`, `len(α) = m` — ver §1 |
| O default `⊥` fora do domínio | **Não se aplica a índices novos (P)** — índices novos satisfazem `i < m = len(α)`, logo estão *dentro* do domínio — §2.1 |
| (S1)–(S4) restringem `D` em índices novos? | **NÃO (P)** — os quantificadores dos axiomas variam só sobre `M_0` — §2.2 |
| Algum circuito PV pode dar default em índices novos? | **NÃO (P)** — `M_0` não é definível em `M[G]` por fórmula limitada (Lema §2.3) |
| **(Q-aut) com `D` fixado** | **ABERTA (C)** — não decidida pela fixação; virou fato sobre o código `α`, não sobre os axiomas — §3 |
| Ambiguidade 10 | **Respondida quanto à definição (P)**; a abertura restante é re-registrada como **Ambiguidade 11** (valores de `D` em índices novos) — §3.3 |
| (A) e dicotomia N.2/N.3 | **(C), inalteradas** — a extração segue órfã de premissa; a decisão mínima que falta é (K1) vs. (K3) — §§4–5 |

---

## 1. `D` fixado: a projeção de lista padrão de [K19]

### 1.1 O que o dossiê diz — e o que não diz (P)

O dossiê define `D` em **um único lugar**: H1 §1.1 — "`(α)_{code(N,q)}` pelo
circuito-projeção PV `D` de `M` espelhado sobre os `a_s`". Nenhum outro arquivo
do dossiê define `D`, exibe seu circuito, ou fixa seu comportamento fora do
domínio. Busca em todo `krajicek_ddp/` por "circuito-projeção", `D(α` e
"projeção" confirma: a única menção substantiva é H1 §1.1; `J1_referee.md`
§C discute `D(α,i)` apenas para dizer que ele "lê lixo" fora do formato
(ver §1.3). A Ambiguidade 10 (`c-coord-q-aut.md` §5.3) estava correta ao
registrar `D` como não especificado — mas a especificação existe na fonte
primária, e é ela que este documento adota.

### 1.2 A definição em [K19] (A)

[K19] (arXiv:2506.20221, v5 — a versão do dossiê, verificada por leitura
direta da cópia em `fontes/arxiv_2506.20221v5.html`) usa a projeção de
lista padrão em §4, passo (3), e a aplica a `α` no passo (4):

> **Passo (3) (A).** "Na fórmula seguinte, os símbolos `(y)_i` e `(z)_i`
> denotam a i-ésima string na lista codificada por `y`, `z`,
> respectivamente, e `len(y) ≤ |y|` denota o número dessas strings."

> **Passo (4) (A).** Substituindo `x := π` e `y := α` na fórmula `A_Q`,
> obtém-se `φ(r)` — e "o quantificador universal nitidamente limitado
> torna-se `⋀_{i<m}`".

A segunda citação fixa a identificação: o quantificador era
`∀i<len(y)`; após substituir `y := α`, ele vira `⋀_{i<m}`. Logo,
no formalismo do próprio artigo:

> **`len(α) = m` (A).**

E §2 do artigo (A): "`m` é limitado pelo tamanho da fórmula" — o alcance
dos índices é limitado por `|α|`, o que é coerente com `m = len(α)`:
cada disjunto contribui ao menos um símbolo ao código.

### 1.3 A definição fixada (P)

> **Definição D-fixado (P).** `D(α,i) := (α)_i`, a i-ésima string na
> lista codificada por `α`, onde `len(α) = m`. `D` é a função PV
> (símbolo de função de `L_PV`) da projeção de lista padrão de
> [K19]/[Kra95]/[Kra19], aplicada ao código `α` da disjunção disjunta.
> Em particular, `(α)_i` para `i < m` é o i-ésimo disjunto, e o
> comportamento fora do domínio é o default padrão da projeção
> (`(x)_i = 0`, i.e. `⊥` como código de fórmula, para `i ≥ len(x)`).

A identificação é corroborada por duas peças independentes do dossiê:

- **O reparo de J1_referee §C (A).** O reparo do passo 2 do Teorema K
  introduz `W(α,σ)` = big-or p-tempo de `ev((α)_i,σ)` para `i<m(α)` e o
  localizador `Winv` — tratando `(α)_i` como a projeção dada, sem
  redefini-la. O referee já operava com `(α)_i` como projeção de lista;
  este documento apenas a registra como definição.
- **A convenção `dget` do Lean do dossiê (P).** `lean4/Gothic_Generators/DDP.lean`
  define o acesso total `dget α i` = i-ésimo elemento se `i < α.length`,
  senão `Formula.bot` — "desempenha o papel de `α.get i` dos enunciados
  de Krajíček". O dossiê já adota, na sua formalização, acesso total com
  default `⊥` fora do domínio. A definição D-fixado é a versão
  modelo-teórica dessa mesma convenção.

**Registro (P).** Com D-fixado, a frase de H1 §1.1 passa a ter conteúdo
determinado: "`(α)_{code(N,q)}` pelo circuito-projeção PV `D`" significa
"pela projeção de lista padrão `(α)_i`". O que a fixação **não** faz é
decidir (Q-aut) — e é isso que o §2 prova.

---

## 2. Por que fixar `D` não decide (Q-aut) — três lemas

### 2.1 O default `⊥` não se aplica a índices novos (P)

> **Lema (default fora do domínio, (P)).** O default padrão da projeção
> de lista — `(x)_i = 0` (código de `⊥`) para `i ≥ len(x)` — e a
> convenção `dget` do Lean — `⊥` para `i ≥ α.length` — aplicam-se
> somente **fora** do domínio `i < len(x)`.

Um índice novo `i` de (Q-aut) satisfaz `i < m` em `M[G]` **e**
`m = len(α)` (§1.2). Logo `i < len(α)`: o índice novo está **dentro**
do domínio pelo teste de comprimento. O default não se aplica a ele.
A intuição "fora do domínio ⟹ `⊥`" confunde dois "fora" distintos:
fora do comprimento (onde o default vale) e fora de `M_0` (onde nada
vale). Índices novos são o segundo, não o primeiro.

**Corolário (P).** Nem a convenção `dget` do Lean do dossiê decide
(Q-aut): em Lean a lista é finita-padrão e todo `i < length` devolve a
entrada armazenada; o análogo modelo-teórico é exatamente o caso dos
índices novos — entrada armazenada, valor a computar, não default.

### 2.2 Os axiomas (S1)–(S4) não restringem `D` em índices novos (P)

> **Lema (axiomas só falam de índices antigos, (P)).** Nenhum axioma
> de `S` impõe qualquer condição sobre `D(α,i)` para `i ∉ M_0`.

*Prova.* (S2) diz que `α` é a disjunção disjunta `⋁̇_{i<m} α_i` — uma
afirmação sobre o código `α` como elemento de `M_0`. (S4) é
`∀i<m (¬α_i) ∈ SAT` — sentença de `M_0` cujo quantificador varia
sobre `M_0` (F2 §0: (S4) é `Π^b_2`, matriz `Σ^b_1` sob limitador).
(S3) é `π : P ⊢ α`, sobre o código `α`. Nenhum dos axiomas quantifica
sobre elementos de uma extensão, e nenhum menciona `D(α,i)` para
`i ∉ M_0`. Os valores de `D` em índices novos não aparecem em nenhum
axioma — logo nenhum axioma os restringe. ∎

**Observação (P).** Isto é o dual exato do Lema E-α / da cirurgia de
(Q-α_k): lá, os axiomas não forçavam padrão nenhum de falsificadores,
e a prescrição foi **construída**; aqui, os axiomas não forçam valor
nenhum de `D` em índices novos, e o valor é **dado pelo código `α`** —
um fato sobre `α`, não um teorema.

### 2.3 Nenhum circuito PV pode dar default em índices novos (P)

> **Lema (indefinibilidade do modelo-base, (P)).** "`x ∈ M_0`" não é
> definível em `M[G]` por fórmula limitada (`Δ^b_0`) de `L_PV` (com
> parâmetros em `M_0`). Em particular, nenhum circuito PV pode
> distinguir "índice antigo" de "índice novo" e dar default só nos novos.

*Prova.* Suponha `φ(x)` limitada definindo `M_0` em `M[G]`.
`M[G]` é extensão **própria** de `M_0` (há índices novos abaixo de `m`
— é a pressuposição da própria (Q-aut); ver Remark §2.4) e **cofinal**
sobre `M_0` ([Kra98, Thm 4.1] (A), via `c-coord-rota-e.md` §8), e a
extensão é `Σ^b_1`-elementar (A, idem). Tome `b ∈ M[G] ∖ M_0`; por
cofinalidade, há `a ∈ M_0` com `b ≤ a`. Então
`M[G] ⊨ ∃x ≤ a ¬φ(x)` — sentença `Σ^b_1` com parâmetro `a ∈ M_0`.
Por `Σ^b_1`-elementaridade, `M_0 ⊨ ∃x ≤ a ¬φ(x)` — mas em `M_0`,
`φ` vale para todo `x` (define `M_0`), contradição. ∎

**Corolário (P).** Uma estipulação do tipo "`D(α,i) = ⊥` para `i`
novo" **não é implementável como circuito PV**: ela exigiria um teste
p-tempo de "`i ∈ M_0`", que não existe. Qualquer "default em índices
novos" teria de ser uma estipulação **externa** sobre o modelo (uma
hipótese sobre `α` ou sobre `M[G]`), não uma definição de `D` — ver
as convenções (K1)–(K3) no §4.

### 2.4 Remark: o caso em que (Q-aut) é vacuamente NÃO (P)

Se a extensão não introduzisse índices novos abaixo de `m` — isto é,
se `M[G] ∩ [0,m) = M_0 ∩ [0,m)` — então (Q-aut) seria
**vacuamente NÃO**: não haveria `i` novo com o qual testemunhá-la.
Essa é exatamente a condição (F-b') de `F2_versao_finita.md` §1
(`M' ∩ m = M ∩ m`). A (Q-aut) é não-vacua só para extensões que
**adicionam** índices abaixo de `m` — que é o caso da extensão por
forcing `M[G]` (é a pressuposição de H1 Cor. 1.2 e de `c-coord-q-aut.md`
§5.1). O veredito do §3 vale nesse caso, o único interessante.

---

## 3. (Q-aut) reenquadrada: um fato sobre o código `α`

### 3.1 O teorema de não-decisão pela fixação (P)

> **Teorema (a fixação de `D` não decide (Q-aut), (P)).** Com `D`
> fixado como a projeção de lista padrão (§1), a questão (Q-aut) —
> existe `i < m` em `M[G]`, `i ∉ M_0`, com `(α)_i` sem falsificador
> em `M_0`? — **não é decidida** pelos axiomas (S1)–(S4), pela
> definição de `D`, ou por qualquer resultado provado até aqui.

*Prova.* Por §2.1, índices novos estão dentro do domínio: `D(α,i)`
é a entrada armazenada da lista codificada por `α`, não um default.
Por §2.2, os axiomas não restringem essas entradas: (S4) quantifica
só sobre `M_0`. Por §2.3, nenhum circuito PV poderia impor um
comportamento distinto nos índices novos. Logo o valor de `D(α,i)`
para `i` novo é o que a projeção fixa computa a partir do código
`α` — um fato contingente sobre `α`, não um teorema. Nada no
material decide se alguma dessas entradas é uma tautologia (ou
não-falsificável em `M_0`). ∎

### 3.2 Os dois desfechos seguem compatíveis (P/C)

- **(Q-aut) = NÃO não é descartado (P).** Nada impede que todas as
  entradas novas sejam falsificáveis em `M_0` — por exemplo, se o
  código `α` armazenar nelas disjuntos antigos ou `⊥`. Nenhum axioma,
  nenhum resultado anterior e nenhuma propriedade da projeção exclui
  isso.
- **(Q-aut) = SIM não é descartado (P).** Nada impede que alguma
  entrada nova seja `⊤` (ou outra fórmula sem falsificador em `M_0`):
  a entrada é uma string armazenada no código `α`; (S2)–(S4) não
  dizem nada sobre ela; e a tautologia global (S3) de `α` é compatível
  com qualquer valor individual de disjunto novo (a disjunção sobre
  todos os `i < m`, incluindo os novos, continua tautologia qualquer
  que seja o valor de um deles — um disjunto `⊤` só ajuda).
- **A independência plena (dois modelos) é trabalho aberto (C).**
  Exibir dois modelos de `S` (ou dois códigos `α` satisfazendo
  (S1)–(S4)) — um com (Q-aut) = SIM, outro com (Q-aut) = NÃO —
  exigiria construir os códigos com controle sobre as entradas novas
  (via liberdade da codificação β / da construção por CRT, que ajusta
  o código só aos índices antigos). Não é feito aqui; o que está
  provado (P) é a não-determinação pelos axiomas, não a independência
  modelo-teórica completa.

### 3.3 Ambiguidade 10 → Ambiguidade 11 (P)

> **Ambiguidade 10 — RESPONDIDA quanto à definição (P).** `D` está
> fixado: é a projeção de lista padrão `(α)_i` com `len(α) = m`
> (§1). A pergunta "o que é `D`?" não está mais aberta.

> **Ambiguidade 11 (nova, (P)).** Os valores de `D(α,i)` para
> `i < m` em `M[G]` com `i ∉ M_0` — as entradas novas da lista
> codificada por `α` — não são determinados pelos axiomas (S1)–(S4)
> nem pela definição de `D`. São fatos sobre o código `α` no modelo
> `M_0` dado. (Q-aut) é a pergunta por esses valores.

Isto é um avanço de precisão, não um fracasso da fixação: a abertura
foi localizada exatamente — saiu da definição de `D` (agora fixada) e
foi para o código `α` (onde ela de fato vive).

---

## 4. A decisão mínima de convenção que falta — (K1) vs. (K3)

Fixar `D` não decidiu (Q-aut). Para decidí-la, o dossiê precisa de
**uma** estipulação adicional — e ela é uma decisão, não um teorema.
As candidatas:

### (K1) Hipótese de mansidão de `α` (C, proposta)

> **(K1).** Estipular, como hipótese sobre o modelo `M_0` (no
> espírito da Condition 1 — cf. Q4), que a extensão `M[G]` preserva
> (S4): para todo `i < m` em `M[G]`, `(¬(α)_i) ∈ SAT` em `M[G]`
> com falsificador em `M_0` — i.e., toda entrada nova é falsificável
> em `M_0`.

- **Implicação (P, condicional a K1): (Q-aut) = NÃO.** Direto da
  definição: se toda entrada nova tem falsificador em `M_0`, nenhuma
  autologia em índice novo existe.
- **Custo (P).** (K1) é uma hipótese substantiva sobre o modelo — é
  exatamente a condição (F-sent) de `F2_versao_finita.md` §1 para
  (S4) (`M' ⊨ (8)`). Não é gratuita: (S4) é `Π^b_2` e não se transfere
  por `Σ^b_1`-elementaridade; adotar (K1) é assumir o que (F-sent)
  pediria. E (K1) mata a rota H1 para (C1′): sem autologia, não há o
  que extrair — a decisão de (C1′) ficaria só por R-α/R-β.
- **Status.** Decisão para Euzébio; não adotada neste documento.

### (K2) Projeção guardada — rejeitada como definição de `D` (P)

> **(K2).** Redefinir `(α)_i := ⊥` para `i ∉ M_0`.

- **Implicação:** (Q-aut) = NÃO por decreto.
- **Rejeição (P).** (K2) não é implementável como circuito PV (§2.3:
  exigiria testar "`i ∈ M_0`"), e quebra a identificação `D = (α)_i`
  de [K19] (§1.2). Como estipulação externa sobre o modelo, (K2)
  colapsa em (K1) — com a desvantagem de disfarçar uma hipótese sobre
  o modelo como definição de função. Não recomendada.

### (K3) Aceitar (Q-aut) como fato sobre `α`, por modelo (C, proposta — default)

> **(K3).** Nenhuma estipulação nova: (Q-aut) fica **aberta (C)** como
> pergunta sobre o código `α` no modelo dado — a ser decidida por
> modelo (exibindo `α` concreto, ou provando a existência de um
> modelo com cada desfecho), não por convenção.

- **Implicação (P):** (A) segue precisando de (Q-aut) como hipótese
  explícita (se SIM) — ou de outra fonte de autologia — e a extração
  segue órfã até lá. Nenhuma rota morre por decreto; nenhuma avança
  por decreto.
- **Status.** É o default honesto: não inventa hipótese nem mata rota.
  Recomendada até que Euzébio decida adotar (K1).

**O que este documento decide (P):** `D` está fixado (§1); (K1)/(K3)
são apresentadas, não adotadas — a escolha é de Euzébio.

---

## 5. Consequências para (A), a extração e a dicotomia

- **(A) (P, reenquadrada).** (A) precisava de no-G/Q-compactness
  (fechado por (Q-W)), (Q-aut) e extração. Com `D` fixado e (Q-aut)
  reenquadrada como fato sobre `α`, a extração segue **órfã de
  premissa**: não há autologia de onde extrair. A lista de gaps
  continua "(Q-aut) + extração" — agora com (Q-aut) precisamente
  localizada (Ambiguidade 11) e com a decisão (K1)/(K3) pendente.
- **Se (K1) for adotada (C).** (Q-aut) = NÃO; a rota H1 para (C1′)
  morre; (C1′) só se decidiria por R-α/R-β. A extração torna-se
  irrelevante para a dicotomia (não há autologia para extrair).
- **Se (K3) for mantida (C).** (Q-aut) segue aberta por modelo; (A)
  precisa dela como hipótese explícita; a extração deve ser
  reformulada sem o Cor. 2.2 como premissa (próximo passo registrado
  em `c-coord-q-aut.md` §6).
- **Dicotomia N.2/N.3 (C, inalterada).** Nada aqui decide (C1′). O que
  muda é o mapa: o passo "fixar `D`" está cumprido (definição
  D-fixado), e o próximo passo de (Q-aut) é a decisão (K1)/(K3) — ou
  a construção de modelos com cada desfecho.
- **(D-loc) (C, inalterada).** A forma local de (C-coord) não depende
  de `D` em índices novos (seus nomes são de um `T_f` dado, com
  índices em `M_0`).

---

## 6. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-D1 | "Se `D` é a projeção padrão, então `D(α,i)` para `i` novo é a entrada armazenada — e as entradas armazenadas são os `α_j`. Logo (Q-aut) = NÃO." | Não (P): as entradas armazenadas **para índices antigos** são os `α_j`; para índices novos, a "entrada armazenada" é o que a projeção computa a partir do código — e o código não foi construído com nenhuma promessa sobre índices novos. A lista, como objeto de `M_0`, tem entradas só nos índices de `M_0`; estendê-la a índices novos é computação, não leitura de promessa. |
| H-D2 | "O default `⊥` do `dget` deveria valer para índices novos — são 'fora do domínio' no sentido relevante." | Não (P): o domínio do `dget` é `i < length`, e índices novos satisfazem `i < m = length`. "Fora de `M_0`" não é "fora do domínio" (§2.1). Confundir os dois é o erro que este documento desfaz. |
| H-D3 | "O Lema §2.3 prova demais: se `M_0` não é definível, então nada sobre índices novos pode ser decidido — e (Q-aut) seria indecidível em princípio, não só aberta." | Não (P): o lema barra apenas **circuitos PV** de distinguirem antigo/novo. (Q-aut) pode ser decidida por outros meios — exibindo o código `α` concreto (fatos aritméticos sobre ele), ou adotando a hipótese (K1) sobre o modelo. O lema barra o atalho por definição de `D`, não a questão. |
| H-D4 | "Fixar `D` sem decidir (Q-aut) é não decidir nada — o documento devolve a pergunta." | Decidiu três coisas (P): `D` é a projeção padrão (§1, com evidência textual de [K19]); o default não se aplica a índices novos (§2.1); nenhum circuito PV pode impor comportamento neles (§2.3). A abertura restante foi localizada exatamente (Ambiguidade 11) e reduzida a uma decisão explícita, (K1)/(K3). "Fato sobre `α`" é um veredito preciso sobre o estatuto da pergunta, não uma evasão. |
| H-D5 | "A Ambiguidade 11 é só a 10 renomeada — nada mudou." | Mudou o conteúdo (P): a 10 era "o que é `D`?" (definição ausente); a 11 é "quais são os valores da projeção **fixada** em índices novos?" (fato sobre o código). A primeira se resolve por definição; a segunda, só por construção de modelo ou hipótese. Confundí-las é o que mantinha o passo "fixar `D`" parecendo decisivo quando não era. |
| H-D6 | "E se `α` for construído de modo que as entradas novas sejam `⊥` — a cirurgia de (Q-α_k) não dá isso?" | Não diretamente (P): a cirurgia de (Q-α_k) modifica disjuntos **antigos** (prescreve valores em átomos); as entradas novas são determinadas pelo código resultante, e a cirurgia não as controla — controlá-las exigiria computar a projeção em índices que não estão em `M_0`, o que a construção, feita dentro de `M_0`, não faz. É trabalho aberto (C), não consequência da cirurgia. |

---

## 7. Fontes

`c-coord-q-aut.md` §§1, 5–6 ((Q-aut), Ambiguidade 10, próximos passos);
`c-coord-q-compactness.md` §§1, 5 (Cor. 2.2, (Q-aut), Ambiguidade 8, (J));
`c-coord-q-w.md` §§4, 6 (`T_f` de `N_s`, Ambiguidade 9);
`c-coord-alfa-concreto.md` (§§1–2 — α genérico);
`c-coord-q-alfa-k.md` (cirurgia do átomo fresco — o paralelo metodológico do §2.2);
`H1_colecao_refutacao.md` §1.1 (única menção de `D`), §2.1–2.2 ("coberto", Thm 2.1);
`F2_versao_finita.md` §0 ((S1)–(S4); (S4) é `Π^b_2`; (F-b'), (F-sent));
`J1_referee.md` §C (MAJOR-R3 — `D(α,i)` lê lixo; shape `S(α,m)`; reparo `W`/`Winv`);
`lean4/Gothic_Generators/DDP.lean` (`dget`: acesso total, `⊥` fora do domínio);
`G1_log_forcing.md` / `c-coord-rota-e.md` §8 ([Kra98, Thm 4.1]: `M[G]` cofinal, `Σ^b_1`-elementar);
[K19] arXiv:2506.20221 v5, §2 ("`m` é limitado pelo tamanho da fórmula"), §4 passos (3)–(4)
(projeção de lista `(y)_i`, `len(y)`; substituição `y := α`, quantificador vira `⋀_{i<m}`);
[Kra98] §4, Claims 1–2, Thm 4.1.
