# (C-coord) — ataque via forcing (rota B) e contraexemplo (rota E)

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — atacar (C-coord)^tot via forcing (rota B) **e** via contraexemplo (rota E). A rota (D), assumir (C-coord) como hipótese explícita, fica **descartada por enquanto**.
**Fontes:** `q1-plano-fechamento.md` §§1–8; `R1_LEMA_INVARIANCIA_COORD.md` §§1–5; Kra95 §4.2, p. 25; Kra95 §9.4, Teo. 9.4.2, p. 175 (errata do autor de 17/07/2025: a extensão também é modelo de `V^1_1`); Kra19 §1.1, p. 12; [K19] arXiv:2506.20221.
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Nenhum teorema novo é afirmado aqui sem marcação.

---

## 0. O que está fixado (recapitulação curta)

- **(C-coord)^tot.** Para todo `M_0 ⊨ T_S`, todo `G` universal em `B(p)` e todo nome `N ∈ Names_M(p)`:
  `(ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1) ⟹ ∃q ∈ M (q total ∧ Fals(q, (α)_{code(N,q)}) = 1 ∧ code(N,q) = ν_G(N))`, com a igualdade avaliada em `M[G]`.
- **¬(C-coord).** Existe `M_0 ⊨ T_S`, existe `G` universal e existe `N` tais que `ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1 ∧ ∀q ∈ M ((q codifica atribuição ∧ Fals(q, (α)_{code(N,q)}) = 1) ⟹ code(N,q) ≠ ν_G(N))`.
- **R1*** decide 5 das 6 células da tabela 3×2; a célula aberta é merge parcial × nomes não-padrão. **M.2:** `τ_{N_s} ≡ 0` sob `q` total, em todo `M_0 ⊨ T_S`. **K-FP′:** ponto fixo total para nomes padrão.
- **Rota D descartada:** (C-coord) não será assumida; tem de ser **provada** (B) ou **refutada** (E).

---

## 1. Correção prévia — o que o forcing pode e não pode fazer (P)

O ponto central, que a formulação anterior da rota (B) deixava impreciso:

> **A testemunha `q` tem de estar em `M`. A restrição da atribuição genérica aos átomos de `N` está em `M[G]`, não em `M`.**

Logo o forcing **não pode "construir a testemunha"**: ele só pode **selecionar `G`**. A formulação do plano (§4.3 — "o `q` testemunha pode ser tomado como a restrição genérica") fica **corrigida aqui**: a restrição genérica não é um disjuncto de `τ_N` nem um elemento de `M`; o que o forcing pode fazer é escolher `G` de modo que **algum `q ∈ M` já existente** tenha o índice certo.

**Consequências (P):**

1. **B é um argumento de seleção/densidade, não de construção de testemunha.** O trabalho de B é mostrar que o genérico pode (ou deve) "acertar" um índice-testemunha já existente em `M`.
2. Isso **enfraquece o alvo de B, e é bom para B**: (C-coord) não exige que o genérico testemunhe (plano §8.4, item 4) — só que *algum* `q ∈ M` testemunhe com o índice certo.
3. A desanalogia com Kra95 Teo. 9.4.2 (ver §2.5) é exatamente esta: o Teo. 9.4.2 produz testemunhas **na extensão**, e (C-coord) as exige **no modelo-base**.

---

## 2. Rota B — forcing

### 2.1 As definições que B precisa (P — definições, não teoremas)

Fixe `M_0 ⊨ T_S` e `N = ⟨C_1,…,C_ℓ⟩ ∈ Names_M(p)`.

> **Conjunto de índices-testemunha.**
> `W_N := { i < m : ∃q ∈ M (q total ∧ code(N,q) = i ∧ Fals(q, (α)_i) = 1) }`.
> Interno (definível em `M`). Sob R1, `ν_G(τ_N) = 1 ⟺ W_N ≠ ∅` — sob R1 os disjunctos são condições fechadas em `M`, e `τ_N ≡ 1` sse algum disjuncto é verdadeiro em `M`.

> **Valores satisfazíveis do nome.**
> `S_N := { i < m : ⋀_{j<ℓ} (C_j ↔ bit_j(i)) é satisfazível }`, i.e., existe atribuição aos átomos de `p` realizando `N = i`. Interno. Para todo `G` universal, `ν_G(N) ∈ S_N` (a avaliação genérica, restrita aos átomos relevantes, é uma tal atribuição).

> **Valores realizáveis por genérico universal.**
> `S_N^univ := { i ∈ S_N : existe G universal (EF-fechado, com as constantes-1, M[G] ⊨ PV, cofinal, Σ^b_1-elementar) com ν_G(N) = i }`.
> Subconjunto de `S_N`; a inclusão pode ser própria — e é exatamente o conteúdo dos lemas B-L1/B-L3 abaixo.

### 2.2 A redução central sob R1 (P, por lógica elementar a partir das definições)

> **Teorema (redução, (P)).** Sob R1, para `N` fixo, (C-coord)^tot vale para `N` (isto é, para todo `G` universal) **⟺ `W_N = ∅` ou `W_N ⊇ S_N^univ`**.
>
> *Prova (esboço).* (⟹) Se existe `i ∈ S_N^univ ∖ W_N` com `W_N ≠ ∅`, tome `G` universal com `ν_G(N) = i`. Então `ν_G(δ_N) = 1` (pois `i < m`), `ν_G(τ_N) = 1` (pois `W_N ≠ ∅`), mas todo testemunho tem índice em `W_N`, logo `≠ i` — violando (C-coord). (⟸) Se `W_N ⊇ S_N^univ`, todo `G` tem `ν_G(N) ∈ S_N^univ ⊆ W_N`, logo existe `q` testemunhando com o índice certo; se `W_N = ∅`, o antecedente de (C-coord) é falso. ∎

**Corolário (P).** Sob R1, a rota B reduz-se ao **lema de cobertura**: `W_N ⊇ S_N^univ` (ou `W_N = ∅`), para todo `N`. O forcing desaparece do enunciado — resta combinatória em `M` mais o lema de realizabilidade (`S_N^univ = S_N`?).

**Atenção.** A redução vale **sob R1**. Sob a alternativa-total, `τ_N` depende de `v` e o conjunto-testemunha depende de `G`; ver §2.5 (B-L1-alt).

### 2.3 O caso padrão — B-std (C)

Se `N` é padrão no sentido forte (ℓ padrão, circuitos padrão — **a verificar** contra `J2` §2: a noção de "padrão" do dossiê é `R(N) ⊆ m`, e a equivalência com "ℓ padrão e circuitos padrão" precisa ser checada), então `ν_G(N)` é padrão, `S_N` é padrão-finito, e `W_N` também é padrão-finito (pois `code(N,q)` depende só de padrão-muitos bits de `q`). Nesse caso a cobertura `W_N ⊇ S_N` é, em princípio, uma verificação finita.

Mas K-FP′ **não** entrega a cobertura: ela dá **um** testemunho `q*` com índice `i*` — a cobertura exige testemunhos para **todo** valor satisfazível `i`. A pergunta a verificar contra a construção de K-FP′ (`J2` §2) é:

> **Conjectura de cobertura padrão (C).** Para `N` padrão, `W_N ⊇ S_N` (ou `W_N = ∅`). Isto é: a colagem dos falsificadores `g_i` sobre os `D_i` produz testemunhas para todos os valores satisfazíveis do nome, não só para um.

**Status:** (C). É o primeiro alvo concreto de B — e, se for falsa, a sua falsidade **é** o contraexemplo da rota E no alcance padrão (ver §4.1).

### 2.4 O teorema-alvo de B em geral

Três níveis, do mais fraco ao mais forte:

| Alvo | Enunciado | Para que serve |
|---|---|---|
| **(B-alvo-fraco)** | Para cada `N`, existe `G` universal satisfazendo (C-coord) para `N` | Insuficiente para H1 (ver abaixo) |
| **(B-alvo-forte)** | Existe **um único** `G` universal satisfazendo (C-coord) para **todo** `N ∈ Names_M(p)` simultaneamente | O que o passo (2) do no-G precisa, se o `G` da prova for esse |
| **(B-alvo-total)** | (C-coord)^tot como enunciado universal (todo `M_0`, todo `G`, todo `N`) | O mais forte; equivale à cobertura para todo `N` em todo `M_0` (via §2.2) |

**O que H1 precisa (P).** O passo (2) do no-G usa **um** `G` específico (o da construção de [Kra98]) e nomes `N` arbitrários (nomes canônicos para `i ∈ M[G]`). Logo o mínimo necessário é que o `G` construído pela prova possa ser tomado satisfazendo (C-coord) para todos os `N` — isto é, (B-alvo-forte) para o `G` da prova, obtido refinando a construção com os conjuntos densos de coordenação. **Se B só entregar o alvo fraco (um `G` por `N`), a prova de H1 precisa ser reestruturada** — um `G` diferente por `N` não serve, porque o argumento usa um único `G`.

### 2.5 A construção de forcing — o que seria preciso

**Poset.** As condições são aproximações finitas: atribuições parciais finitas aos átomos de `p` (ou, no formalismo de Kra95 §9.4, conjuntos finitos consistentes de fórmulas). O filtro genérico `G` encontra os conjuntos densos usuais (universalidade, fecho-EF, constantes-1) — como em [Kra98, Teo. 4.1] e Kra95 Teo. 9.4.1 — **mais** o conjunto denso de coordenação.

**O conjunto denso de coordenação (para `N` fixo).**

> `D_hit^N := { s : ∃i' ∈ W_N, s ⊩ ν_G(N) = i' }` — condições que já forçam o nome a um índice-testemunha.

Os lemas que B precisa:

- **(B-L1) Densidade (C).** `D_hit^N` é denso: toda condição `s` estende-se a uma condição em `D_hit^N`. Equivalente: para toda atribuição parcial `s`, existe `i' ∈ W_N` ainda forçável a partir de `s` (i.e., `⋀_j (C_j ↔ bit_j(i'))` consistente com `s`).
- **(B-L2) Codificabilidade em `M` (P, módulo a definibilidade de `W_N`).** `D_hit^N` é codificado em `M`: `W_N` é interno, logo a união interna sobre `i' ∈ W_N` é interna — o genérico pode ser construído encontrando-o.
- **(B-L3) Compatibilidade com universalidade (P, a verificar).** Forçar `N = i'` não conflita com o fecho-EF. Argumento: fórmulas EF-provadas em `M` são tautologias, verdadeiras sob toda atribuição; logo nenhuma condição consistente as contradiz, e forçar um valor satisfazível do nome é compatível com encontrar todas as tautologias. O ponto a verificar é que "EF-provável em `M`" = tautologia no sentido relevante (EF é completo para tautologias — fato padrão; checar a forma exata em Kra95/Kra19).
- **(B-L4) Uniformidade sobre `N` (C).** Um único `G` para todos os `N`: a família `{D_hit^N : N ∈ Names_M(p)}` é interna; encontrar um filtro que encontre todos os seus membros exige que a construção do genérico em [Kra98] admita acrescentar internamente-muitos conjuntos densos. Verificar.
- **(B-L1-alt) Sob a alternativa-total (C).** O conjunto-testemunha depende de `G`; o denso precisa ser conjunto: `{ s : ∃q (s ⊩ "disjuncto de q dispara" ∧ s ⊩ N = code(N,q)) }`. Exige independência entre os átomos que disparam o disjuncto e os que determinam `N` — ver obstáculo (B4).

**A desanalogia com Kra95 Teo. 9.4.2 (P).** O Teo. 9.4.2 constrói uma extensão `(M',X')` onde `¬τ̃` é satisfazível, e o Claim 4 dá uma atribuição satisfazendo `¬τ̃` — mas essa atribuição vive **na extensão** `(M',X')`, não em `M`. (C-coord) exige a testemunha **em `M`**. Logo o Teo. 9.4.2 **não fornece o mecanismo de B**; fornece apenas o padrão de construção (forcing + extensão elementar) e a garantia de que extensões com as propriedades certas existem. **B precisa de um argumento novo, não de uma aplicação do 9.4.2.**

### 2.6 Obstáculos concretos de B

- **(B1) A densidade pode ser falsa.** Se `W_N` é pequeno (ex.: unitário `{i'}`) e alguma condição `s` já força `N ≠ i'` (ex.: `s` decide um átomo que fixa um circuito `C_j` no bit errado), então `D_hit^N` não é denso abaixo de `s` — e nenhum genérico estendendo `s` coordena. Pior: se os circuitos de `N` são rígidos (ex.: `N` constante, ou `C_1 = C_2` com bits exigidos distintos), `S_N^univ` pode ser unitário e disjunto de `W_N`.
- **(B2) Rigidez de `N_s`.** O seletor `N_s` foi desenhado para ser adversarial (`code(N_s,q) = s(q)` mau para `q`); seus circuitos presumivelmente codificam rigidez — a flexibilidade que B precisa é exatamente o que M.2 explora. Verificar a flexibilidade de `N_s` é o passo 3 dos próximos passos (§5).
- **(B3) O alvo forte é estritamente mais difícil que o fraco;** H1 precisa do forte (ou de reestruturação da prova) — ver §2.4.
- **(B4) Sob a alternativa-total, a coordenação é conjunta** (disjuncto + nome) e pode haver conflito entre os átomos envolvidos — a independência precisa ser provada, não assumida.
- **(B5) Transferência do poset.** Os lemas de densidade são enunciados para atribuições parciais finitas; o poset exato de [Kra98, Teo. 4.1] precisa ser re-checado — se as condições forem objetos diferentes (variáveis aleatórias), `D_hit` precisa ser redefinido. Verificação bibliográfica pendente.
- **(B6) Mesmo com B vencendo, a direção `⟸` do "Sentido" continua aberta** (plano §8.4, item 5), e a célula merge/não-padrão continua aberta — B prova (C-coord)^tot, que é sobre `q` total; nada diz sobre `q` parcial.

### 2.7 O que B entregaria se vencer (C)

- **(B-alvo-total):** o passo (2) do no-G passa; M.2/N.1 firmes no alcance total (não só R1*); Q1-b respondida "total" no sentido que importa; a direção `⟹` do "Sentido" vale.
- **Só (B-std):** coordenação no alcance padrão; o não-padrão continua aberto — R1* ganha a coordenação, mas o dossiê continua com a célula não-padrão em aberto.

---

## 3. Rota E — contraexemplo

### 3.1 A negação exata

- **¬(C-coord)^tot:** existe `M_0 ⊨ T_S`, existe `G` universal e existe `N ∈ Names_M(p)` tais que `ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1 ∧ ∀q ∈ M ((q total ∧ Fals(q, (α)_{code(N,q)}) = 1) ⟹ code(N,q) ≠ ν_G(N))`.
- **Sob R1, com as definições da §2.1 (P, pela redução §2.2):** ¬(C-coord)^tot para `N` ⟺ `W_N ≠ ∅ ∧ ν_G(N) ∉ W_N` (para algum `G` universal) ⟺ `W_N ≠ ∅ ∧ S_N^univ ⊄ W_N`.
- **¬(C-coord)^par:** a mesma forma com `q` parcial — **mal-formada até fixar `Fals_par`** (§3.3).

### 3.2 `N_s` não testemunha ¬(C-coord)^tot (P) — correção de um mal-entendido

M.2 prova `τ_{N_s} ≡ 0` sob `q` total, em todo `M_0 ⊨ T_S`. Logo, para `N = N_s`, o antecedente `ν_G(τ_{N_s}) = 1` é **falso para todo `G`**. Portanto **`N_s` NÃO pode testemunhar ¬(C-coord)^tot**: a negação exige o antecedente verdadeiro.

O que o plano diz (§2.2, Passo 4) é que `N_s` é candidato a contraexemplo do **lema de invariância universal** — não de (C-coord)^tot. Manter a distinção:

> **Invariância** (`τ_N = τ_N^tot`) **≠ coordenação** ((C-coord)). `N_s` refuta (ou ameaça) a primeira sob merge; não toca a segunda sob total.

**Consequência:** um contraexemplo a (C-coord)^tot precisa de **outro nome `N`**, com `W_N ≠ ∅` (antecedente verdadeiro) e `ν_G(N) ∉ W_N` — ver §3.4.

### 3.3 `N_s` sob merge: ¬(C-coord)^par (C) — o candidato genuíno, com pré-requisito

Sob merge, o trap **pode abrir**: `τ_{N_s}(v) = 1` para algum `v` (tabela, célula merge/não-padrão, aberta). Então o antecedente pode valer — mas a sentença ¬(C-coord)^par exige `Fals(q, ·)` para `q` parcial, que **não existe** (ambiguidade 2 do plano §8.4).

**Pré-requisito definicional (passo 1 de §5): fixar `Fals_par`.** Duas candidatas:

- **(a) `Fals_par^∀(q, φ) = 1` ⟺ toda extensão total `q' ⊇ q` falsifica `φ`.** (Semântica forte: `q` já decide a falsificação.)
- **(b) `Fals_par^∃(q, φ) = 1` ⟺ existe extensão total `q' ⊇ q` falsificando `φ`.** (Semântica fraca.)

Sob (a), abrir o trap fica mais difícil (o disjuncto exige decisão); sob (b), mais fácil. **A escolha muda o conteúdo de ¬(C-coord)^par** — registrar qual foi usada em qualquer tentativa. (C)

**Esboço da construção (sob (b), a versão fraca — (C)):** tomar `v` com `τ_{N_s}(v) = 1` (trap aberto, `M` §2 ressalva); o disjuncto que dispara tem testemunha `q` parcial com índice `i' = code(N_s, q)`; mostrar que `i' ≠ ν_G(N_s)` — o índice é mau para `q ⊗ v`, mas o falsificador avaliado é `q`; o valor genérico do nome `ν_G(N_s)` é determinado pelos bits genéricos nos circuitos de `N_s`, independentes (a verificar) dos átomos que fazem o disjuncto disparar. Falta verificar: (i) a existência de `v` com o trap aberto (é a lacuna de `M` §6 — não provada, só "pode abrir"); (ii) a independência acima; (iii) que `ν_G(N_s) < m` (δ — plausível: M.2 dá `δ ≡ 1` sob total; sob merge, a verificar).

Além disso: sob merge, `σ_s` pode ser **falsa** (`N1` §5.1) — o que afeta N.1, não (C-coord) diretamente, mas mostra que o regime merge é globalmente instável: um contraexemplo a (C-coord)^par viria acompanhado do colapso do escopo de N.1.

### 3.4 A construção por evitação para ¬(C-coord)^tot (C) — o caminho principal de E

**Ingredientes:** um modelo `M_0 ⊨ T_S`; um nome `N` com `W_N ≠ ∅` e `W_N ⊊ S_N^univ`; um `G` universal com `ν_G(N) ∈ S_N^univ ∖ W_N`.

**Por que é o caminho principal:** não precisa de `N_s` nem de semântica parcial; trabalha só com `q` total e com a redução §2.2/§3.1. É um problema de existência de um nome com conjunto-testemunha **próprio**.

**Esboço:**

1. Escolher `N` com circuitos flexíveis (`S_N` grande) mas testemunhas escassas (`W_N` pequeno). O candidato natural é um nome cujos circuitos `C_j` são "independentes" (cada valor `i < m` satisfazível) mas cuja fórmula `(α)_i` só é falsificável para poucos `i` — ex.: `(α)_i` é tautologia para a maioria dos `i`, de modo que `W_N` é pequeno por razões internas a `α`, não ao nome.
2. Forçar `G` com `ν_G(N) = i ∉ W_N` — possível se `i ∈ S_N^univ` (flexibilidade + compatibilidade, os mesmos lemas B-L1/B-L3, usados agora para **evitar** em vez de acertar).
3. Verificar o checklist §3.5.

**Nota:** a evitação usa o mesmo maquinário de forcing que B, mas com um alvo **existencial** (um `i`, um `G`) em vez de universal — estritamente mais barato. Se a evitação for impossível por um motivo estrutural (ex.: `W_N ⊇ S_N` sempre), esse motivo **é** o lema de cobertura de B — ver §4.

### 3.5 Checklist para um contraexemplo genuíno (o que falta verificar)

- **(E-i)** `M_0 ⊨ T_S` exibido (ou construído) com o `N` em questão; `N ∈ Names_M(p)` com ℓ e circuitos explícitos.
- **(E-ii)** `W_N ≠ ∅` verificado em `M_0` (exibir `q` total testemunha) **e** `W_N ⊊ S_N^univ` (exibir `i ∈ S_N^univ ∖ W_N`, com a satisfazibilidade de `i` verificada).
- **(E-iii)** `G` universal exibido com `ν_G(N) = i`: `G` EF-fechado, com constantes-1, `M[G] ⊨ PV`, cofinal, `Σ^b_1`-elementar — ou construído pela construção de [Kra98] refinada com o denso de evitação `D_avoid^N := { s : ∃i ∈ S_N ∖ W_N, s ⊩ N = i }` (densidade a verificar).
- **(E-iv)** `ν_G(δ_N) = 1` (`i < m` — imediato se `i < m`).
- **(E-v)** `ν_G(τ_N) = 1`: sob R1, segue de `W_N ≠ ∅` (interno); sob a alternativa-total, verificar que o disjuncto dispara sob `ν_G` (depende de `G` — verificar após fixar `G`).
- **(E-vi)** Todos os testemunhos têm índice `≠ i`: sob R1, segue de `i ∉ W_N` (interno, independente de `G`); sob a alternativa-total, verificar que nenhum disjuncto com índice `i` dispara sob `ν_G`.
- **(E-vii) Referee hostil interno.** O contraexemplo precisa sobreviver à pergunta "e se o `q` testemunha for outro, com índice `i`?" — a resposta é a definição de `W_N` (todos os testemunhos estão em `W_N` por definição). A vulnerabilidade real está em (E-ii): o cálculo de `W_N` precisa ser **completo** (todos os `q`), não amostral. O ponto mais caro: mostrar que nenhum outro `q` testemunha — ex.: `(α)_i` é tautologia para `i ∉ W_N`, um fato sobre `α` verificável por EF quando vale, mas cuja negação (existência de falsificador) é o cerne.

### 3.6 O que E entregaria se vencer (C)

- **¬(C-coord)^tot (via evitação):** a direção `⟹` do "Sentido" falha para algum `N` → R1, como enunciada, **não pode ser a semântica pretendida sem coordenação adicional** → Q1 respondida **negativamente** no alcance não-padrão (e possivelmente no padrão, se o `N` for padrão — a construção dirá). Consequência para o dossiê: o passo (2) do no-G passa a precisar de (C-coord) como hipótese explícita (a rota D **ressurge como reparo**, não como assunção gratuita) ou de restrição do alcance; N.1 fica condicional a (C-coord) fora do alcance padrão.
- **¬(C-coord)^par via `N_s`:** a leitura merge fica **refutada** como semântica de `τ_N` → Q1-b respondida "total" **por eliminação** no alcance não-padrão; R1* sai fortalecida (a única leitura restante é a total).
- E **não** decide a direção `⟸` do "Sentido" nem N.2/N.3, R-α, R-β, H-χ.

---

## 4. Compatibilidade e ordem de ataque

### 4.1 Exclusão mútua como desfechos, compatibilidade como programas

(C-coord)^tot é um enunciado universal; B tenta prová-lo, E tenta refutá-lo **no mesmo escopo**. Como **desfechos**, no máximo um vence — para o mesmo escopo (mesmo `N`, mesma leitura).

Mas os escopos podem **partir**: B pode vencer para nomes padrão (B-std) enquanto E vence para nomes não-padrão (evitação com `N` não-padrão). Esse é o **cenário de convergência (C)**: (C-coord) vale **exatamente no alcance de R1\*** — coordenação onde K-FP′ vive, falha onde M.2 vive. Seria um fechamento limpo: R1* vira teorema com a coordenação incluída no padrão, e o não-padrão fica caracterizado pela falha de coordenação.

Como **programas de pesquisa**, B e E são complementares: ambos precisam da mesma infraestrutura diagnóstica (§4.3).

### 4.2 Por que atacar E primeiro (P — juízo de prioridade, não teorema)

1. **Custo lógico.** Refutar um universal custa **um** exemplo; prová-lo custa **todos** os casos. E precisa de um `N`, um `M_0`, um `G`; B precisa de todos.
2. **E é diagnóstico de B.** Se a evitação falhar por um motivo estrutural, o motivo **é** o lema de cobertura que B precisa. Trabalho em E nunca é perdido — ou encontra o contraexemplo, ou produz o lema de B.
3. **B exige maquinaria nova** (densos de coordenação, uniformidade, transferência de poset) com lemas de densidade que parecem falsos em geral (B1: rigidez). E usa o mesmo maquinário em modo existencial, mais barato.
4. **Um contraexemplo é um resultado fechado e publicável por si** (negativo): "o Sentido falha; a semântica pretendida não pode ser R1 sem coordenação". Uma tentativa de B que emperra nos lemas de densidade não fecha nada.

### 4.3 Infraestrutura comum (os primeiros passos são os mesmos)

- Calcular `W_N` e `S_N` para nomes de teste (`N_s`; um nome padrão concreto).
- Lema da flexibilidade: quais valores de `N` são forçáveis (`S_N^univ` vs `S_N`).
- Compatibilidade do forcing de um valor prescrito com universalidade (B-L3 / E-iii).
- Fixar `Fals_par` (só para a variante `N_s`/merge de E).

---

## 5. Próximos passos ordenados

| # | Passo | Natureza | Depende de | Critério de aceite |
|---|---|---|---|---|
| **1** | Fixar `Fals_par`: escolher entre as candidatas (a) `∀` e (b) `∃` (§3.3) como definição de trabalho e registrar a escolha | Definição | Nada | ¬(C-coord)^par fica bem-formada |
| **2** | Calcular `W_{N_s}` sob total (esperado: `∅`, por M.2 — verificar) e `W_N`, `S_N` para um nome padrão de teste (ex.: o nome canônico mais simples de `J2`) | (P) | `J2`, `M` | Conjuntos exibidos com prova de completude (não amostral) |
| **3** | Lema da flexibilidade para `N_s` e para o nome padrão: `S^univ = S`? | (C) | Passo 2 | Para cada `i` satisfazível, exibir `G` universal com `ν_G(N) = i`, ou exibir a obstrução |
| **4** | Tentativa de evitação (E2): `N` com `W_N ⊊ S^univ`; `G` com `ν_G(N) ∉ W_N`; checklist §3.5 | (C) | Passos 2–3 | Contraexemplo genuíno, ou obstrução documentada |
| **5** | Se 4 falhar por cobertura: formular o lema de cobertura e tentar B-std (§2.3) | (C) | Passo 4 | Cobertura provada para nomes padrão, ou refutada |
| **6** | Referee hostil interno deste documento e dos passos 1–5 | Sempre | — | Nenhuma objeção sem resposta registrada |
| **7** | Registrar como frente **DD16** (proposta) no `INDICE` e adendo no `RELATORIO_CONSOLIDADO`; nada no GitHub até aprovação de Euzébio | Documentação | Passos 1–6 | — |
| **8** | Lean: formalizar o modelo de brinquedo (toy) da evitação — ver §6 | (P) | Passo 4 | Lema combinatório provado em Lean |
| **9** | Só depois: forcing geral uniforme (B-alvo-forte) para nomes não-padrão | (C) | Passos 5–8 | Densidade + uniformidade provadas, ou obstrução documentada |

---

## 6. Formalização em Lean 4 — o que cabe e o que não cabe

**Cabe:** o modelo de brinquedo — `p` finito (padrão-finito), circuitos explícitos, `N` explícito, `W_N` e `S_N` computáveis por decisão finita; o lema "se `W ⊊ S` então existe atribuição com valor do nome fora de `W`". É combinatória finita, formalizável com `Finset`/`Decidable`, sem Mathlib pesado. Arquivo proposto: `lean4/CcoordToy.lean` (novo). **Valor:** âncora formal das definições e sanity check da evitação; não prova nada sobre `M_0`/`M[G]`.

**Não cabe (agora):** o forcing, a universalidade de `G`, `M[G]`, `Σ^b_1`-elementaridade — fora do alcance da formalização piloto (que cobre só K-FP′ + M.0/M.5 no fragmento padrão). Não tentar.

**Status:** (C) — proposta, não iniciada.

---

## 7. O que este documento não faz

- Não assume (C-coord) — rota D descartada por decisão de Euzébio, 10/12/2026.
- Não contata Krajíček (decisão de 01/12/2026).
- Não prova nem refuta (C-coord): formula os alvos, os lemas e os obstáculos, e ordena o ataque.
- Não fecha N.2/N.3, R-α, R-β, H-χ, Q-compactness ou o Teorema 4.

---

## 8. Fontes

`q1-plano-fechamento.md` §§1–8; `R1_LEMA_INVARIANCIA_COORD.md` §§1–5; Kra95 §4.2, p. 25; Kra95 §9.4, Teo. 9.4.2, p. 175, com errata de 17/07/2025; Kra19 §1.1, p. 12; [K19] arXiv:2506.20221.
