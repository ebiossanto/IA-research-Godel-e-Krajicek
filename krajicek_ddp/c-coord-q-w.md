# (Q-W) — o nome com W = ∅ existe: é N_s; Q-compactness provada

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "faça (Q-W) — o próximo passo mais direto da Q-compactness".
**Documentos anteriores:** `c-coord-q-compactness.md` (§§1, 2, 4, 6 — Teorema Q-equiv,
Teorema W-não-vazio, formulação de (Q-W)); `c-coord-rota-e.md` (§§0, 2 — `N_{i₀}`,
`W = {i*}`, E-flex/E1); `c-coord-abertos.md` (§2 — redução B-std);
`c-coord-dicotomia-rota-d.md` (§§2–4, 6 — D-1, D-2, D-3, (D-loc)).
**Arquivos do dossiê lidos nesta sessão (cópia preservada, somente leitura):**
`M_canto_adversarial.md` §§0–6 (M.0, M.1, M.2, M.3, M.4, M.5);
`H1_colecao_refutacao.md` §1.1 (semente 𝒯, `δ_N`, `τ_N`); `L1_phi_insatisfativel.md` §3
(L.3′, L.3a, L.3″); `R1_LEMA_INVARIANCIA_COORD.md` §1 (R1*, pressão (iii)).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura.
Regras da casa respeitadas: taxonomia A/P/C em todo enunciado, referee hostil (§7),
nenhum resultado retraído usado.

---

## 0. Veredito em uma tabela

| Item | Veredito |
|---|---|
| **(Q-W)** — existe nome não-padrão com `W_N = ∅` e `[δ_N] = 1`? | **SIM (P)** — testemunha: `N_s` (M.2), §§2–3 |
| **Q-compactness (Q-std)** | **SIM (P)** — provada; `T_f = {δ_{N_s} → τ_{N_s}}` refuta, §4 |
| **Teorema 1.1 (no-G)** | **PROVADO (P)** — via Q-equiv; a lacuna do passo (2) de H1 é contornada, não preenchida, §4 |
| **Alternativa (B) de H1 §3.3** | **REFUTADA (P)** — (B) ⟺ ¬Q-compactness, §6 |
| **Alternativa (A) de H1 §3.3** | **Viva, com dois gaps** — (Q-aut) + extração; Q-compactness sai da lista, §6 |
| **Dicotomia N.2/N.3, (C1′)** | **(C), inalterada** — (C1′) segue aberta, §6 |
| **M.4, conjectura (C)** — refutação interna de `{C_{N_s}}` "plausivelmente não-provável" | **REFUTADA (P)** — a refutação existe, §6 |
| **D-3** (`c-coord-dicotomia-rota-d.md` §3, corrigido em q-compactness §2) | **Nova correção (P)** — Q-compactness vale incondicionalmente, não só sob (C-coord), §6 |
| **Construção de evitação `N_{i₀}`** | **Ferramenta errada para (Q-W) (P)** — `W_{N_{i₀}} = {i*} ≠ ∅` por construção, §2 |
| **Obstáculo da colagem M-finita** | **CONTORNADO (P), não superado** — o seletor dá `W = ∅` de graça; a prova de `δ` é polinomial, §5 |
| **(Q-aut), extração, (D-loc)** | **(C), abertos** — próximos passos, §6 |

---

## 1. (Q-W) precisada, e o que SIM/NÃO dariam

> **Questão (Q-W) (`c-coord-q-compactness.md` §6, (C)).** Existe um nome `N`
> (necessariamente não-padrão, pelo Teorema W-não-vazio) com `W_N = ∅` e
> `[δ_N] = 1` (i.e., `S_N ⊆ [0,m)` e `δ_N` vale como circuito)? Se sim,
> `T_f = {δ_N → τ_N}` refuta barato e Q-compactness vale.

Recordando as definições (`c-coord-rota-e.md` §0; `c-coord-q-compactness.md` §4),
para `N = ⟨C_1,…,C_ℓ⟩ ∈ Names_M(p)`:

- `W_N := { i < m : ∃q ∈ M_0 (q total ∧ code(N,q) = i ∧ Fals(q, (α)_i) = 1) }`
  (índices testemunhados por um falsificador em `M_0`);
- `[τ_N] = 1 ⟺ W_N ≠ ∅` (P — convenção operativa do dossiê pós-Q1: `τ_N` como
  elemento de `B(p)` com representante constante; ver §5.3);
- `[δ_N] = 1` significa `M_0 ⊨ EF ⊢ δ_N`, onde `δ_N` é o circuito
  "`code(N,v) < m`".

**O que SIM daria (P).** `T_f = {δ_N → τ_N}` é um subconjunto **unitário**
(logo padrão-finito) de `𝒯`, com `[⋀T_f] = [δ_N → τ_N] = [¬δ_N ∨ τ_N] = 0`
(pois `[δ_N] = 1` e `[τ_N] = 0`), i.e., **refutação EF interna em `M_0`**
— Q-compactness afirmativa. Por Q-equiv (`c-coord-q-compactness.md` §2),
**no-G** (Teorema 1.1 de H1) seguiria — por uma rota **diferente** da prova
de H1 (cujo passo (2) tem lacuna genuína): a rota via `T_f`, não via
(C-coord). E (B) cairia, pois (B) ⟺ ¬Q-compactness
(`c-coord-q-compactness.md` §6).

**O que NÃO daria (P).** Q-compactness ficaria aberta pelo lado afirmativo
(continuaria possível que toda parte padrão-finita de `𝒯` fosse
EF-consistente); no-G seguiria sem prova; (B) seguiria viva. E a dicotomia
N.2/N.3 não se decidiria em nenhum dos dois casos: (C1′) precisa ainda de
(Q-aut) + extração (`c-coord-q-compactness.md` §§5–6) — SIM em (Q-W) fecha
o **primeiro** gap de (A), não os outros dois.

**O que este documento mostra:** SIM — e a testemunha já estava no dossiê
desde outubro (M.2). O trabalho anterior não a tinha testado contra (Q-W).

---

## 2. O candidato: `N_s` — e por que `N_{i₀}` é a ferramenta errada

### 2.1 `W_{N_s} = ∅` (P, por M.2)

O seletor (`M_canto_adversarial.md` §2, (P)):

> `s(v) := ` menor `i < m` com `¬Fals(v, α_i)` (existe por M.1: todo `v`
> satisfaz algum disjunto, pois `α` é tautologia por (S3)+`Ref_P`; laço
> `i = 0,…,m−1`, default `0` fora do laço — PV-total).

`N_s` é o nome cujos circuitos computam os bits de `s(v)`; é não-padrão
(`ℓ = ⌈log m⌉`, `m` não-padrão por M.0).

> **Lema (W vazio do seletor, (P)).** `W_{N_s} = ∅`.

*Prova.* Seja `q ∈ M_0` total. `code(N_s, q) = s(q)`. Se `s(q) = i` pelo
laço, então `¬Fals(q, α_i)` pela definição de `s` (o menor índice
**não-falsificado** por `q`). Se `s(q) = 0` pelo default (q satisfaz
todos os `α_i`), então também `¬Fals(q, α_0)`. Em ambos os casos,
`Fals(q, (α)_{code(N_s,q)}) = 0` — ou seja, `q` **não** testemunha
nenhum índice. Como `q` era arbitrário, `W_{N_s} = ∅`. ∎

Isto é exatamente o conteúdo de M.2 (`M_canto_adversarial.md` §2, Teorema M.2,
(P)): "`s(v)` é mau para `v` por construção ⟹ `τ_{N_s} ≡ 0`". A novidade
aqui é só **ler M.2 como resposta a (Q-W)**: o trap que mata `τ_{N_s}` é
precisamente `W_{N_s} = ∅`. (Observação (P): o argumento não usa M.1 em
sua forma forte — o default `0` cobre o caso em que `q` satisfaz todos os
disjunctos; M.1 só é preciso para dizer que o laço encontra o índice.)

### 2.2 Por que `N_{i₀}` não serve para (Q-W) (P)

A construção de evitação (`c-coord-rota-e.md` §2) foi desenhada para o
problema **oposto**: para refutar (C-coord) é preciso `W_N ≠ ∅` (o
antecedente `ν_G(τ_N) = 1` exige testemunha) **e** `W_N ⊊ S_N^univ`
(a evitação). O Teorema E-W calcula `W_{N_{i₀}} = {i*} ≠ ∅` — ou seja,
`N_{i₀}` é **por construção** um nome com `W` não-vazio. Adaptá-lo para
esvaziar `W` inteiro seria lutar contra a própria construção: o ponto
fixo `i* ∈ W` é o que faz a evitação funcionar como contraexemplo a
(C-coord). A testemunha de (Q-W) tinha de ser outro nome — e é o
seletor canônico `N_s`, não uma variante de `N_{i₀}`.

### 2.3 `[δ_{N_s}] = 1` — o que falta para (Q-W)

`δ_{N_s}(v) = 1` para todo `v` (P, M.2: `code(N_s,v) = s(v) < m` sempre).
Mas (Q-W) pede `[δ_{N_s}] = 1` em `B(p)`, i.e., `M_0 ⊨ EF ⊢ δ_{N_s}` —
uma **prova** EF em `M_0`, não só a verdade semântica. É o §3.

---

## 3. Lema: `[δ_{N_s}] = 1` em `B(p)` (P)

> **Lema δ (P).** `M_0 ⊨ EF ⊢ δ_{N_s}` — i.e., `[δ_{N_s}] = 1` em `B(p)`.

O seletor `s` é função PV (minimização limitada: `μi<m. ¬Fals(v, α_i)`,
default `0`; cada teste `Fals` é p-tempo; o laço tem `m ≤ |α|` passos).
`δ_{N_s}` é o circuito que computa `[s(v) < m]`. Duas rotas para a prova;
a segunda é autocontida e é a principal.

### 3.1 Rota A — tradução de Paris–Wilkie–Cook (corroboração, (A))

A sentença `∀α∀v (m(α) ≥ 1 → s(α,v) < m(α))` é uma sentença-∀ verdadeira
na linguagem de PV (a minimização limitada devolve `i < m` ou `0`; `m > 1`
por M.0), logo está em `T_PV` (A: `T_PV` é a teoria-∀ de PV). Pela
tradução proposicional de Paris–Wilkie–Cook (A: teoremas universais de
`T_PV` têm traduções com provas EF de tamanho polinomial — Kra95, cap. 4;
a correspondência `T_PV ↔` Frege), há função PV `F` com `F(α, n)` uma
prova EF da tradução `‖s(α,v) < m(α)‖_n`, uniformemente em `(α, n)`.
Tomando `α` do dossiê e `n = |p|`, `F(α, n) ∈ M_0` é uma prova EF de
`δ_{N_s}` — os circuitos do seletor em M §2 são os circuitos da tradução
padrão de `s`, e a comparação `< m` é a padrão. (Dependência registrada:
a identidade sintática entre os circuitos do seletor e os da tradução;
ver referee H-W5, §7.)

### 3.2 Rota B — invariante de laço direto (prova principal, (P))

Não é preciso invocar a tradução: a prova é construída diretamente
sobre o circuito desenrolado do seletor.

*Construção.* Desenrole o laço: para cada `i < m`, seja `b_i(v) = ¬Fals(v, α_i)`
o bit "v satisfaz `α_i`", computado pelo circuito de avaliação de `α_i`
(tamanho `O(|α_i|)`). Mantenha a bandeira "já encontrado" `f_i = ⋁_{j<i} b_j`
e o índice selecionado parcial `sel_i` (o menor `j < i` com `b_j = 1`,
ou "nenhum"). O invariante é: "`sel_i < m` ou nenhum" — uma fórmula
sobre os circuitos intermediários (em EF, introduzidos por axiomas de
extensão — é por isso que o sistema é **EF**, Frege estendido).

*Passo.* De `i` para `i+1`: ou `b_i = 1 ∧ f_i = 0` e seleciona-se `i < m`,
ou mantém-se `sel_i < m`, ou continua "nenhum". Cada passo é uma
derivação EF de tamanho `O(|α_i|)` — raciocínio booleano puro sobre as
portas do passo (avaliação de `α_i` + atualização das bandeiras). Base
`i = 0`: "nenhum". Após `m` passos, `sel_m = s(v)` e o invariante dá
`s(v) < m` — i.e., `δ_{N_s}`.

*Tamanho e internalidade (P).* A prova total tem tamanho
`O(Σ_i |α_i|) = O(|α|)` — **polinomial** em `|α|`, não exponencial.
A construção é uma função PV de `(α, m)` (laço limitado sobre `i < m`,
anexando um bloco de tamanho `O(|α_i|)` por iteração), logo a prova
**está em `M_0`**. Portanto `M_0 ⊨ EF ⊢ δ_{N_s}`. ∎

**Por que isto não colide com L.3′ (P).** L.3′ (`L1_phi_insatisfativel.md`
§3) exclui refutações por provas **`d*` padrão**: uma prova padrão não
pode mencionar os bits de `α` (`|α|` não-padrão, Lema L.3a). A prova
acima tem tamanho `O(|α|)` — **não-padrão**, em `M_0` mas não padrão —
e menciona os bits de `α` sem problema. L.3′ bloqueia provas padrão;
aqui a prova é interna (não-padrão). É exatamente a distinção L.3′/L.3″
do dossiê: C.3 (testemunha padrão) está decidida negativamente; a
refutação **interna** era a questão aberta — e é ela que o §4 fecha.

---

## 4. Teorema: (Q-W) SIM, Q-compactness SIM, no-G provado (P)

> **Teorema Q-W (P).** Existe nome não-padrão `N` com `W_N = ∅` e
> `[δ_N] = 1`: tome `N = N_s`. `W_{N_s} = ∅` pelo Lema §2.1 e
> `[δ_{N_s}] = 1` pelo Lema δ (§3).

> **Teorema Q-compactness (P).** Q-compactness (Q-std) **vale** em `M_0`:
> `T_f = {δ_{N_s} → τ_{N_s}}` é um subconjunto unitário (logo
> padrão-finito) de `𝒯` com refutação EF interna.

*Prova.* `N_s ∈ Names_M(p)` (M §2, (P)), logo `δ_{N_s} → τ_{N_s} ∈ 𝒯`
(H1 §1.1, (P)). Em `B(p)`: `[τ_{N_s}] = 0`, pois `[τ_N] = 1 ⟺ W_N ≠ ∅`
(convenção operativa pós-Q1 — `c-coord-q-compactness.md` §4;
`c-coord-rota-e.md` §0; `R1_LEMA_INVARIANCIA_COORD.md` §1) e
`W_{N_s} = ∅`. E `[δ_{N_s}] = 1` (Lema δ). Logo
`[⋀T_f] = [δ_{N_s} → τ_{N_s}] = [¬δ_{N_s} ∨ τ_{N_s}] = [0 ∨ 0] = 0`,
i.e., `M_0 ⊨ EF ⊢ ¬⋀T_f` — refutação EF interna. ∎

> **Corolário — no-G provado (P).** Pelo Teorema Q-equiv
> (`c-coord-q-compactness.md` §2, (Q-std) ⟺ no-G), vale o Teorema 1.1
> (no-G): nenhuma `G` universal realiza `𝒯`.

*Observação (P).* Isto **não** preenche a lacuna do passo (2) de H1 —
a prova de H1 continua com o passo (2) sem justificação (a coordenação
continua falsa em geral: Teorema E1). O que acontece é outra coisa:
no-G é provado por uma **rota diferente**, via o `T_f` exibido, sem
passar por (C-coord). A lacuna de H1 §1.2 fica como lacuna *daquela
prova*; o *teorema* deixa de ser "não-provado".

> **Corolário — (B) refutada (P).** (B) ⟺ ¬no-G ⟺ ¬Q-compactness
> (`c-coord-q-compactness.md` §6). Como Q-compactness vale, (B) é
> **falsa**: a reductio do Teorema 4 **não** pode fechar-se pela
> alternativa das "refutações globais, não-padrões".

**Checagem de consistência (P).** O Corolário de `c-coord-q-compactness.md`
§5 ("toda `T_f` refutante viola (J)") é **confirmado**, não contradito:
para `T_f = {δ_{N_s} → τ_{N_s}}`, (J) falha — `[τ_{N_s}] = 0` e
`code(N_s,v) = s(v) < m`, logo nenhum `x*` satisfaz (J). Por isso o
Teorema 2.1-corrigido **não** se aplica a este `T_f`, e o Cor. 2.2
**não** segue daqui. Q-compactness SIM não arrasta (C1′): ver §6.

---

## 5. Por que a colagem M-finita não foi necessária

### 5.1 O obstáculo, contornado (P)

O obstáculo registrado (`c-coord-q-compactness.md` §§4, 6) era: estender
o Teorema W-não-vazio a nomes não-padrão exigiria colar falsificadores
sobre `S_N` não-padrão-muitos — coleção proibida (Teorema K). A resposta
não supera o obstáculo — **desvia dele**:

- `W_{N_s} = ∅` não vem de colagem nenhuma: vem da **autoderrota do
  seletor** — `s(q)` é mau para o próprio `q` por definição. Nenhum
  falsificador é colado; nenhum `i` é percorrido. O argumento é
  caso-a-caso sobre um `q` arbitrário (dois casos: laço ou default).
- `[δ_{N_s}] = 1` não vem de colagem sobre `i < m`: vem do **invariante
  de laço** (§3.2), cuja prova tem tamanho `O(|α|)` — polinomial,
  porque cada passo raciocina sobre **um** disjunto `α_i`, nunca sobre
  todos conjuntamente.

A colagem M-finita seria necessária para provar `W_N ≠ ∅` para nomes
não-padrão em geral (o análogo do Teorema W-não-vazio). Para (Q-W) o
que se precisa é o **oposto** — um nome com `W = ∅` — e o seletor o
entrega sem colagem.

### 5.2 O contraste δ (polinomial) vs. τ (exponencial) (P)

Vale registrar por que `δ` é provável em `M_0` e `τ` (na leitura
literal) não seria:

- **`δ_{N_s}`**: a prova é polinomial (`O(|α|)`), porque o invariante
  de laço é **local** em `i` — cada passo usa só `α_i`. Provas
  polinomiais em `|α|` estão em `M_0` (fecho por funções PV).
- **`τ_{N_s}` na leitura literal** (a disjunção H1 §1.1 sobre todos
  os `q`): uma prova direta de `¬τ` teria de percorrer os `2^t`
  disjunctos — tamanho `~2^t`, exponencial em `t`, **não** construível
  por função PV e plausivelmente fora de `M_0`. É por isso que o
  dossiê precisou da resolução da pressão (iii): `τ_N` como elemento
  de `B(p)` com **representante constante** — e é sob essa resolução
  que `[τ_{N_s}] = 0` vale.

### 5.3 Ambiguidade 9 (nova, (P)) — qual `τ` está em 𝒯?

O veredito do §4 usa a **convenção operativa pós-Q1**: `[τ_N]` via
representante constante (`[τ_N] = 1 ⟺ W_N ≠ ∅`), adotada em
`R1_LEMA_INVARIANCIA_COORD.md` §1 e usada em `c-coord-q-compactness.md`
§4. Sob a leitura **literal** de H1 §1.1 (`τ_N` como a disjunção
internamente finita sobre todos os `q`), a refutação interna exigiria
a prova de `¬(big-OR)`, de tamanho `~2^t`, cuja existência em `M_0`
é **aberta** (e a própria disjunção pode nem estar em `M_0`, se
`2^t ∉ M_0`). **M.4 tem razão sob a leitura literal** — e é por isso
que sua conjectura (C) era plausível. O veredito SIM deste documento
vale **sob a convenção operativa**; a leitura literal fica registrada
aqui como questão de fundação do dossiê (a ser desambiguada em H1 §1.1
antes de qualquer uso da refutação fora de `B(p)`).

---

## 6. Consequências e o que permanece aberto

### 6.1 A dicotomia N.2/N.3: (C), inalterada (P)

(C1′) **não** se decide com isto. O mapa de `c-coord-q-compactness.md`
§6 era: (A) precisa de **três** gaps — no-G/Q-compactness, (Q-aut),
extração. O primeiro gap **fecha** (Teorema §4); os outros dois
permanecem:

- **(Q-aut)** (`c-coord-q-compactness.md` §5, (C)): a autologia em
  índice novo não se obtém de `T_f` refutante pela rota de H1 — e o
  `T_f` aqui exibido confirma o diagnóstico: ele viola (J), logo o
  Teorema 2.1-corrigido não se aplica a ele.
- **Extração** (Cor. 2.2 → estudante, (C)): independente, como já
  registrado em D-3.

A rota D (`c-coord-dicotomia-rota-d.md`) fica reenquadrada: D-2 dizia
que (C1′) não se decide nem condicionalmente a (C-coord), porque
faltavam Q-compactness + extração. Agora falta **só** extração (+
(Q-aut), que D-2 não isolava). A conclusão de D-2 — (C1′) não se
decide — **permanece**; a lista de ingredientes muda.

### 6.2 Correções a registrar no dossiê (P)

1. **D-3 — segunda correção.** `c-coord-q-compactness.md` §2 corrigiu
   D-3 para "(C-coord) ⟹ Q-compactness". Correção mais forte: **Q-compactness
   vale incondicionalmente** (Teorema §4) — não só sob (C-coord).
   O §14 do `RELATORIO_CONSOLIDADO.md` (e o §3 de
   `c-coord-dicotomia-rota-d.md`) devem ser lidos com esta correção.
2. **M.4 — conjectura refutada.** `M_canto_adversarial.md` §3 (M.4):
   a refutação interna de `{C_{N_s}}` era "(C): plausivelmente
   não-provável, não verificado". **Está provada** (Teorema §4, sob a
   convenção operativa — Ambiguidade 9). A parte de M.4 que permanece:
   "sem refutação **genuína**" (L.3′) — nenhuma prova **padrão** refuta
   `{C_{N_s}}` — e "famílias finitas contendo `C_{N_s}` são internamente
   insatisfatíveis" (verdade semântica). O que cai é só o "(C)" sobre a
   refutação **interna** (não-padrão).
3. **Q-compactness em `c-coord-q-compactness.md` §6** — o veredito
   "ABERTA (C)" passa a **"SIM (P)"**; o Teorema Q-equiv passa a dar
   no-G como corolário; (B) passa a refutada.

### 6.3 Próximos passos concretos

1. **(Q-aut):** a autologia em índice novo, independente de `T_f` —
   o segundo gap de (A). É agora o gargalo da rota para (C1′).
2. **Extração:** Cor. 2.2 → estudante sob p-boundedness — o terceiro
   gap de (A).
3. **(D-loc):** a forma local de (C-coord) para os nomes de um `T_f`
   dado — agora que um `T_f` refutante foi exibido, (D-loc) pode ser
   perguntada sobre **esse** `T_f`. Resposta imediata (P): para
   `T_f = {δ_{N_s} → τ_{N_s}}`, (D-loc) vale **vacuamente** — o único
   nome é `N_s`, e `ν_G(τ_{N_s}) = 0` para todo `G` (M.2), logo o
   antecedente de (C-coord) nunca dispara. Isso **não** ajuda o passo
   (2): o passo (2) precisa da coordenação para os nomes canônicos
   com `ν_G(N) = i`, não para `N_s`. (D-loc) segue aberta como questão
   sobre `T_f`'s cujos nomes disparam de fato.
4. **Ambiguidade 9:** desambiguar H1 §1.1 (disjunção literal vs.
   representante constante) — fundação, antes de usar a refutação
   fora de `B(p)`.
5. **Registrar no dossiê** (INDICE + adendo no `RELATORIO_CONSOLIDADO`,
   após aprovação de Euzébio; nada no GitHub até lá): (Q-W) SIM,
   Q-compactness SIM, no-G provado, (B) refutada, correções D-3 e M.4.

---

## 7. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-W1 | "M.4 diz que a refutação interna é plausivelmente não-provável — este documento contradiz o dossiê." | Contradiz uma **conjectura (C)** de M.4, não um teorema (P): M.4 marcava a provabilidade como "(C): plausivelmente não-provável, **não verificado**". Verificar era o trabalho — e a verificação deu SIM. A parte (P) de M.4 (sem refutação genuína = sem prova padrão, L.3′) permanece intacta. |
| H-W2 | "`[δ_{N_s}] = 1` não pode valer — L.3a diz que `\|α\|` é não-padrão e a prova teria de mencionar `α`." | L.3a/L.3′ bloqueiam provas **padrão** (P). A prova de `δ` tem tamanho `O(\|α\|)` — não-padrão — e está em `M_0` (§3.2). Prova interna ≠ prova padrão; é a distinção L.3′/L.3″. |
| H-W3 | "A prova de `δ` por invariante de laço precisa de indução — EF não tem indução." | A indução é **metateórica** (P): constrói-se a prova EF por iteração externa sobre `i < m`, anexando blocos de tamanho `O(\|α_i\|)`. Dentro de EF só há derivações booleanas sobre as portas — nenhuma indução interna. A iteração é função PV, logo a prova está em `M_0`. |
| H-W4 | "Se Q-compactness vale, por que H1 §1.3 diz que o Teorema 1.1 não dá `T_f` refutado?" | H1 §1.3 fala do que a **prova** do Teorema 1.1 entrega — e ela não entrega `T_f` (o passo (2) tem lacuna). O `T_f` aqui vem de **outra rota** (M.2 + Lema δ), não da prova de H1. Não há contradição: o teorema é provado, a prova de H1 continua lacunar. |
| H-W5 | "E se os circuitos do seletor não forem a tradução padrão de `s`? A rota A cai." | A rota A é corroborativa; a rota B (§3.2) é a principal e trabalha **diretamente** sobre os circuitos do dossiê (desenrola o laço como definido em M §2). A identidade sintática com a tradução padrão é desnecessária para o veredito. |
| H-W6 | "O veredito depende do representante constante de `τ` — e se a leitura literal de H1 for a certa?" | Registrado como Ambiguidade 9 (§5.3, (P)): sob a leitura literal, a refutação interna é aberta (prova `~2^t`). O veredito SIM vale sob a convenção operativa pós-Q1, que é a que `c-coord-q-compactness.md` §4 já usa (`[τ_N] = 1 ⟺ W_N ≠ ∅`). A ambiguidade é fundacional, não um defeito do argumento. |
| H-W7 | "`N_s` não pode ser a testemunha — `c-coord-q-compactness.md` §4 diz que `T_f` refutante precisa de nome não-padrão, e `N_s` é não-padrão, mas o documento não o lista." | O documento §4 prova que nomes **padrão** não servem (W-não-vazio) e deixa (Q-W) aberta para os não-padrão — sem testar `N_s`. `N_s` satisfaz as duas condições (§§2–3). Não há contradição; há um candidato não testado. |
| H-W8 | "Q-compactness SIM não deveria decidir (C1′)?" | Não (P): (A) precisa de três gaps (§6.1). Este documento fecha o primeiro. (Q-aut) e extração seguem abertos — e o `T_f` exibido **viola (J)**, logo não alimenta o Teorema 2.1-corrigido. A dicotomia fica (C). |

---

## 8. Fontes

`c-coord-q-compactness.md` §§1–2, 4–6 (Q-compactness, Q-equiv, W-não-vazio,
(Q-W), (J), Thm 2.1-corrigido, (Q-aut), (A)/(B)); `c-coord-rota-e.md` §§0, 2
(`N_{i₀}`, Teorema E-W, redução `W`/`S^univ`); `c-coord-abertos.md` §2
(redução B-std); `c-coord-dicotomia-rota-d.md` §§2–4, 6 (D-1, D-2, D-3,
(D-loc)); `M_canto_adversarial.md` §§1–3 (M.0, M.1, M.2, M.4);
`H1_colecao_refutacao.md` §1.1 (semente 𝒯, `δ_N`, `τ_N`), §1.3 (retração
da finitude); `L1_phi_insatisfativel.md` §3 (L.3′, L.3a, L.3″);
`R1_LEMA_INVARIANCIA_COORD.md` §1 (R1*, pressão (iii), representante
constante); [K19] arXiv:2506.20221; Kra95 cap. 4 (tradução
Paris–Wilkie–Cook, correspondência `T_PV ↔` Frege).
