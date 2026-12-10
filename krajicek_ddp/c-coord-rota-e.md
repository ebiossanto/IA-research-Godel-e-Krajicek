# Rota E — contraexemplo à (C-coord): progresso

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — atacar (C-coord) via forcing (B) **e** via contraexemplo (E), começando por E.
**Documento anterior:** `c-coord-forcing-contraexemplo.md` (§3 rota E, checklist E-i–E-vii, §§5–6 próximos passos).
**Fontes do dossiê (cópia local, somente leitura):** `q1-plano-fechamento.md` §§1–8;
`R1_LEMA_INVARIANCIA_COORD.md` §§1–5; `H1_colecao_refutacao.md` §1.1–§2;
`J2_ponto_fixo.md` §§1–3; `M_canto_adversarial.md` §§1–3; `N1_refutacao_interna_CN_s.md` §5.1;
`F2_versao_finita.md` §0 (axiomas (S1)–(S4)); `G2_semente_Fsent.md` §1.1.
**Fontes externas:** Kra95 §4.2 p. 25; Kra19 §1.1 p. 12, cap. 5 pp. 96–98; Kra95 cap. 12 §12.4;
[K19] arXiv:2506.20221.
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura. Nenhum teorema novo é
afirmado aqui sem marcação.

---

## 0. O alvo, sem ambiguidade

**¬(C-coord)^tot.** Existe `M_0 ⊨ T_S`, existe `G` universal e existe `N ∈ Names_M(p)` tais que:

```
ν_G(δ_N) = 1  ∧  ν_G(τ_N) = 1
  ∧  ∀q ∈ M ( ( q total ∧ Fals(q, (α)_{code(N,q)}) = 1 ) ⟹ code(N,q) ≠ ν_G(N) )
```

**Redução (P)** (`c-coord-forcing-contraexemplo.md` §2.2/§3.1, sob R1): para `N` fixo,
¬(C-coord)^tot para `N` ⟺ `W_N ≠ ∅ ∧ S_N^univ ⊄ W_N`, onde

- `W_N := { i < m : ∃q ∈ M (q total ∧ code(N,q) = i ∧ Fals(q, (α)_i) = 1) }` (índices-testemunha);
- `S_N := { i < m : ⋀_{j<ℓ} (C_j ↔ bit_j(i)) é satisfazível }` (valores satisfazíveis do nome);
- `S_N^univ := { i ∈ S_N : ∃G universal com ν_G(N) = i }` (valores realizáveis por genérico universal).

**`N_s` não serve (P)** (ataque §3.2; M.2): `τ_{N_s} ≡ 0` sob `q` total, logo o antecedente
`ν_G(τ_{N_s}) = 1` é falso para todo `G`. O caminho é a **construção por evitação** (§3.4 do
ataque): um nome `N` com `W_N ≠ ∅` e `W_N ⊊ S_N^univ`, e um `G` universal com
`ν_G(N) ∈ S_N^univ ∖ W_N`.

**Resultado deste documento, em uma frase:** a evitação está **construída** — um nome explícito
`N_{i₀}` com `W_{N_{i₀}} = {i*}` calculado **exatamente** (P) — e o contraexemplo fica reduzido
a **um único lema** (C), o lema da flexibilidade (§4). Se esse lema falhar por motivo estrutural,
o motivo **é** o lema de cobertura que a rota B precisa.

**Atualização 10/12/2026 (ver §8): E-flex VERIFICADO (P).** O poset de [Kra98] é `B(p)`
(booleano, não atribuições parciais); o filtro gerado pela semente é próprio por colagem
padrão-finita + `Ref_EF`; Claims 1–2 dão o ultrafiltro universal com `s(ν_G) = i₀`.
**Teorema E1 é agora (P) sob R1: ¬(C-coord)^tot fechado.** A cobertura falha para `N_{i₀}`.

---

## 1. `Fals_par`: a semântica fixada (passo 1 do ataque)

### 1.1 As duas candidatas, comparadas

Seja `q` uma atribuição **parcial** (domínio explícito, como em Kra19 cap. 5) e `φ` uma fórmula.
Escreva `q' ⊇ q` para `q'` total estendendo `q`.

| | (a) forte `∀` | (b) fraca `∃` |
|---|---|---|
| **Definição** | `Fals_par^∀(q, φ) = 1 ⟺ ∀q' ⊇ q, Fals(q', φ) = 1` | `Fals_par^∃(q, φ) = 1 ⟺ ∃q' ⊇ q, Fals(q', φ) = 1` |
| **Leitura** | `q` já decide a falsificação | `q` é compatível com falsificar |
| **Colapso no caso total** | Para `q` total, coincide com `Fals(q, φ)` (P) | Idem (P) — a única extensão é `q` |
| **Monotonia** | **Monótona:** se `Fals_par^∀(q, φ) = 1` e `q ⊆ q'`, então `Fals_par^∀(q', φ) = 1` (P) | **Anti-monótona:** estender `q` pode destruir o valor 1 — a extensão pode decidir `φ` como verdadeira (P) |
| **Forma de restrição** | `Fals_par^∀(q, φ) = 1 ⟺ φ|_q ≡ 0` (a restrição é a constante 0) (P) | `Fals_par^∃(q, φ) = 1 ⟺ SAT(¬φ ∧ q)` (P) |
| **O que afirma** | Uma falsificação | Uma satisfazibilidade |

### 1.2 Decisão: adotar (a) como definição de trabalho (P — decisão definicional)

> **Definição (trabalho, (P)).** `Fals_par := Fals_par^∀`: `q` parcial falsifica `φ` sse
> **toda** extensão total de `q` falsifica `φ`, i.e., sse `φ|_q ≡ 0`.

**Justificativa, em quatro pontos:**

1. **É a noção padrão da literatura (A).** Em complexidade de provas, uma restrição parcial
   `ρ` falsifica uma fórmula `F` sse `F|_ρ ≡ 0` — a fórmula restringida é identicamente
   falsa. É o sentido usado nas restrições parciais aleatórias de Kra95 cap. 12 §12.4 e nas
   atribuições parciais com domínio explícito de Kra19 cap. 5 pp. 96–98 (resolução: uma
   cláusula é falsificada por `ρ` sse todos os seus literais são falsificados por `ρ`).
   A candidata (a) é a tradução direta dessa noção para o predicado `Fals` do dossiê.
2. **É a única que estende o caso total sem descontinuidade (P).** Para `q` total, (a) e (b)
   coincidem com `Fals`; mas só (a) preserva, para `q` parcial, o conteúdo da frase
   "`q` falsifica `φ`": a informação em `q` **basta** para a falsificação. Sob (b), `q`
   poderia "falsificar" `φ` sem decidir nada sobre `φ` — bastaria `q` ser compatível com
   algum falsificador.
3. **Monotonia (P).** Sob (a), falsificar é estável por extensão — como deve ser: aprender
   mais sobre a atribuição não desfaz uma falsificação já decidida. Sob (b), a "falsificação"
   é frágil e desaparece ao estender `q`, o que a desqualifica como semântica de um disjuncto
   de `τ_N` (os disjunctos devem ser condições estáveis).
4. **Preserva o conteúdo adversarial de M.2 (P).** Sob (b), o trap de `N_s` abriria quase
   automaticamente — bastaria `q` ser compatível com algum falsificador — e a leitura merge
   se tornaria degenerada: `τ_N` valeria 1 quase sempre que `¬α` fosse satisfazível, e a
   distinção entre "falsificar" e "ser compatível com falsificar" colapsaria. Sob (a), o
   trap abrir é uma lacuna genuína (M §6), não um artefato definicional.

**A candidata (b) é rejeitada como semântica de "falsifica", mas retida como noção auxiliar (P):**

> **Definição (auxiliar, (P)).** `Compat(q, φ) := Fals_par^∃(q, φ)` — "`q` é compatível com
> falsificar `φ`", i.e., `SAT(¬φ ∧ q)`. Não é falsificação; é uma afirmação de
> satisfazibilidade. Útil para diagnóstico (ver §1.4).

### 1.3 As duas candidatas NÃO levam ao mesmo veredito para a evitação `^par` (P)

O veredito **difere exatamente na variante `N_s`/merge** — e é por isso que a escolha importa:

- **Sob (a): ¬(C-coord)^par via `N_s` é IMPOSSÍVEL (P)** — ver §1.4. O antecedente
  `ν_G(τ_{N_s}) = 1` é falso para todo `G`.
- **Sob (b): ¬(C-coord)^par via `N_s` fica POSSÍVEL (C)** — o trap pode abrir; falta
  verificar a existência de falsificador compatível estendendo `q` (não automática).

**Para a evitação `^tot` (o caminho principal, §2–§4), a escolha é irrelevante (P):** só
entram `q` totais, onde (a) e (b) coincidem com `Fals`. A fixação de `Fals_par` era o
pré-requisito da variante `N_s`/merge, não da evitação total.

### 1.4 Consequência: o trap de `N_s` não abre sob (a) (P) — e uma ambiguidade nova

**Ambiguidade 6 (nova, (P)) — o índice sob merge.** O plano (§8.4) lista 5 ambiguidades;
falta uma sexta: sob a leitura merge, o índice do disjuncto é computado a partir de `q`
(sozinho) ou a partir de `q ⊗ v` (o merge)? A ressalva de M §2 decide a leitura a adotar:
"o índice é mau para `q ⊗ v`" — o índice em questão é `code(N_s, q ⊗ v) = s(q ⊗ v)`,
avaliado na atribuição total mergeada, enquanto o falsificador avaliado é `q`. A leitura
alternativa (índice a partir de `q` sozinho) é **mal-definida** para `q` parcial: os bits
do circuito `s` podem não estar decididos por `q`, e o "número codificado" não existe —
salvo se `q` decide `sup(N_s)`, caso híbrido não perseguido aqui (C).

**Teorema (trap fechado sob (a), (P)).** Sob a semântica `Fals_par^∀` adotada e com o índice
computado a partir do merge, `τ_{N_s}(v) = 0` para **toda** atribuição total `v` (em
particular, `ν_G(τ_{N_s}) = 0` para todo `G` universal). Logo `N_s` **não** testemunha
¬(C-coord)^par sob (a).

*Prova.* Fixe `v` total e `q` parcial. O disjuncto de `q` é
`Fals_par^∀(q, (α)_{s(q⊗v)}) = 1`, i.e., toda extensão total de `q` falsifica
`(α)_{s(q⊗v)}`. Mas `q ⊗ v` é uma extensão total de `q`, e pela mau-da-construção de
M.2 (`s(w)` é mau para `w`, para todo `w` total), `¬Fals(q ⊗ v, (α)_{s(q⊗v)})`.
Logo o `∀` falha e o disjuncto vale 0. Como `q` era arbitrário, `τ_{N_s}(v) = 0`. ∎

**Consequência para a tabela 3×2 (P, condicional à semântica adotada).** A célula
merge/não-padrão de M.2 (plano §8.5: "ABERTO — o trap pode abrir") passa a
**"NÃO, para `N_s`, sob `Fals_par^∀`"**: o trap de `N_s` não abre. É um fechamento parcial
da única célula aberta da tabela — condicional à semântica (a), que é a semântica padrão
da literatura. A célula continua aberta em geral (outros nomes não-padrão, outras
leituras do índice), mas o seu habitante canônico (`N_s`) está resolvido.

**Sob (b), o quadro é outro (C).** O disjuncto de `q` exigiria apenas *alguma* extensão
falsificando `(α)_{s(q⊗v)}` — um falsificador de `(α)_{s(q⊗v)}` **estendendo `q`**.
(S4) dá um falsificador, mas não garante que ele estenda `q` (ele precisa concordar com
`q` em `dom(q)`). A abertura do trap sob (b) é, portanto, possível mas **não automática** —
e, se ocorresse, seria um artefato da semântica fraca, não um contraexemplo robusto: o
"falsificador" `q` não falsificaria nada por si só. É mais um motivo para adotar (a).

---

## 2. A construção por evitação: o nome `N_{i₀}`

### 2.1 Ingredientes do dossiê usados (todos (P) ou (A))

Fixe `M_0 ⊨ T_S`, com `T_S = T_PV + (S1)–(S4)` (F2 §0, (A)):

- **(S2)** `α = ⋁̇_{i<m} α_i` — disjunção **disjunta**: dois `α_i` distintos não têm
  átomo em comum (A, `A_teoremas_exatos.md` §1.2). Consequência (P): falsificadores de
  `α_i` distintos vivem em conjuntos de átomos disjuntos e podem ser **colados sem
  conflito** (o mecanismo de K-FP′ e de M.0/M.1).
- **(S3)** `π : P ⊢ α` (A). **(S1)** `T_PV` (A). **Ref_P** `∀x∀y (x:P⊢y → (¬y)∉SAT)` é
  sentença universal verdadeira, logo `Ref_P ∈ T_PV` (A/P, F2 §0) — **solidez de `P`**.
- **(S4)** `∀i<m (¬α_i) ∈ SAT` (A, G2 §1.1): todo `α_i` tem falsificador **em `M_0`**.
- **Localidade de `Fals`** (P, padrão no dossiê — J2 §2 passo 5, M §1): `Fals(q, α_i)`
  depende só de `q ↾ at(α_i)`.
- **Seletor `s(v)`** (P, M §2): `s(v) := ` menor `i < m` com `¬Fals(v, α_i)`; existe por
  M.1 (todo `v` falha em algum `α_i`); é **PV-total** (laço `i = 0,…,m−1`, `m ≤ |α|`,
  default `0`); seus bits são circuitos sobre `p`.
- **`m` não-padrão** (P, M.0): em todo `M_0 ⊨ T_S`, `m` é não-padrão; em particular `m > 1`.
- **`code(N, q)`** lê só os átomos de `N` (P, `sup(N)`): estender `q` fora de `sup(N)` não
  muda `code(N, q)`.

### 2.2 Lema prévio: existe disjuncto satisfazível (P)

> **Lema E-α (P).** Existe `i₀ < m` com `α_{i₀}` **satisfazível** (i.e., `α_{i₀} ≢ ⊥`).

*Prova.* Suponha o contrário: todo `α_i` (`i < m`) é insatisfazível. Então toda atribuição
falsifica todo `α_i`, logo falsifica a disjunção `α = ⋁̇ α_i` — i.e., `α ≡ ⊥`. Mas (S3)
dá `π : P ⊢ α`, e `Ref_P` (solidez de `P`) dá `(¬α) ∉ SAT`, i.e., `α` é tautologia — em
particular satisfazível. Contradição. ∎

**Observações (P).** A prova **não usa colagem** — é lógica pura mais `Ref_P`; por isso
escapa à proibição do Teorema K (que proíbe colar falsificadores sobre **todos** os `i`,
não raciocinar sobre eles). O lema **não** diz que `i₀` é padrão — pode ser não-padrão;
a construção abaixo não precisa disso. O conjunto `I_sat := {i < m : α_i satisfazível}`
é não-vazio; sua extensão exata é desconhecida (C).

### 2.3 A definição do nome

Fixe `i₀ < m` com `α_{i₀}` satisfazível (Lema E-α) e fixe `i* < m` com `i* ≠ i₀`
(ex.: `i* = 0` se `i₀ ≠ 0`, senão `i* = 1`; existe pois `m > 1`).

> **Definição (P).** `t(v) := i₀` se `s(v) = i₀`, e `i*` caso contrário. `N_{i₀}` é o nome
> cujos circuitos computam os bits de `t(v)`, com `ℓ = ⌈log m⌉` bits.

`N_{i₀} ∈ Names_M(p)` (P): `t` é PV (`s` é PV, a comparação é PV, as constantes `i₀, i*`
são hardwiradas como em M §2), logo seus bits são circuitos sobre `p`. `N_{i₀}` é
**não-padrão** (P): `ℓ = ⌈log m⌉` é não-padrão, como `N_s` — a evitação vive no alcance
não-padrão, como esperado.

### 2.4 O cálculo exato de `W_{N_{i₀}}` (P)

> **Teorema E-W (P).** `W_{N_{i₀}} = {i*}` — calculado exatamente, sem amostragem.

*Prova.* `R(N_{i₀}) ⊆ {i₀, i*}` por definição de `t`. Logo `W_{N_{i₀}} ⊆ {i₀, i*}`.

- **`i₀ ∉ W_{N_{i₀}}`.** Se `code(N_{i₀}, q) = i₀`, então `t(q) = i₀`, logo `s(q) = i₀`,
  logo `¬Fals(q, α_{i₀})` pela definição do seletor (o menor índice mau é `i₀`, então
  `q` não falsifica `α_{i₀}`). Nenhum `q` testemunha `i₀`. ∎
- **`i* ∈ W_{N_{i₀}}`.** Por (S4), tome falsificadores `y₀` de `α_{i₀}` e `y*` de
  `α_{i*}` em `M_0` (duas instanciações existenciais — **não** uma coleção). Cole-os:
  `q` concorda com `y₀` em `at(α_{i₀})`, com `y*` em `at(α_{i*})`, `0` no resto —
  sem conflito por (S2); `q ∈ M_0` por montagem p-tempo (o mesmo `h` de M.0).
  Por localidade, `Fals(q, α_{i₀})` e `Fals(q, α_{i*})`. Como `Fals(q, α_{i₀})`,
  `s(q) ≠ i₀`, logo `t(q) = i*`, i.e., `code(N_{i₀}, q) = i*`; e `Fals(q, α_{i*})`.
  Logo `q` testemunha `i*`. ∎

**Por que isto não é K-FP′ (P).** K-FP′ dá **um** testemunho para nomes **padrão** por
colagem sobre padrão-muitos índices. Aqui a colagem é sobre **dois** falsificadores
(`y₀`, `y*`) — instanciação existencial dupla, sem coleção — e o que se calcula é o
conjunto-testemunha **inteiro** (`W = {i*}`), não um testemunho só. O Teorema K não é
violado: nada aqui cola falsificadores sobre todos os `i < m` (M.1 continua intacto).

### 2.5 Lemas de suporte (P)

> **Lema E-range (P).** `S_N^univ ⊆ R(N)` para todo nome `N`: se `ν_G(N) = i` para `G`
> universal, então `i ∈ R(N)`.
>
> *Prova.* `ν_G ↾ sup(N)` é uma atribuição interna (`G ∈ M_0` e `sup(N)` é M-finito,
> logo a restrição é definível em `M_0`), e `code(N, ν_G ↾ sup(N)) = ν_G(N) = i` por
> definição de `ν_G(N)`. ∎

> **Lema E-sat (P).** `S_N^univ ⊆ S_N`: se `ν_G(N) = i`, a atribuição `ν_G ↾ sup(N) ∈ M_0`
> satisfaz `⋀_j (C_j ↔ bit_j(i))`.

Para `N = N_{i₀}`: `R(N_{i₀}) ⊆ {i₀, i*}`, logo `S_{N_{i₀}}^univ ⊆ {i₀, i*}` e
`W_{N_{i₀}} = {i*}` (Teorema E-W). Portanto a evitação reduz-se a:

> **Lema da evitação (P, pela redução §2.2 do ataque).** ¬(C-coord)^tot para `N_{i₀}`
> ⟺ `i₀ ∈ S_{N_{i₀}}^univ` — i.e., existe `G` universal com `ν_G(N_{i₀}) = i₀`,
> i.e., com `s(ν_G) = i₀`.

---

## 3. Checklist E-i–E-vii: estado

| Item | Conteúdo | Status |
|---|---|---|
| **(E-i)** | `M_0 ⊨ T_S` com `N_{i₀} ∈ Names_M(p)`, `ℓ` e circuitos explícitos | **(P).** A construção é **uniforme em todo `M_0 ⊨ T_S`** (hipótese permanente do dossiê, F2 §0) — nenhum modelo concreto precisa ser exibido. `N_{i₀}` é explícito (§2.3): circuitos de `t(v)` a partir do seletor `s` (M §2), `ℓ = ⌈log m⌉`. |
| **(E-ii)** | `W_N ≠ ∅` (testemunha exibida) **e** `W_N ⊊ S_N^univ` (`i ∈ S_N^univ ∖ W_N` exibido) | **(P).** `W_{N_{i₀}} = {i*} ≠ ∅` com testemunha `q` explícita — **(P)** (Teorema E-W). `i₀ ∈ S_{N_{i₀}}^univ` — **(P) via E-flex verificado (§8)**. |
| **(E-iii)** | `G` universal com `ν_G(N) = i` (EF-fechado, constantes-1, `M[G] ⊨ PV`, cofinal, `Σ^b_1`-elementar) | **(P).** E-flex verificado (§8): ultrafiltro da semente `T` (Claims 1–2) com `s(ν_G) = i₀`; universalidade por Teo. 4.1. |
| **(E-iv)** | `ν_G(δ_N) = 1` (`i < m`) | **(P)** (dado (E-iii)): `i₀ < m` por construção. |
| **(E-v)** | `ν_G(τ_N) = 1` | **(P) sob R1; aberto sob a alternativa-total.** Sob R1, segue de `W_N ≠ ∅` (redução §2.2 do ataque). Sob a alternativa-total, o disjuncto da testemunha `q` precisa ser **compatível com `ν_G`** (`q ⊗ ν_G = q` nos átomos-espelho, J2 §1) — e `q` (a colagem de §2.4) **conflita** com `ν_G` em `at(α_{i₀})`: `q` falsifica `α_{i₀}` ali, enquanto `ν_G` deve satisfazê-lo. Rota: forçar `ν_G` a concordar com um falsificador de `α_{i*}` em `at(α_{i*})` e tomar testemunha `q'` com `s(q') < i₀` (não tocando `at(α_{i₀})`) — **não verificada** (C). A condição exata de disparo sob a alternativa-total não está fixada em J2 §1. |
| **(E-vi)** | Todos os testemunhos têm índice `≠ i` | **(P) sob R1 e sob a alternativa-total.** Sob R1, segue de `i₀ ∉ W_N` (Teorema E-W, independente de `G`). Sob a alternativa-total, o disparo de um disjuncto exige a condição `Fals(q, (α)_{code}) = 1` (H1 §1.1) — e `code(N_{i₀}, q) = i₀` implica `s(q) = i₀`, que implica `¬Fals(q, α_{i₀})`. A compatibilidade `q ⊗ ν_G = q` só torna o disparo **mais difícil**, nunca mais fácil. (P) condicional à definição do disjuncto em H1 §1.1. |
| **(E-vii)** | Referee hostil interno | **(P) no que tange a `W_N`; (C) no que tange a `G`.** A pergunta "e se o `q` testemunha for outro, com índice `i₀`?" está respondida pela **definição** de `W_N` e pelo Teorema E-W — o cálculo de `W_N` é **completo por argumento de dois casos** (`code` só toma valores em `{i₀, i*}`), não amostral. A vulnerabilidade real restante é (E-iii)/(E-ii): o lema da flexibilidade. Ver §5. |

**Veredito do checklist (P/C).** A evitação está completa **exceto** pelo lema da flexibilidade
(E-ii/E-iii). Nenhum outro item está aberto sob R1.

---

## 4. O que falta: o lema da flexibilidade (o único (C) restante)

### 4.1 Enunciado

> **Lema E-flex (C).** Seja `i₀ < m` com `α_{i₀}` satisfazível (Lema E-α). Então existe
> `G` universal (EF-fechado, com as constantes-1, `M[G] ⊨ PV`, cofinal,
> `Σ^b_1`-elementar) com `s(ν_G) = i₀` — i.e., `ν_G(α_j) = 0` para todo `j < i₀` e
> `ν_G(α_{i₀}) = 1`.

### 4.2 Esboço de prova por forcing (C — esboço, não prova)

Construir `G` pela construção de [Kra98, Thm 4.1], encontrando os densos usuais de
universalidade **mais** os requisitos:

- (R_j) "`α_j = 0`", para cada `j < i₀`;
- (R*) "`α_{i₀} = 1`".

**Compatibilidade de cada requisito isolado com o fecho-EF (P):**

- (R_j): `α_j = 0` é compatível com o fecho-EF porque `α_j` **não** é EF-provável —
  `α_j` não é tautologia, pois é falsificável por (S4). (EF é completo para tautologias;
  forçar `α_j = 0` contradiria o fecho-EF só se `α_j` fosse EF-provável.)
- (R*): `α_{i₀} = 1` é compatível porque `¬α_{i₀}` **não** é EF-provável — i.e.,
  `α_{i₀}` não é `⊥` — que é o Lema E-α.

**Compatibilidade conjunta (C — o ponto a verificar).** Os requisitos tocam conjuntos de
átomos **disjuntos** ((S2)): cada (R_j) decide átomos só em `at(α_j)`, e (R*) só em
`at(α_{i₀})`. Logo aproximações finitas podem ser estendidas passo a passo — em cada
passo, estende-se a condição corrente por um falsificador de `α_j` (S4) ou por um
satisfazedor de `α_{i₀}` (Lema E-α) sobre átomos frescos, sem tocar o já decidido.
Externamente, `M_0` é contável, logo `{j < i₀}` é enumerável externamente e `ω` passos
bastam. A construção precisa ser entrelaçada com os densos de universalidade de [Kra98].

**Pontos a verificar antes de promover a (P):**

1. **Poset exato (B5 do ataque).** Os lemas de densidade foram enunciados para
   atribuições parciais finitas; o poset exato de [Kra98, Thm 4.1] precisa ser
   re-checado — se as condições forem conjuntos finitos consistentes de fórmulas
   (Kra95 §9.4) em vez de atribuições parciais, `D_avoid` precisa ser redefinido e a
   compatibilidade acima re-verificada nesse poset.
2. **Densidade abaixo de condições compatíveis (C).** `D_j = {s : s ⊩ α_j = 0}` não é
   denso em geral — só abaixo de condições compatíveis com falsificar `α_j`. A
   construção precisa **manter** a compatibilidade (só decidir átomos em disjunctos já
   tratados) — verificar que os densos de universalidade não a quebram.
3. **Os densos de universalidade não forçam valores contrários (C).** Confirmar que
   nenhum denso de [Kra98] (fecho-EF, constantes-1, cofinalidade, `Σ^b_1`-elementaridade)
   força `α_j = 1` para `j < i₀` nem `α_{i₀} = 0`. O fecho-EF só força tautologias; os
   demais densos precisam ser inspecionados.
4. **`i₀` não-padrão (C).** Os requisitos (R_j) são `M_0`-muitos (não-padrão-muitos
   internamente). O argumento de `ω` passos é **externo** (metateórico, usando a
   enumerabilidade externa de `M_0`); verificar que a construção de [Kra98] admite
   essa forma externa com a lista de requisitos estendida — ou reformular os
   requisitos como uma única condição interna.

### 4.3 Se E-flex falhar

Se E-flex for **falso por motivo estrutural** — ex.: algum denso de universalidade força
`α_j = 1` para algum `j < i₀`, ou `s(ν_G) < i₀` para todo `G` universal — então esse
motivo é um **lema de cobertura**: ele diria que `W_N ⊇ S_N^univ` (pelo menos para nomes
desta forma), i.e., **o lema que a rota B precisa** (ataque §2.2, §4.2 item 2). O trabalho
de E nunca é perdido: ou encontra o contraexemplo, ou produz o lema de B. Registrar a
obstrução exata, se encontrada, é resultado.

---

## 5. Referee hostil interno (deste documento)

| # | Objeção | Resposta |
|---|---|---|
| H-1 | "O Teorema E-W usa (S4) duas vezes — isso não é a coleção proibida pelo Teorema K?" | Não (P). São **duas instanciações existenciais** (`y₀`, `y*`), não uma função de escolha sobre `i < m`. A colagem é sobre dois falsificadores, não sobre todos os `i`. O Teorema K proíbe a lista `⟨F(i)⟩_{i<m}`; aqui não há lista. |
| H-2 | "E se `α_{i₀}` for satisfazível mas o `i₀` do Lema E-α for tal que `s(ν_G) = i₀` é impossível porque `ν_G` falsifica `α_{i₀}` por outro motivo?" | É exatamente o conteúdo de E-flex (C). Nada neste documento afirma que `G` existe — só que **se** E-flex vale, a evitação está completa. A possibilidade de falha estrutural está registrada em §4.3 como resultado diagnóstico. |
| H-3 | "`W_{N_{i₀}} = {i*}` depende de `i* ≠ i₀` e de `m > 1`. E se `m = 1`?" | Impossível (P): `m` é não-padrão (M.0), logo `m > 1`. |
| H-4 | "O nome `N_{i₀}` usa `i₀` como constante hardwirada — e se `i₀` for não-padrão, o circuito é não-padrão?" | Sim, e não há problema (P): nomes não-padrão são exatamente o alcance da evitação; `N_s` faz o mesmo com `m` hardwirado (M §2). Circuitos em `M_0` podem hardwirar constantes de `M_0`. |
| H-5 | "A prova do Lema E-α usa `Ref_P` — mas `Ref_P ∈ T_PV` é (P), não (A)?" | `Ref_P` é sentença universal **verdadeira** (solidez de `P` — (A), F2 §0); `T_PV` contém toda sentença universal verdadeira (A, F2 §0), logo `Ref_P ∈ T_PV`. A classificação (A/P) não afeta a validade. |
| H-6 | "Sob a alternativa-total, (E-v) está aberto — então a evitação não fecha ¬(C-coord)^tot em geral?" | Correto (P): a evitação aqui construída fecha ¬(C-coord)^tot **sob R1**. Sob a alternativa-total, falta (E-v) (§3). É a próxima fronteira da rota E, não um defeito da construção sob R1. |
| H-7 | "E se o `G` de E-flex tiver `s(ν_G) = i₀` mas `ν_G(τ_{N_{i₀}}) = 0` por outro motivo?" | Sob R1, `ν_G(τ_N) = 1 ⟺ W_N ≠ ∅` (redução §2.2 do ataque, (P)) — não há "outro motivo". A equivalência é exata sob R1. |
| H-8 | "O Teorema do trap fechado (§1.4) não contradiz o plano §8.5, que deixa a célula merge/não-padrão aberta?" | Não (P): o plano deixava a célula aberta **antes** de fixar `Fals_par`. O §1.4 fixa (a) e fecha a célula **para `N_s`** sob essa semântica. A célula continua aberta para outros nomes e outras leituras do índice — registrado em §1.4. |

---

## 6. O que isto entrega, o que não entrega, próximos passos

### 6.1 Entregas deste documento

1. **`Fals_par` fixada (P):** definição de trabalho `Fals_par^∀`, com justificativa
   (literatura + monotonia + preservação de M.2) e a noção auxiliar `Compat`.
2. **Trap de `N_s` fechado sob (a) (P):** Teorema §1.4 — fechamento parcial da célula
   merge/não-padrão da tabela; ambiguidade 6 registrada.
3. **Nome de evitação explícito (P):** `N_{i₀}` com `W_{N_{i₀}} = {i*}` calculado
   exatamente (Teorema E-W), mais Lema E-α (existe disjuncto satisfazível) e lemas
   E-range/E-sat.
4. **Redução a um lema (C):** a evitação completa equivale ao lema da flexibilidade
   E-flex (§4) — um único ponto aberto, com esboço de prova e 4 verificações listadas.

### 6.2 O que isto NÃO entrega

- Não prova E-flex — o contraexemplo **não** está fechado; está reduzido a um lema.
  **(Atualização 10/12/2026, §8: E-flex provado (P); o contraexemplo ESTÁ fechado sob R1.)**
- Não fecha (E-v) sob a alternativa-total (aberto, §3).
- Não decide a direção `⟸` do "Sentido", N.2/N.3, R-α, R-β, H-χ, Q-compactness.
- Não prova nem refuta (C-coord) no alcance padrão — a evitação vive no não-padrão
  (como previsto no cenário de convergência, ataque §4.1).

### 6.3 Próximos passos ordenados

| # | Passo | Natureza | Critério de aceite |
|---|---|---|---|
| 1 | Verificar E-flex pontos 1–4 (§4.2): poset de [Kra98], densidade, densos de universalidade, caso `i₀` não-padrão | **(P) — CONCLUÍDO 10/12/2026, ver §8.** Poset é `B(p)` (correção de framework); filtro próprio por colagem padrão-finita; universalidade não obstrui; `i₀` não-padrão dissolvido. E-flex provado. | E-flex provado, ou obstrução estrutural documentada (§4.3) |
| 2 | Se E-flex provado: escrever ¬(C-coord)^tot como teorema (Teorema E1) com a prova completa a partir de §2–§4; submeter a referee | **(P) — Teorema E1 incondicional sob R1 (§8.6).** Falta a rodada de referee do §8. | Contraexemplo genuíno, checklist E-i–E-vii todo (P) sob R1 |
| 3 | Se E-flex falhar: extrair o lema de cobertura e tentar B-std (ataque §2.3) | (C) | Cobertura provada para nomes padrão, ou refutada |
| 4 | (E-v) sob a alternativa-total: fixar a condição exata de disparo (J2 §1) e tentar a rota do §3 (forçar `ν_G` a concordar com falsificador de `α_{i*}`; testemunha `q'` com `s(q') < i₀`) | (C) | (E-v) decidido sob a alternativa-total |
| 5 | Lean (modelo de brinquedo, ataque §6): `lean4/CcoordToy.lean` — `p` finito, `N_{i₀}` explícito, `W_N` e `S_N` computáveis por decisão finita; lema "se `W ⊊ S` então existe atribuição com valor do nome fora de `W`" | (P) | Lema combinatório provado em Lean; âncora formal das definições |
| 6 | Registrar como frente **DD16** (proposta) no `INDICE` e adendo no `RELATORIO_CONSOLIDADO`; nada no GitHub até aprovação de Euzébio | Documentação | — |

### 6.4 Teorema E1 (condicional — enunciado para o passo 2)

> **Teorema E1 (P, incondicional sob R1 — ver §8.6).** Existe `M_0 ⊨ T_S`, `N ∈ Names_M(p)` e `G`
> universal tais que `ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1 ∧ ∀q ∈ M ((q total ∧
> Fals(q, (α)_{code(N,q)}) = 1) ⟹ code(N,q) ≠ ν_G(N))` — i.e., **¬(C-coord)^tot**.
>
> *Prova.* Tome `M_0 ⊨ T_S` arbitrário, `i₀` do Lema E-α, `N = N_{i₀}`
> (§2.3) e `G` de E-flex com `ν_G(N) = i₀` — E-flex é (P) por §8, não mais hipótese. Então `W_N = {i*}` (Teorema E-W),
> `ν_G(δ_N) = 1` (E-iv), `ν_G(τ_N) = 1` (E-v, sob R1, pois `W_N ≠ ∅`), e todo
> testemunho tem índice `i* ≠ i₀` (E-vi). ∎

---

## 7. Fontes

`c-coord-forcing-contraexemplo.md` §§0–8; `q1-plano-fechamento.md` §§1–8;
`R1_LEMA_INVARIANCIA_COORD.md` §§1–5; `H1_colecao_refutacao.md` §1.1–§2;
`J2_ponto_fixo.md` §§1–3; `M_canto_adversarial.md` §§1–3 (M.0, M.1, M.2, seletor `s`);
`N1_refutacao_interna_CN_s.md` §5.1; `F2_versao_finita.md` §0 ((S1)–(S4), `Ref_P`);
`G2_semente_Fsent.md` §1.1; Kra95 §4.2 p. 25, cap. 12 §12.4; Kra19 §1.1 p. 12,
cap. 5 pp. 96–98; [K19] arXiv:2506.20221.

---

## 8. Verificação de E-flex — E-flex provado (P) (10/12/2026)

**Veredito em uma frase:** E-flex está **provado (P)** — existe `G` universal com
`s(ν_G) = i₀` — e o Teorema E1 deixa de ser condicional: **¬(C-coord)^tot sob R1 (P)**.
A verificação exigiu uma correção de framework (§8.1) e dissolveu o temor central do
§4.2: o fecho M-finito (coleção sobre `j < i₀`) **não é necessário**.

### 8.1 Correção de framework (P): o poset é `B(p)`, não atribuições parciais

O esboço do §4.2 falava em "atribuições parciais finitas", "estender a condição corrente
por um falsificador" e "encontrar os densos usuais de universalidade". Essa é a linguagem
de Cohen / Kra95 §9.4 (condições = conjuntos finitos consistentes de fórmulas), **não**
a de [Kra98, §4]. A construção usada pelo dossiê para `G` universal é booleana:

> **Poset (A).** [Kra98, §4] (verbatim em `fontes/kra98_full.txt`; transcrito em
> `G1_log_forcing.md` §1.1 e `G_CONTEXTO_FORCING.md` §1.3): as condições são os
> elementos não-nulos da álgebra de Booleanos `B(p) = Circuit_M(p)/~`, onde `~` é
> equivalência por prova EF em `M`; a ordem é a ordem booleana `≤`; o genérico é um
> **ultrafiltro `G` em `B(p)`** (externo), com `ν_G(C) = 1 ⟺ [C] ∈ G`. Corroborado
> pela apresentação moderna em Honzik–Ježil–Narusevych 2026, §3.2: a álgebra booleana
> `𝓑` e "uma vez escolhido um filtro (genérico) em `𝓑`, os valores de verdade colapsam
> para `{0,1}`".

**Consequências (P):**

1. "`s ⊩ φ`" significa `[s] ≤ [φ]` em `B(p)` — não "a atribuição parcial `s` decide `φ`".
2. Não há construção por encontro de densos um a um: o ultrafiltro vem de **filtro +
   teorema do ideal primo** (Claims 1–2 de [Kra98]) — ver §8.3.
3. Não há "densos de universalidade" a inspecionar: a universalidade é uma propriedade
   do ultrafiltro (fechamento EF + constante-1), entregue por Claims 1–2 + Teo. 4.1 —
   ver §8.4.
4. Os pontos 2–4 do §4.2 são reformulados abaixo na linguagem correta; nenhum deles
   sobrevive como estava escrito, mas todos se resolvem.

### 8.2 Ponto 1 — o poset exato (P)

**Veredito: (P).** O poset é `B(p)` (acima); o esboço §4.2 fica corrigido. Em particular:

- Uma "condição" não é uma atribuição parcial: é um valor booleano `[C]`, i.e., uma
  classe de circuitos módulo EF-equivalência.
- Os requisitos (R_j) e (R*) são **elementos do filtro**: `[¬α_j] ∈ G` (`j < i₀`) e
  `[α_{i₀}] ∈ G`. Não são "densos a encontrar", são pertinências ao ultrafiltro.
- `ν_G` é homomorfismo booleano nas operações padrão: `ν_G(¬C) = 1 − ν_G(C)`,
  `ν_G(C ∧ D) = min(ν_G(C), ν_G(D))` (ultrafiltro). Em particular
  `ν_G(α_j) = 0 ⟺ [¬α_j] ∈ G`, para cada `j` individualmente — nenhuma operação
  interna (meet sobre `j < i₀`) é usada.

### 8.3 Ponto 2 — o filtro gerado por `T` é próprio (P)

Seja `T := {¬α_j : j < i₀} ∪ {α_{i₀}}` (a semente de E-flex).

> **Lema do fecho padrão-finito (P).** Para todo `T₀ ⊆ T` **padrão-finito**, existe
> `w ∈ M_0` satisfazendo `⋀T₀`.

*Prova.* `T₀` contém `¬α_j` para padrão-finitamente muitos `j < i₀` (e possivelmente
`α_{i₀}`). Por (S4), cada `α_j` tem falsificador `y_j ∈ M_0`; pelo Lema E-α,
`α_{i₀}` tem satisfazedor `z ∈ M_0` (leitura interna de SAT: testemunha em `M_0`,
como em G2 §2.1, "testemunha antiga"). A tupla padrão-finita `⟨y_{j_1},…,y_{j_k}, z⟩`
está em `M_0`; defina `w` por casos: `w(a) = y_{j_r}(a)` se `a ∈ at(α_{j_r})`,
`w(a) = z(a)` se `a ∈ at(α_{i₀})`, `0` no resto — bem-definido por (S2) (átomos
disjuntos) e definível em `M_0` por fórmula limitada com parâmetros, logo `w ∈ M_0`
(definição por casos é PV). Por localidade (J2 §2 passo 5, M §1), `Fals(w, α_{j_r})`
para cada `r` e `Sat(w, α_{i₀})`. ∎

> **Corolário (P).** Nenhuma sub-conjunção padrão-finita de `T` é EF-refutável em
> `M_0`.

*Prova.* Se `π ∈ M_0` fosse prova EF de `¬⋀T₀`, então por `Ref_EF ∈ T_PV`
(soundness de EF, sentença universal verdadeira — (A), como em G2 §2.3, que cita
`Ref_EF ∈ T_PV`), `M_0` acreditaria que `¬⋀T₀` é tautologia sobre atribuições
em `M_0` — contradizendo `w ∈ M_0` do lema. ∎

> **Corolário (P).** O filtro (externo) gerado por `T ∪ {C : C computa constante 1
> em M}` é próprio.

*Prova.* Um subconjunto padrão-finito do gerador é `{t_1,…,t_k} ∪ {c_1,…,c_l}` com
`t`'s de `T` e `c`'s constante-1. O mesmo `w` do lema satisfaz `⋀t` — e satisfaz
cada `c_j`, pois `c_j` computa a função constante 1 (vale 1 em toda atribuição).
Logo `⋀t ∧ ⋀c` é satisfazível em `M_0` e, por `Ref_EF`, não é EF-refutável. ∎

Pelo teorema do ideal primo booleano (externo), existe ultrafiltro `G` em `B(p)`
estendendo esse filtro — i.e., com `ν_G = 1` em `T` e em todo circuito constante-1.
É o conteúdo das Claims 1–2 de [Kra98] (A) (`kra98_full.txt`, linhas ~885–922:
Claim 1 = "não há refutação EF de `T` em `M`"; Claim 2 = ultrafiltro com
`ν_G(C) = 1` para `C ∈ T` e para `C` constante-1), aqui aplicado à nossa semente.

**Ambiguidade 7 (nova, (P)) — "finito" nas Claims 1–2: padrão vs. interno.**
"Finito" no papel significa **padrão-finito** (uso ordinário; linhagem Kra95 §9.4,
onde as condições são conjuntos finitos padrão de fórmulas; e o uso do próprio
dossiê em G2 §2.3, "subconjuntos finitos"). Evidência adicional decisiva (P): a
asserção da Claim 2 — que o ultrafiltro é **fechado sob EF-provability** — só vale
com premissas padrão-finitas: um ultrafiltro é fechado sob meets padrão-finitos,
não sob meets internos (não-padrão); sob a leitura M-finita a asserção seria falsa.
Logo a leitura M-finita é **rejeitada**.

**A ressalva de G2 §2.3 fica resolvida (P).** A passagem "subconjuntos finitos
consistentes ⟹ ultrafiltro" não tem lacuna: ela é exatamente Claims 1–2 com o
filtro **externo** (meets padrão-finitos). O que **não** é preciso — e aqui está o
ponto central — é o fecho **M-finito** (a conjunção interna `⋀_{j<i₀}`, i.e., a
coleção sobre `j < i₀`, conteúdo BB de G2 §2.3): o ultrafiltro só precisa conter
cada `[¬α_j]` individualmente, nunca o meet interno. A falha do fecho M-finito
**não bloquearia** E-flex.

### 8.4 Ponto 3 — os requisitos de universalidade não forçam valores contrários (P)

Não há "densos de universalidade" a inspecionar um a um. A universalidade de `G`
é: fechamento EF + constante-1 (Claims 1–2) + Teo. 4.1 (A) (`M[G] ⊨ PV`,
cofinal, `Σ^b_1`-elementar). Verificação item a item:

- **Fechamento EF (P, automático).** Se EF prova `D` a partir de `C_1,…,C_k`
  (`k` padrão) em `M` e `ν_G(C_i) = 1` para todo `i`, então
  `[C_1] ∧ … ∧ [C_k] ≤ [D]` em `B(p)`; o ultrafiltro contém o meet padrão-finito,
  logo `[D] ∈ G` por fechamento para cima. (Atenção: só vale para `k` padrão —
  ver §8.3, ambiguidade 7.)
- **EF-fechamento não força `α_j = 1` (`j < i₀`) nem `α_{i₀} = 0` (P).** Forçaria
  `α_j = 1` só se `α_j` fosse tautologia — excluído por (S4) + soundness
  (`[¬α_j] ≠ 0`). Forçaria `α_{i₀} = 0` só se `¬α_{i₀}` fosse tautologia — excluído
  pelo Lema E-α (`[α_{i₀}] ≠ 0`).
- **Constante-1 (P).** Incluir os circuitos constante-1 no filtro não o torna
  impróprio (§8.3, corolário); o Teo. 4.1 (A) entrega então `M[G] ⊨ PV`, cofinal
  e `Σ^b_1`-elementar.
- **Veredito: (P).** A universalidade não é o obstáculo de E-flex.

### 8.5 Ponto 4 — `i₀` não-padrão (P, dissolvido)

Não há construção por `ω` passos: o ultrafiltro vem do teorema do ideal primo,
não de enumeração de densos. A externalidade é o modo **normal** da construção
(`G` é externo; `M[G]` é definido na metateoria — (A), [Kra98] §4 / G1 §1.1).

A não-padronidade de `i₀` só significa que `T` é internamente infinito — o que é
**irrelevante** para o filtro externo (meets padrão-finitos). A colagem
padrão-finita do §8.3 funciona para qualquer subconjunto padrão-finito de `T`,
qualquer que seja o tamanho (interno) de `i₀`.

O que a não-padronidade *faria* se importasse — o fecho M-finito, i.e., a coleção
sobre `j < i₀` — **não é necessário** (§8.3). **Veredito: (P).** Ponto 4 não é
obstáculo.

**Sub-questão aberta (C), não necessária:** existe `i₀` **padrão** com `α_{i₀}`
satisfazível? Se sim, `T` seria padrão-finito e E-flex seria imediato sem nem
precisar do argumento do filtro. O Lema E-α não dá a padronidade; fica como rota
de escape registrada, não necessária.

### 8.6 Teorema E-flex (P) e Teorema E1 incondicional (P)

> **Teorema E-flex (P).** Seja `i₀ < m` com `α_{i₀}` satisfazível (Lema E-α).
> Existe `G` universal (EF-fechado, com as constantes-1, `M[G] ⊨ PV`, cofinal,
> `Σ^b_1`-elementar) com `s(ν_G) = i₀` — i.e., `ν_G(α_j) = 0` para todo `j < i₀`
> e `ν_G(α_{i₀}) = 1`.

*Prova.* Por §8.3, o filtro gerado por `T ∪ {constante-1}` é próprio; tome `G`
ultrafiltro estendendo-o (Claims 1–2 / ideal primo). Por §8.4, `G` é universal.
`[¬α_j] ∈ G` para todo `j < i₀` dá `ν_G(α_j) = 0` (ultrafiltro: complemento), e
`[α_{i₀}] ∈ G` dá `ν_G(α_{i₀}) = 1`. Logo `s(ν_G) = i₀` pela definição do seletor
(menor `i` com `¬Fals(ν_G, α_i)`). ∎

> **Teorema E1 (P, incondicional sob R1).** Existe `M_0 ⊨ T_S`, `N ∈ Names_M(p)` e
> `G` universal tais que `ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1 ∧ ∀q ∈ M ((q total ∧
> Fals(q, (α)_{code(N,q)}) = 1) ⟹ code(N,q) ≠ ν_G(N))` — i.e., **¬(C-coord)^tot**.

*Prova.* Como em §6.4, com E-flex agora (P): tome `M_0 ⊨ T_S` arbitrário, `i₀` do
Lema E-α, `N = N_{i₀}` (§2.3) e `G` de E-flex com `ν_G(N) = i₀`. Então
`W_N = {i*}` (Teorema E-W), `ν_G(δ_N) = 1` (E-iv), `ν_G(τ_N) = 1` (E-v, sob R1,
pois `W_N ≠ ∅`), e todo testemunho tem índice `i* ≠ i₀` (E-vi). ∎

**Consequência para Q1 (P, sob R1):** a direção `⟹` do "Sentido" **falha** para
`N_{i₀}` — R1, como enunciada, não pode ser a semântica pretendida sem coordenação
adicional, no alcance não-padrão. Q1-b é respondida **negativamente** no alcance
não-padrão (sob R1): `q` total não basta; falta coordenação. (A rota D ressurge
como reparo — ver §8.7 — não como assunção gratuita.)

### 8.7 Dicotomia E-flex/B para `N_{i₀}` (P)

Pela redução (§2.5 do ataque + §2.5 aqui): para `N_{i₀}`, com `W = {i*}` e
`S^univ ⊆ {i₀, i*}`, vale exatamente um dos dois:

- **E-flex vale** (provado, §8.6) — `i₀ ∈ S^univ`, logo `S^univ ⊄ W` e a evitação
  fecha ¬(C-coord)^tot; **ou**
- **Cobertura** `W ⊇ S^univ` para `N_{i₀}` (o lema que B precisa para este nome).

Como o primeiro disjuncto vale, o segundo é **falso** para `N_{i₀}`: a cobertura
**falha** neste nome (`i₀ ∈ S^univ ∖ W`). Logo **B não vence para `N_{i₀}`** — o
lema de cobertura é falso em geral. B-std (nomes padrão) continua aberto e é agora
o único território restante de B: a cobertura pode valer no padrão e falhar no
não-padrão (cenário de convergência do ataque §4.1, agora com o lado E confirmado
para `N_{i₀}`).

### 8.8 Referee hostil da verificação

| # | Objeção | Resposta |
|---|---|---|
| H-9 | "E se 'finito' nas Claims 1–2 for M-finito? Aí E-flex continuaria aberto." | A leitura padrão-finita é a correta (§8.3, ambiguidade 7): uso ordinário, linhagem Kra95 §9.4, e a asserção da Claim 2 (ultrafiltro EF-fechado) só vale com premissas padrão-finitas. Ademais, a conclusão matemática **não depende** do papel: o argumento direto (filtro externo + ideal primo + Teo. 4.1) prova E-flex a partir da não-refutação padrão-finita, que é (P) — as Claims 1–2 são citadas como a versão do papel do mesmo passo, não como premissa insubstituível. |
| H-10 | "O ultrafiltro é externo — `M[G]` existe?" | Sim, na metateoria, como em [Kra98] §4 / G1 §1.1 (A). A externalidade é o padrão da construção, não um defeito. |
| H-11 | "A colagem padrão-finita usa `z ∈ M_0` satisfazendo `α_{i₀}` — o Lema E-α dá isso?" | Sim, na leitura interna de SAT (testemunha em `M_0`), a mesma convenção pela qual (S4) dá falsificadores em `M_0` (G2 §2.1). Se a leitura de SAT fosse externa, o argumento precisaria de ajuste — dependência registrada, já estabelecida no dossiê (P). |
| H-12 | "E se `i₀ = i*` ou `m = 1`?" | Já tratado (H-3/H-4 do §5): `m` não-padrão ⟹ `m > 1`; `i* ≠ i₀` por construção. |
| H-13 | "`ν_G(α_j) = 0` para todo `j < i₀` usa que `ν_G` é homomorfismo — vale para `α_j` não-padrão?" | Não precisa de homomorfismo interno: `[¬α_j] ∈ G` e `G` ultrafiltro ⟹ `[α_j] ∉ G` (complemento), para cada `j` individualmente. Nenhum meet interno é usado. (P) |
| H-14 | "O Teorema E1 prova ¬(C-coord)^tot em geral, ou só sob R1?" | Só sob R1 (P): (E-v) sob a alternativa-total continua aberto (§3). Sob a alternativa-total, o disjuncto da testemunha precisa ser compatível com `ν_G` — ver §6.3 passo 4. |
| H-15 | "E-flex não prova nada sobre o alcance padrão?" | Correto (P): `N_{i₀}` é não-padrão; a evitação vive no não-padrão. O alcance padrão continua regido por R1* + K-FP′; B-std continua aberto. |

### 8.9 Status atualizado e próximos passos

- **Checklist:** (E-ii) **(P)** — `i₀ ∈ S^univ` via E-flex; (E-iii) **(P)**; (E-vii) **(P)**
  no que tange a `G`. Sob R1, o checklist E-i–E-vii está todo **(P)**.
- **Teorema E1: (P) sob R1** — ¬(C-coord)^tot fechado. Atualizar §0, §3 e §6.4
  (feito nesta seção; ver notas no texto).
- **Próximos passos ordenados:**
  1. (E-v) sob a alternativa-total: fixar a condição exata de disparo (J2 §1) e tentar
     a rota do §3 (forçar `ν_G` a concordar com falsificador de `α_{i*}`; testemunha
     `q'` com `s(q') < i₀`) — (C).
  2. B-std: tentar a cobertura para nomes padrão (ataque §2.3) — agora sabendo que a
     cobertura **falha** no não-padrão (`N_{i₀}`), o que delimita o território de B.
  3. Registrar como frente **DD16** (proposta) no `INDICE` e adendo no
     `RELATORIO_CONSOLIDADO`; nada no GitHub até aprovação de Euzébio.
  4. Lean (modelo de brinquedo, ataque §6): `lean4/CcoordToy.lean` — opcional, âncora
     formal das definições.
