# N.2/N.3 direto — testando (K1): mansidão de α, o genérico que falsifica tudo, e o que decide (C1′)

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "faça N.2/N.3", trabalhando a dicotomia diretamente.
**Documentos anteriores:** `c-coord-fixar-d.md` (§§2–5 — `D` fixado, (K1)/(K3), Ambiguidade 11);
`c-coord-q-aut.md` (§§1, 5–6 — (Q-aut), Ambiguidade 10, extração órfã);
`c-coord-dicotomia-rota-d.md` (§§1–3 — D-1, D-2, D-3, (D-loc));
`c-coord-abertos.md` (§§3.2–3.3, §4.1 — transferência, ⟸ refutada, N.2/N.3);
`c-coord-q-w.md` (§§2–4, 6 — `N_s`, `T_f`, (Q-W), M.1, M.2);
`c-coord-q-compactness.md` (§§2, 5–6 — Q-equiv, (J), (A)/(B));
`c-coord-rota-e.md` (§8 — E-flex, poset `B(p)`, Claims 1–2, `Σ^b_1`-elementaridade).
**Arquivos do dossiê lidos nesta sessão (cópia preservada, somente leitura):**
`M_canto_adversarial.md` §§1–3 (M.0, M.1, M.2, M.4); `H1_colecao_refutacao.md` §§1–3;
`N1_refutacao_interna_CN_s.md` §§0, 3–4; `AGENTS.md` do repositório (taxonomia A/P/C,
referee hostil; a rotina de varredura pequalnp não foi executada — fora do escopo
desta tarefa de documento, só leitura).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Regras da casa
respeitadas: taxonomia A/P/C em todo enunciado, referee hostil (§6), nenhum resultado
retraído usado, nenhuma afirmação sobre Lean.

---

## 0. Vereditos em uma tabela

| Item | Veredito |
|---|---|
| **(K1) ⟺ (Q-aut) = NÃO** (módulo alcançabilidade) | **Teorema K-equiv (P)** — (K1) não é hipótese independente; é (Q-aut) reescrita — §2 |
| **(K1) testada pelos três casos** | **NÃO decidida (P)** — transferência, G de E-flex e `T_f` de (Q-W) são todos silenciosos na parte nova — §3 |
| **Lema (tautologia na extensão) (P, novo)** | `M[G] ⊨ Taut(α)` para todo `G` universal — via M.1 + `Σ^b_1`-elementaridade — §3.3 |
| **Teorema G0 (P, novo)** | Existe `G` universal falsificando **todos** os disjuntos antigos; seu `s(ν_G)` é **novo** e `ν_G` satisfaz `(α)_{s(ν_G)}` — §3.3 |
| **Correção ao lema da transferência (P)** | O alcance provado é `i ∈ M_0`; a refutação de ⟸ vale para `G` com `s(ν_G) ∈ M_0` (o de E-flex) — o teorema permanece — §3.1 |
| **(Q-reach) (C, nova)** | Todo índice novo é alcançável como `code(N,v)`? Condicional ao nome-identidade — §2.3 |
| **N.2/N.3, (C1′)** | **(C), inalteradas** — a decisão (K1)/(K3) é a bifurcação, não a decisão — §§4–5 |

---

## 1. N.2/N.3 e (C1′) — enunciados exatos e o estado depois de hoje

Trabalha-se em `M_0 ⊨ T_S` (`T_PV` + (S1)–(S4)), escopo R1/`q`-total.
`Taut(α) := ⋀_v (eval(v,α)=1)` é a sentença **fechada** (big-and interno sobre
as `2^{at(α)}` atribuições).

> **Teorema N.1 (P, N1 §3).** `M_0 ⊨ EF ⊢ σ_s ⟺ M_0 ⊨ EF ⊢ Taut(α)`,
> onde `σ_s := δ_{N_s} ∧ ¬τ_{N_s}`.

> **Dicotomia N.2 (P, N1 §4).** Em todo `M_0 ⊨ T_S`, um dos dois:
> **(α)** `M_0 ⊨ EF ⊢ Taut(α)` — `{C_{N_s}}` **tem** refutação EF interna;
> **(β)** `M_0 ⊨ EF ⊬ Taut(α)` — **hipótese (C1′) (C)** — `{C_{N_s}}` **não
> tem** refutação interna (2ª instância genuína de não-compactude).

> **N.3 (C, N1 §4).** Ambos os chifres consistentes com `T_S` ao que tudo
> indica; nenhum decidido. Residuais: **R-α** — construir `M_0 ⊨ T_S` com
> (C1′) (omitting types; ultrapoderes excluídos, I1 A.7/B.2); **R-β** —
> comprimir `π : P ⊢ α` (aberta) para EF, relação com `EF ⊢ Taut(α)`
> **indeterminada** (sem estritude em nenhuma direção).

Decidir a dicotomia = decidir (C1′) — uma pergunta de **provabilidade
interna** de `Taut(α)` por EF em `M_0`. É sobre derivações em `M_0`, não
sobre extensões genéricas `M[G]`.

### 1.1 O estado depois de todos os resultados de hoje (P)

| Resultado de hoje | Efeito sobre a dicotomia |
|---|---|
| E1 nos quatro quadrantes (C-coord) | (C-coord) global é falsa; rota D só sobrevive local (D-loc) |
| Q-compactness provada ((Q-W), `T_f` de `N_s`) | Primeiro gap de (A) fecha; no-G provado via Q-equiv; (B) refutada |
| (Q-aut) aberta como fato sobre o código `α` (Ambiguidade 11) | Segundo gap de (A) localizado; extração órfã de premissa |
| `D` fixado como projeção de lista | Ambiguidade 10 respondida quanto à definição; (Q-aut) não decidida |
| Thm 2.1 de H1 falso; Cor. 2.2 quebrado; glosa do Cor. 1.2 refutada | A derivação da autologia está morta; (Q-aut) é questão independente |

**O que falta para (C1′):** (Q-aut) + extração (rota H1, condicional) — ou
R-α / R-β (rotas independentes). Nada disto foi decidido hoje. O trabalho
deste documento é testar (K1) — a decisão pendente de `c-coord-fixar-d.md`
§4 — e dizer se ela move alguma coisa.

---

## 2. (K1) precisada — e o Teorema K-equiv

### 2.1 O enunciado (P, `c-coord-fixar-d.md` §4)

> **(K1) — hipótese de mansidão de `α` (C, proposta).** Estipular, como
> hipótese sobre o modelo `M_0` (no espírito da Condition 1 — cf. Q4),
> que a extensão `M[G]` preserva (S4): para todo `i < m` em `M[G]`,
> `(¬(α)_i) ∈ SAT` em `M[G]` **com falsificador em `M_0`** — i.e., toda
> entrada nova é falsificável em `M_0`.

Leitura adotada aqui (P): (K1) é exigida para **a** extensão `M[G]` em
discussão, qualquer que seja o `G` universal — o falsificador tem de
estar em `M_0`, logo independe de `G`; só o índice `i` depende da
extensão. A parte de (K1) sobre índices **antigos** (`i ∈ M_0`) já é
teorema — é o lema da transferência (§3.1). O conteúdo de (K1) é
inteiramente a parte sobre índices **novos**.

### 2.2 Teorema K-equiv (P)

> **Teorema K-equiv (P).** (K1) ⟹ (Q-aut) = NÃO. E (Q-aut) = NÃO ⟺ (K1)
> vale para todos os índices novos **alcançáveis**. A equivalência plena
> (K1) ⟺ ¬(Q-aut) é condicional a (Q-reach) (§2.3).

*Prova.* (Q-aut) (`c-coord-q-aut.md` §1) pergunta: existe `N` e `v`
externa com `i = code(N,v) ∉ M_0`, `i < m`, tais que `(α)_i` não tem
falsificador em `M_0`? Se (K1) vale, então em particular para esse `i`
— que é um índice novo — `(α)_i` tem falsificador em `M_0`; logo
(Q-aut) = NÃO. Reciprocamente, (Q-aut) = NÃO diz exatamente que todo
índice novo **alcançável** (isto é, da forma `code(N,v)` para algum nome
`N` e alguma `v` externa) tem falsificador em `M_0` — que é (K1)
restrita aos índices alcançáveis. A diferença entre (K1) plena e
¬(Q-aut) é, portanto, exatamente a pergunta se há índices novos
**inalcançáveis**. ∎

**Corolário (P).** (K1) **não é uma hipótese independente** de (Q-aut):
é a mesma pergunta em roupas semânticas. "Testar (K1)" = "testar
(Q-aut)" (módulo alcançabilidade). Em particular, (K1) não pode ser
decidida por nenhum argumento que não decidisse (Q-aut) — e (Q-aut) é
um fato sobre o código `α` (Ambiguidade 11), não um teorema dos axiomas.

### 2.3 (Q-reach) — a questão da alcançabilidade (C, nova)

> **Questão (Q-reach) (C).** Todo índice novo `i < m` (numa extensão
> `M[G]` dada) é alcançável — isto é, existe nome `N ∈ Names_M(p)` e
> atribuição externa `v ∈ M[G]` com `code(N,v) = i`?

**Argumento condicional (P, condicional à premissa).** *Se* existir um
nome com `⌈log2 m⌉` circuitos de bit independentes — o nome-identidade
`N_id = ⟨a_1,…,a_ℓ⟩` com `ℓ = ⌈log2 m⌉`, cujos circuitos são os próprios
átomos — *então* todo `i < m` novo é alcançável: dado `i ∈ M[G]`, a
atribuição `v` com `v(a_j) = bit_j(i)` para `j < ℓ` e `0` no resto é
definível em `M[G]` a partir de `i` (extração de bits é PV), logo
`v ∈ M[G]`, e `code(N_id, v) = i` (o número codificado pelos bits é `i`,
pois `i < m < 2^ℓ`).

**Caveat (P).** A premissa não está estabelecida: o número de átomos
disponíveis `|at(α)|` versus `⌈log2 m⌉` não é controlado no dossiê
(`m ≤ |α|` por [K19] §2 (A), mas `|at(α)|` pode ser pequeno — os
disjuntos podem reutilizar poucos átomos). E a alcançabilidade via um
genérico **de outra extensão** não conta: `v` tem de estar na **mesma**
`M[G]` onde `i` vive (a formulação de (Q-aut) exige `v` externa na
extensão em discussão) — o argumento acima respeita isso, definindo `v`
dentro de `M[G]` a partir de `i`. Sem a premissa dos átomos, (Q-reach)
fica **aberta (C)** — e com ela a equivalência plena do Teorema K-equiv.

**Observação (P).** O caso mais fácil já é teorema: o índice novo do
Teorema G0 (§3.3) **é** alcançável — é `s(ν_{G_0}) = code(N_s, ν_{G_0})`,
com o nome `N_s` e a atribuição externa `ν_{G_0}`. A questão é se
*todo* índice novo o é.

---

## 3. Testando (K1) — os três casos

### 3.1 Teste 1 — o lema da transferência: (K1) nos índices antigos; silêncio nos novos

> **Lema (transferência, (P), `c-coord-abertos.md` §3.2).** Para todo
> `i < m`, `M[G] ⊨ (¬(α)_i) ∈ SAT`, para todo `G` universal, em todo
> `M_0 ⊨ T_S`. *Prova:* (S4) em `M_0` dá `y_i ∈ M_0` com
> `Fals(y_i, α_i) = 1`; o espelho `y_i^*` está em `M_0 ⊆ M[G]` e
> falsifica `(α)_i`.

**Correção de alcance (P, nova).** A prova usa (S4) **em `M_0`**, que dá
`y_i` só para `i ∈ M_0`. O alcance **provado** do lema é, portanto,
`i ∈ M_0` — o enunciado "para todo `i < m`" em `c-coord-abertos.md`
§3.2 deve ser lido com `i ∈ M_0`. Para `i` **novo**, a conclusão do
lema — `(α)_i` falsificável em `M[G]` com testemunha em `M_0` — é
**exatamente** (K1) para esse `i`: não é dada pelo lema, é a pergunta.

**Consequência para a refutação de ⟸ (P).** A prova de
`c-coord-abertos.md` §3.3 toma "`G` universal qualquer" e
`i := ν_G(N_s) = s(ν_G)`, aplicando o lema a esse `i`. Isso só é
válido quando `s(ν_G) ∈ M_0` — o que **não** vale para todo `G`
(o Teorema G0, §3.3, exibe `G` com `s(ν_G)` novo). A prova fica
**restrita** aos `G` com `s(ν_G) ∈ M_0` — o que **basta**: o `G` de
E-flex tem `s(ν_G) = i_0 ∈ M_0` (Lema E-α), e um só testemunho
refuta ⟸. **O teorema (⟸ falsa) permanece (P);** a sua prova deve ser
lida com o `G` de E-flex como testemunha, não com "`G` qualquer".
Registrado aqui como correção de precisão, não retração.

**Veredito do teste 1 (P).** A transferência **confirma (K1) nos
índices antigos** e é **silenciosa nos novos**. A fronteira do lema
*é* a fronteira de (K1): o lema termina onde (K1) começa.

### 3.2 Teste 2 — o G de E-flex: índice antigo por construção; silêncio nos novos

O `G` de E-flex (`c-coord-rota-e.md` §8) satisfaz `s(ν_G) = i_0 ∈ M_0`
(Lema E-α: `i_0` é um índice **de `M_0`** com `α_{i_0}` satisfazível).
O índice realizado é antigo **por construção** — a semente
`T = {¬α_j : j < i_0} ∪ {α_{i_0}}` só menciona índices de `M_0`.

**Veredito do teste 2 (P).** O G de E-flex **não testa** a parte nova
de (K1): ele nunca produz um índice novo, logo nunca pergunta por um
falsificador em `M_0` de um disjunto novo. O teste que faltava é
exatamente o inverso — um genérico que **force** um índice novo — e é
o Teorema G0 (§3.3).

### 3.3 Teste 2′ — o genérico que falsifica tudo (novo): Teorema G0

O teste 2 pede o seu dual: em vez de forçar `s(ν_G) = i_0` antigo,
force `ν_G` a falsificar **todos** os disjuntos antigos. O que acontece?

> **Lema G-tudo-falso (P).** Existe `G` universal com
> `ν_G(α_j) = 0` para todo `j ∈ M_0`, `j < m`.

*Prova.* O filtro em `B(p)` gerado por `{[¬α_j] : j ∈ M_0, j < m}` é
próprio: todo subconjunto **padrão-finito** é satisfazível — colagem
de falsificadores (S4) sobre os índices do subconjunto, por (S2)
(disjunção) + localidade — exatamente o argumento de
`c-coord-rota-e.md` §8.3 (a resolução da Ambiguidade 7: "finito" =
padrão-finito). Claims 1–2 ([Kra98] (A), via `c-coord-rota-e.md` §8)
estendem o filtro a um ultrafiltro `G` com `ν_G = 1` em todos os
`[¬α_j]` e nas constantes-1 — logo `G` é universal e falsifica todos
os disjuntos antigos. ∎

> **Lema (tautologia na extensão, (P)).** Para todo `G` universal,
> `M[G] ⊨ Taut(α)` — isto é, toda atribuição `w ∈ M[G]` satisfaz algum
> disjunto `(α)_i`, `i < m` em `M[G]`.

*Prova.* Suponha `w ∈ M[G]` com `eval(w, α) = 0`. Então
`M[G] ⊨ ∃v eval(v, α) = 0` — sentença `Σ^b_1` com parâmetro `α ∈ M_0`
(a testemunha é `w↾at(α)`; `eval` é PV; o quantificador é limitado
por `|v| ≤ |α|`). Por `Σ^b_1`-elementaridade de `M[G]` sobre `M_0`
([Kra98, Thm 4.1] (A), via `c-coord-rota-e.md` §8),
`M_0 ⊨ ∃v eval(v, α) = 0` — contradizendo M.1
(`M_canto_adversarial.md` §1 (P): `∀v ∃i<m ¬Fals(v, α_i)` — nenhum
falsificador global, via Teorema K). Logo nenhuma `w ∈ M[G]` falsifica
`α`. ∎

> **Teorema G0 (P).** Seja `G_0` como no Lema G-tudo-falso. Então
> `s(ν_{G_0})` é um índice **novo** `i*` e `ν_{G_0}` satisfaz
> `(α)_{i*}`.

*Prova.* `ν_{G_0}` falsifica todos os `(α)_j` antigos. Se não
satisfizesse **nenhum** disjunto, então `eval(ν_{G_0}↾at(α), α) = 0`
em `M[G_0]` — contradizendo o Lema (tautologia na extensão). Logo
algum disjunto é satisfeito; o menor deles é `s(ν_{G_0})`, e é novo
pois todos os antigos são falsificados. ∎

**O que o Teorema G0 dá — e o que não dá (P).** Ele dá um índice novo
**satisfeito** em `M[G]` — satisfatibilidade na extensão. (K1) pergunta
pelo dual: um **falsificador em `M_0`** desse disjunto novo. Satisfazer
em `M[G]` não é falsificar em `M_0`, e nada no argumento produz o
falsificador: o espelho de `ν_{G_0}↾at((α)_{i*})` é uma atribuição
**parcial em `M[G_0]`**, não em `M_0` — espelhar de volta exigiria
desfazer a projeção num índice que não está em `M_0` (a mesma barreira
de `c-coord-fixar-d.md` §2.3: `M_0` não é definível). **Veredito do
teste 2′ (P):** o Teorema G0 é o teste mais afiado disponível — e
mesmo ele é **silencioso sobre (K1)**: ele exibe o índice novo, não o
seu falsificador.

**Corolário (P).** Nenhum genérico universal falsifica `α` na extensão
— é o conteúdo do Lema (tautologia na extensão). Em particular, o
"caso (b)" (genérico falsificando todos os disjuntos, antigos e novos)
é **impossível**, não apenas não-construído: ele contradiria M.1 via
elementaridade. Isto fecha uma pergunta que o documento de E-flex
deixou em aberto (`c-coord-rota-e.md` §8.5, sub-questão do `i_0`
padrão, na direção dual): falsificar tudo o que é antigo **força**
satisfazer algo novo.

### 3.4 Teste 3 — o `T_f` de (Q-W): silêncio sobre (K1)

O `T_f = {δ_{N_s} → τ_{N_s}}` de `c-coord-q-w.md` §4 refuta por M.2 +
Lema δ (`[δ_{N_s}] = 1`, `[τ_{N_s}] = 0` em `B(p)`). Nenhum dos dois
ingredientes menciona índices novos: `W_{N_s} = ∅` é sobre `q ∈ M_0`,
e a prova de `δ` é um invariante de laço sobre o código `α` em `M_0`.
(D-loc) para este `T_f` vale vacuamente (`c-coord-q-w.md` §6.3).

**Veredito do teste 3 (P, por inspeção).** O `T_f` de (Q-W) é
**silencioso sobre (K1)**: a sua refutação não usa — nem produz —
nenhum fato sobre disjuntos novos. Q-compactness SIM não arrasta (K1)
em nenhum dos dois sentidos.

### 3.5 Veredito geral sobre (K1)

> **Veredito (P).** (K1) **não é decidida** pelos três casos de teste:
> a transferência cobre só os índices antigos; o G de E-flex só
> realiza índice antigo; o Teorema G0 exibe um índice novo satisfeito,
> não o seu falsificador; o `T_f` de (Q-W) não toca em índices novos.
> (K1) vale, falha, ou é independente dos axiomas? **Nenhum dos três:**
> (K1) é **equivalente (módulo (Q-reach)) a (Q-aut) = NÃO** (Teorema
> K-equiv) — e (Q-aut) é um **fato sobre o código `α`** (Ambiguidade
> 11), não um teorema nem uma refutação dos axiomas. A independência
> plena (dois modelos, um com (K1) e outro sem) segue **aberta (C)** —
> exigiria construir os códigos com controle sobre as entradas novas
> (`c-coord-fixar-d.md` §3.2).

**O que isto faz com a decisão (K1)/(K3) (P).** A decisão continua
sendo uma **decisão de Euzébio**, não um teorema — mas agora com o
conteúdo preciso: adotar (K1) **é** adotar (Q-aut) = NÃO (módulo
(Q-reach)); manter (K3) **é** deixar (Q-aut) aberta por modelo. Nenhum
dos três testes dá razão nova para um lado ou outro; o que os testes
dão é a garantia de que **nada no material de hoje decide a questão**
— a decisão é honesta nos dois sentidos.

---

## 4. O que isto faz com N.2/N.3 — a bifurcação

### 4.1 Se (K1) for adotada: a rota H1 morre; sobra R-α

Adotar (K1) dá (Q-aut) = NÃO (Teorema K-equiv). Sem autologia em índice
novo, **não há o que extrair** — a extração, já órfã de premissa
(`c-coord-q-aut.md` §6), perde também a esperança de premissa. A rota
H1 para (C1′) **morre** (P, condicional a K1): (A) precisava de (Q-aut)
+ extração, e o primeiro termo é falso. Resta:

- **R-α (C):** construir `M_0 ⊨ T_S` com (C1′) — a única rota que
  decide (C1′) exibindo o chifre (β). Não é afetada por (K1): a
  construção é sobre modelos-base, não sobre extensões genéricas.
- **R-β (C):** comprimir `π` para EF — relação com (C1′) indeterminada;
  não decide (C1′) diretamente em nenhum dos dois sentidos.

### 4.2 Se (K3) for mantida: a rota H1 vive condicionalmente

Manter (K3) deixa (Q-aut) aberta por modelo. A rota H1 sobrevive
**condicionalmente** a dois abertos: (Q-aut) SIM (um fato sobre o
código `α` no modelo dado — a ser exibido por construção de modelo
com entrada nova tautológica) **e** a extração reformulada sem o Cor.
2.2 como premissa (`c-coord-q-aut.md` §6, passo 2). Nenhum dos dois
está decidido; a lista de gaps de (A) continua "(Q-aut) + extração".

### 4.3 Veredito: N.2/N.3 segue aberta (C)

> **Veredito (P).** N.2/N.3 **não se decide** neste passo. O trabalho
> de (K1) **estreita o mapa** sem decidir (C1′): mostra que a decisão
> (K1)/(K3) *é* a decisão sobre (Q-aut) (módulo (Q-reach)), que o
> Teorema G0 é o teste mais afiado disponível e mesmo assim não decide,
> e que a fronteira exata entre o provado e o aberto passa pela
> alcançabilidade (Q-reach). A dicotomia fica (C) — com a bifurcação
> explícita: (K1) ⟹ só R-α/R-β; (K3) ⟹ H1 vive condicionalmente.

---

## 5. O que decidiria (C1′) — e o próximo passo concreto

| Rota | O que decidiria | Estado |
|---|---|---|
| **R-α** | Exibir `M_0 ⊨ T_S` com (C1′) — decide o chifre (β) diretamente | (C); auditoria `B(p)`/padrão-finito de N3 §2.4 pendente |
| **Exibir `EF ⊢ Taut(α)`** | Decidiria o chifre (α) diretamente | Sem rota atual (C) — nenhuma construção visível |
| **H1 condicional** | (Q-aut) SIM (fato sobre `α`) + extração reformulada | (C) + (C); depende da decisão (K1)/(K3) |
| **R-β** | Comprimir `π` para EF | (C); relação com (C1′) indeterminada — não decide diretamente |
| **Teorema G0** | Nada sobre (C1′) | (P) — satisfatibilidade na extensão ≠ provabilidade EF em `M_0`; nenhuma rota visível de G0 a (C1′) (por inspeção) |

**Onde o argumento trava, exatamente (P).** Em dois pontos, e só neles:
1. **(Q-aut) como fato sobre `α`** (Ambiguidade 11): nenhum argumento
   de hoje decide se alguma entrada nova de `D(α,·)` é tautológica —
   e (K1) é essa mesma pergunta (Teorema K-equiv).
2. **(Q-reach)**: sem ela, nem a equivalência (K1) ⟺ ¬(Q-aut) é exata
   — a decisão (K1)/(K3) carrega essa ressalva.

**Próximo passo concreto (P).** **(Q-reach):** decidir se todo índice
novo é alcançável como `code(N,v)` — o passo que torna exato o
Teorema K-equiv e fecha a análise de (K1). O argumento condicional
do §2.3 reduz (Q-reach) a uma pergunta concreta e verificável:
**existe um nome com `⌈log2 m⌉` circuitos de bit independentes?**
Depois dele: a extração reformulada (condicional a (Q-aut) SIM) e a
auditoria de R-α.

---

## 6. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-K1 | "O Teorema K-equiv é trivial — (K1) foi definida para ser ¬(Q-aut)." | Não (P): (K1) foi definida em `c-coord-fixar-d.md` §4 como preservação de (S4) na extensão — uma propriedade de `M[G]` — e (Q-aut) como existência de índice novo sem falsificador. A equivalência passa pela transferência nos índices antigos e pela noção de alcançabilidade; a diferença (índices inalcançáveis) é real e virou a questão (Q-reach). Não é definicional. |
| H-K2 | "O Lema (tautologia na extensão) não pode estar certo — E-flex constrói `G` com `ν_G(α_j)=0` para `j < i_0`; estendendo, `ν_G` falsificaria tudo." | Não (P): E-flex falsifica só os `j < i_0` (padrão-finitos, em `M_0`); o Lema G-tudo-falso falsifica todos os **antigos** — e o Teorema G0 mostra que isso **força** satisfazer um **novo**. "Falsificar tudo" é impossível exatamente pelo lema; a prova é M.1 + elementaridade, não intuição. |
| H-K3 | "A elementaridade `Σ^b_1` não se aplica — `∃v eval(v,α)=0` quantifica sobre atribuições, que não são números limitados." | Não (P): atribuições são strings de comprimento `\|at(α)\| ≤ \|α|`; `∃v` é limitado por um termo em `α`, e `eval` é PV — a fórmula é `Σ^b_1(α)`. A testemunha em `M[G]` é `w↾at(α)`, que está em `M[G]`. A elementaridade é (A) de [Kra98, Thm 4.1] via `c-coord-rota-e.md` §8. |
| H-K4 | "A correção ao lema da transferência invalida a refutação de ⟸ — o teorema cai." | Não (P): a correção restringe a **prova** (vale para `G` com `s(ν_G) ∈ M_0`), não o **teorema**: o `G` de E-flex tem `s(ν_G) = i_0 ∈ M_0` e basta como testemunha. ⟸ continua refutada; o que cai é a frase "`G` universal qualquer" na prova. |
| H-K5 | "O Teorema G0 decide (K1) — o índice novo é satisfeito, logo não é tautologia, logo tem falsificador em `M_0`?" | Não (P): "satisfeito por `ν_{G_0}` em `M[G_0]`" não implica "falsificável em `M_0`". Um falsificador em `M_0` teria de ser uma atribuição **de `M_0`**; `ν_{G_0}` é externa. A confusão é entre satisfatibilidade na extensão e falsificabilidade na base — o documento as distingue explicitamente. |
| H-K6 | "Se (K1) é só (Q-aut) reescrita, este documento não decidiu nada." | Decidiu quatro coisas (P): a equivalência precisa (K-equiv) com a ressalva (Q-reach); o Lema (tautologia na extensão); o Teorema G0 (o teste mais afiado, com o caso (b) provado impossível); e a correção de alcance do lema da transferência. "Reescrita com fronteiras exatas" é o conteúdo — e é o que torna a decisão (K1)/(K3) uma escolha informada, não um palpite. |
| H-K7 | "A extração reformulada poderia usar o Teorema G0 como premissa em vez da autologia." | Não visível (P): G0 dá um índice novo **satisfeito**; a extração precisa de uma **autologia** (um disjunto sem falsificador) para derivar contradição sob p-boundedness. Satisfatibilidade é o oposto do que a extração consome. Nenhuma ponte visível — registrado como ausência, não como impossibilidade provada. |

---

## 7. Fontes

`c-coord-fixar-d.md` §§1–5 ((K1)/(K2)/(K3), Ambiguidade 11, `D` fixado);
`c-coord-q-aut.md` §§1, 5–6 ((Q-aut), Ambiguidade 10, extração órfã);
`c-coord-dicotomia-rota-d.md` §§1–3, 6 (D-1, D-2, D-3, (D-loc));
`c-coord-abertos.md` §§3.2–3.6, §4.1 (transferência, ⟸, N.2/N.3);
`c-coord-q-w.md` §§2–4, 6 (`N_s`, Lema δ, `T_f`, M.1, M.2, Ambiguidade 9);
`c-coord-q-compactness.md` §§2, 5–6 (Q-equiv, (J), (A)/(B));
`c-coord-rota-e.md` §8 (E-flex, `B(p)`, filtro próprio, Claims 1–2,
`Σ^b_1`-elementaridade, `i_0`); `M_canto_adversarial.md` §§1–3 (M.0, M.1,
M.2, M.4); `H1_colecao_refutacao.md` §§1–3; `N1_refutacao_interna_CN_s.md`
§§0, 3–4; `N2_residuals_RA_RB.md` §§0–7; `F2_versao_finita.md` §0
((S1)–(S4), (F-sent)); [K19] arXiv:2506.20221; [Kra98] §4, Claims 1–2,
Thm 4.1; Kra95 cap. 4 (tradução Paris–Wilkie–Cook, citada em q-w §3.1).
