# (C-coord): condição de disparo fixada e teste de Φ num nome padrão

**Data:** 10/12/2026
**Contexto:** duas tarefas pedidas por Euzébio após o envio da DD16 (commit `09271821`):
(1) fixar a condição de disparo de (E-v) sob a leitura alternativa-total;
(2) testar Φ_{N,i} num nome padrão concreto.
**Base:** `c-coord-abertos.md` (§1 (E-v), §2 B-std), `c-coord-rota-e.md`,
`q1-plano-fechamento.md`, e os arquivos do dossiê
`H1_colecao_refutacao.md`, `J2_ponto_fixo.md`, `M_canto_adversarial.md`,
`G2_semente_Fsent.md`, `J1_referee.md`, `J1_Qcompactness_M0.md`,
`M_referee.md`, `J2_referee.md` (clone de leitura em `/tmp/gk-dd16`,
dossiê em INDICE v6.63, sem nenhuma alteração no GitHub).
**Classificação:** (A) = afirmação de fonte / axioma; (P) = provado;
(C) = conjectura / aberto. Nada neste documento toca o GitHub nem Krajíček.

---

## §0. O que estava em aberto

De `c-coord-abertos.md` §1: (E-v) sob a leitura alternativa-total estava aberta (C),
porque a condição de disparo não estava fixada — duas leituras candidatas,
**G** (global) e **L** (local), davam vereditos opostos para N_{i₀}:
sob G, (E-v) refutada (P, condicional a G); sob L, (E-v) provada (P, condicional a L).
De `c-coord-abertos.md` §2: B-std estava aberto (C), reduzido à satisfatibilidade
de Φ_{N,i} para todo i ∈ S_N^univ, com os casos constante e disjunto já provados (P).

---

## §1. Tarefa 1 — a condição de disparo

### §1.1 As duas leituras candidatas (formulação precisa)

Sob a leitura **alternativa-total** (`a_s` carregam valores da atribuição a α;
`q` é o falsificador ligado; `q` total — J2 §1), a avaliação de τ_N(v) depende
de v. As duas candidatas para a condição de disparo do disjuncto de q sob v são:

- **Leitura G (global):** o disjuncto de q dispara sob v ⟺
  Fals(q, (α)_{code(N,q)}) = 1 ∧ q concorda com v em **todos** os espelhos
  (q = v em at(α) inteiro). Consequência: só dispara o disjuncto com
  q = v^α (v transportada de volta a At(α)), logo τ_N(v) = 1 ⟺
  Fals(v^α, (α)_{code(N,v^α)}) = 1 — o índice é calculado **em v** e v tem
  de falsificar o disjuncto que N escolhe **em v** (auto-referente).
- **Leitura L (local):** o disjuncto de q dispara sob v ⟺
  Fals(q, (α)_{code(N,q)}) = 1 ∧ q concorda com v nos espelhos de
  at((α)_{code(N,q)}) (só os átomos que o disjuncto lê). Consequência:
  τ_N(v) = 1 ⟺ ∃q ∈ M [Fals(q, (α)_{code(N,q)}) = 1 ∧
  ∀s ∈ at((α)_{code(N,q)}) (q(s) = v(a_s))] — o índice é calculado **em q**,
  e v só entra pela compatibilidade local.

### §1.2 A evidência textual (cinco peças)

**(E1) J2 §2 Nota — a única afirmação do dossiê sobre o mecanismo de disparo (P).**
J2 §2, Nota (linhas 81–82): *"sob a alternativa, τ_N(v) pode exigir
compatibilidade de g_{i*} com a parte-a de v — aí K-FP′ só garante o ponto
fixo 'para a atribuição certa'."* O objeto da compatibilidade é **g_{i*}** —
o falsificador de α_{i*}, de domínio at(α_{i*}) (J2 §2: g_i ∈ F(i) :=
{q : Fals(q, α_i)}). Compatibilidade entre atribuições parciais é acordo
no domínio comum — aqui, os espelhos de at(α_{i*}). A Nota **só pode**
significar L: uma exigência de acordo em **todos** os espelhos seria
mal-tipada para g_{i*}, que nem está definido fora de at(α_{i*}).

**(E2) J1_referee — a leitura auto-referente (G) é "outra fórmula" (P).**
`J1_referee.md` (MINOR 2, linha 380): *"A leitura 'q* falsifica o disjuncto
que N escolhe em q*' (auto-referente) é outra fórmula; se for essa a intenção,
H1 precisa de nota de correção."* A leitura G é exatamente essa:
o índice calculado em v e v falsificando o disjuncto escolhido em v.
O referee do próprio dossiê declara que ela **não é** a definição de H1 —
adotá-la exigiria corrigir H1. G não é, portanto, a leitura que o dossiê adota.

**(E3) H1 §1.1 verbatim + J1_Qcompactness — o índice é calculado em q (P).**
H1 §1.1 define: τ_N := ⋁_q (q codifica atribuição ∧
Fals(q, (α)_{code(N,q)}) = 1), com (α)_{code(N,q)} pelo circuito-projeção
PV D espelhado sobre os a_s. `J1_Qcompactness_M0.md` §2(iii) cita essa
definição verbatim como a leitura de circuito: *"como circuito, τ_N(v) vale
sse ∃q (q codifica atribuição ∧ Fals(q, (α)_{code(N,q)}) = 1) (verbatim
H1 §1.1)"* — e observa, na mesma nota, que a semântica em generic de H1 §1.1
(ν_G(τ_N)=1 ⟺ M[G] ⊨ (¬(α)_{ν_G(N)}) ∈ SAT) usa o índice ν_G(N),
*"sem a circularidade code(N,q)"*. Em nenhuma das duas formulações o índice
é calculado em v: ele é calculado em q (leitura de circuito) ou em ν_G(N)
(semântica em generic). A dependência em v, na leitura de circuito, só pode
vir da compatibilidade da Nota (E1) — isto é, L.

**(E4) H1 §1.1 — estrutura do circuito do disjuncto (P).**
O disjuncto de q é construído a partir da fórmula espelhada
(α)_{code(N,q)}, cujas variáveis são exatamente os espelhos de
at((α)_{code(N,q)}). Uma condição de acordo global (G) exigiria que o
disjuncto lesse **todos** os espelhos — variáveis que a construção de H1 §1.1
não lhe dá. A condição local (L) usa exatamente as variáveis que o disjuncto
já lê. G exigiria conjunctos adicionais sem nenhuma base textual em H1 §1.1.

**(E5) "Diagonal" no vocabulário do dossiê ≠ leitura auto-referente (P).**
`M_referee.md` (linha 166): *"τ ≡ 0 disjunção-a-disjunto sob a leitura
diagonal (R1 / alternativa-total)"*; (linha 179): *"τ_{N_s} ≡ 0 vale mesmo
sob R1 (a prova é exatamente a leitura diagonal de R1)"*. "Diagonal", no
vocabulário dos referees do dossiê, é a avaliação disjuncto-a-disjuncto
(cada disjuncto com o índice calculado no seu próprio q — code(N_s,q) = s(q)),
que cobre **tanto R1 quanto a alternativa-total**. Não é a leitura
auto-referente de J1_referee. Logo a frase de `J2_referee.md` MAJOR-1 —
*"a alternativa (diagonal em v, a_s livres)"* — é consistente com L:
sob a alternativa, τ_N(v) é avaliado disjuncto-a-disjuncto, com a
dependência em v vindo da compatibilidade local da Nota.

### §1.3 Veredito: a leitura fixada é L

**Definição D-L (condição de disparo fixada, P — adotada pelo dossiê).**
Sob a leitura alternativa-total, para q total ∈ M e v atribuição a p,
o disjuncto de q dispara sob v ⟺

> Fals(q, (α)_{code(N,q)}) = 1 ∧ ∀s ∈ at((α)_{code(N,q)}) (q(s) = v(a_s)).

Isto é, τ_N(v) = 1 ⟺ ∃q ∈ M [Fals(q, (α)_{code(N,q)}) = 1 ∧
q concorda com v nos espelhos de at((α)_{code(N,q)})].

**A leitura G é rejeitada (P)** como leitura adotada pelo dossiê, por (E2)
(o referee a declara "outra fórmula") e por (E1)+(E4) (a única compatibilidade
afirmada no dossiê é a de g_{i*}; o disjuncto não tem as variáveis de G).
G permanece apenas como fórmula alternativa, fora do dossiê — o teorema
ramo-G de `c-coord-abertos.md` §1.2 fica, portanto, condicional a uma
leitura rejeitada e **não decide (E-v)**.

### §1.4 Correção ao argumento de `c-coord-abertos.md` §1.3 (ramo L)

O teorema ramo-L de abertos §1.3 (sob L, (E-v) provada para N_{i₀}) está
correto na conclusão, mas a prova como escrita tem **uma lacuna e um passo
desnecessário**. Registro ambos, com o reparo.

**Lacuna (P): o q′ construído não é sabidamente ∈ M.**
A prova constrói q′ com "em at(α_{i*}), q′ = ν_G (espelhado)". Mas ν_G é
a atribuição genérica — **externa** a M — e nada garante que a restrição
ν_G ↾ at(α_{i*}) seja realizada por um elemento de M. Os disjunctos de τ_N
são indexados por q ∈ M; um q′ externo não indexa disjuncto nenhum. A prova
precisa de um q′ ∈ M que concorde com ν_G nos espelhos de at(α_{i*}),
e isso não foi estabelecido.

**Reparo — Lema E-flex⁺⁺ (P).** Seja i₀ < m com α_{i₀} satisfazível
(Lema E-α, rota-e §2.3) e seja y* ∈ M_0 um falsificador de α_{i*} (S4).
Existe G universal com s(ν_G) = i₀, ν_G(α_{i*}) = 0, **e ν_G = y* em
at(α_{i*})** (isto é, ν_G(a) = y*(a) para todo a ∈ at(α_{i*})).

*Prova.* Mesmo framework de E-flex (rota-e §8.3–§8.4): o poset é B(p),
o filtro é gerado pela semente mais as constantes-1, e Claims 1–2
(teorema do ideal primo) dão o ultrafiltro. Semente T⁺⁺ := T⁺ ∪ L, onde
T⁺ é a semente de E-flex⁺ (abertos §1.3: {¬α_j : j < i₀} ∪ {α_{i₀}},
mais ¬α_{i*} no caso i₀ = 0, i* = 1) e L é a família de literais que forçam
o acordo com y* em at(α_{i*}): {[a] : a ∈ at(α_{i*}), y*(a) = 1} ∪
{[¬a] : a ∈ at(α_{i*}), y*(a) = 0}. Todo subconjunto padrão-finito de T⁺⁺
é satisfazível em M_0: envolve finitamente muitos ¬α_j (j < i₀),
possivelmente α_{i₀}, possivelmente ¬α_{i*} e finitamente muitos literais
de L — testemunha por colagem (S2, átomos disjuntos): falsificadores y_j
de α_j (S4), satisfator z de α_{i₀} (Lema E-α), y* em at(α_{i*})
(que satisfaz os literais de L **e** falsifica α_{i*}, cobrindo ¬α_{i*}
quando presente), 0 no resto; w ∈ M_0 por montagem padrão-finita
(o mesmo h de M.0). Logo o filtro é próprio; o ultrafiltro G o estende;
ν_G = y* em at(α_{i*}) (todos os literais de L estão em G); s(ν_G) = i₀
como em E-flex⁺; ν_G(α_{i*}) = 0 porque y* falsifica α_{i*} e ν_G
concorda com y* ali. ∎

**Passo desnecessário (P): "s(q′) > i₀" não é preciso nem provado.**
A prova de abertos §1.3 afirma "Fals(q′, α_j) = 1 para todo j ≤ i₀, logo
s(q′) > i₀". O "para todo j ≤ i₀" não foi provado — exigiria colar
falsificadores para todos os j ≤ i₀, coleção não-padrão, o mesmo obstáculo
do Teorema K — e **não é necessário**: t(q′) = i* basta que s(q′) ≠ i₀,
e s(q′) = i₀ exigiria ¬Fals(q′, α_{i₀}), o que é falso por construção.
Corrigido abaixo.

**Teorema (ramo L reparado, P).** Sob a leitura L fixada em D-L, para G
dado por E-flex⁺⁺ (com y* falsificador de α_{i*} fixado), tem-se
ν_G(τ_{N_{i₀}}) = 1.

*Prova.* Seja y₀ falsificador de α_{i₀} (S4). Defina q′ ∈ M_0 total:
q′ = y* em at(α_{i*}), q′ = y₀ em at(α_{i₀}), 0 no resto (montagem
p-tempo, (S2) — q′ ∈ M_0). Então: (i) Fals(q′, α_{i*}) = 1
(q′ = y* em at(α_{i*}), localidade); (ii) Fals(q′, α_{i₀}) = 1
(q′ = y₀ em at(α_{i₀})); (iii) s(q′) ≠ i₀ (pois Fals(q′, α_{i₀}) = 1);
logo code(N_{i₀}, q′) = t(q′) = i*; (iv) q′ concorda com ν_G nos
espelhos de at(α_{i*}) (ambos = y* ali, por E-flex⁺⁺). Logo, sob D-L,
o disjuncto de q′ dispara sob ν_G: Fals(q′, (α)_{code(N_{i₀},q′)}) =
Fals(q′, α_{i*}) = 1 e compatibilidade nos espelhos lidos. Portanto
ν_G(τ_{N_{i₀}}) = 1. ∎

### §1.5 Veredito de (E-v) sob a leitura fixada

**Teorema E1-alt (P).** ¬(C-coord)^tot estende-se à leitura
alternativa-total (com G de E-flex⁺⁺): para N = N_{i₀},
ν_G(δ_N) = 1, ν_G(τ_N) = 1, e todo testemunho (disjuncto que dispara)
tem índice i* ≠ i₀.

*Prova.* ν_G(δ_N) = 1 pois i₀ < m (rota-e §2.3). ν_G(τ_N) = 1 pelo
teorema ramo-L reparado (§1.4). (E-vi) — nenhum disjuncto de índice i₀
dispara — vale sob L: um disjuncto com code(N_{i₀}, q) = i₀ exige
s(q) = i₀, que exige ¬Fals(q, α_{i₀}), mas o disparo exige
Fals(q, α_{i₀}) = 1; a compatibilidade só torna o disparo mais difícil
(rota-e §3). Logo (C-coord)^tot falha para N_{i₀} também sob a
alternativa-total. ∎

**Consequência (P).** (E-v) está **provada** para N_{i₀} sob a leitura
adotada pelo dossiê (L). O que era (C) em `c-coord-abertos.md` §1 passa
a (P). A rota D (assumir (C-coord) como hipótese explícita) ressurge
como reparo também para a alternativa-total, como já ressurgia para R1.
A direção ⟸ do "Sentido" continua refutada (abertos §3 — inalterada).

---

## §2. Tarefa 2 — teste de Φ num nome padrão concreto

### §2.1 O que o dossiê define (e não define)

O dossiê **não define nenhum nome padrão concreto com sobreposição**
(nome padrão cujos circuitos leem espelhos de algum α_i):
- nomes constantes: N = ⟨c_1,…,c_ℓ⟩ — já testados, Φ satisfazível (P)
  (abertos §2.3);
- N_s (M §2) — **não-padrão** (suporte = todos os átomos de α);
- nomes que leem um r-átomo — caso disjunto, Φ satisfazível (P)
  (abertos §2.3);
- K-FP′ (J2 §2) usa um N padrão **arbitrário** — nenhum concreto.

O nome de teste mais simples que **sonda a sobreposição** é, portanto,
construído a partir das próprias definições do dossiê (um átomo é um
circuito em Circuit_M(p)):

**Nome de teste (P).** N := ⟨a_1⟩, onde a_1 é um átomo-espelho
(a_s para s ∈ At(α)). ℓ = 1, sup(N) = {a_1} padrão-finito — logo N é
**padrão** (J2 §2 Notação). code(N,v) = v(a_1) ∈ {0,1}.

### §2.2 Parâmetros do nome (P)

- **R(N) = {0,1} ⊆ m (P).** code(N,v) = v(a_1) assume só 0 e 1; e
  {0,1} ⊆ m porque m é não-padrão (M.0), logo 1 < m.
- **S_N = {0,1} (P).** Ambos os padrões (a_1 = 0; a_1 = 1) são
  satisfazíveis como atribuições.
- **S_N^univ = {0,1} (P).** [a_1] ≠ 0 e [¬a_1] ≠ 0 em B(p):
  [a_1] = 0 ⟺ EF ⊢ ¬a_1 ⟺ ¬a_1 é tautologia — falso (a_1 = 1 a
  falsifica); [¬a_1] = 0 ⟺ EF ⊢ a_1 ⟺ a_1 é tautologia — falso
  (a_1 = 0 a falsifica). (Completude e solidez de EF para tautologias,
  (A) — Kra95/Kra19.) O filtro gerado por {[a_1]} ∪ {constante-1} é
  próprio (todo subconjunto padrão-finito é satisfazível: a atribuição
  com a_1 = 1 satisfaz a_1 e cada constante-1); por Claims 1–2 existe
  G universal com ν_G(a_1) = 1; analogamente para 0. Logo ambos os
  valores ocorrem como ν_G(N) para G universal.

### §2.3 As fórmulas Φ_{N,i}

Com ℓ = 1, C_1 = a_1, bit_1(0) = 0, bit_1(1) = 1:

> Φ_{N,0} = ¬a_1 ∧ ¬α_0
> Φ_{N,1} = a_1 ∧ ¬α_1

Seja k o único índice com s ∈ at(α_k) (o disjuncto ao qual pertence o
átomo espelhado; unicidade por (S2)). A redução de abertos §2.2
(Φ_{N,i} SAT ⟺ i ∈ W_N) aplica-se; a hipótese dela — a testemunha q
estar no intervalo da ⋁_q (q ∈ M, "q codifica atribuição") — é a mesma
já assumida em abertos §2.2, nenhuma hipótese nova é introduzida aqui.

### §2.4 Teorema (dicotomia de Φ para N = ⟨a_1⟩, P)

**(a) Para i ∈ {0,1}, i ≠ k: Φ_{N,i} é satisfazível (P).**
*Prova.* Tome falsificador y_i de α_i (S4). Defina w: w = y_i em
at(α_i), w(a_1) = i, 0 no resto. Sem conflito: a_1 ∉ at(α_i), pois
i ≠ k e os α_j são disjuntos-variáveis (S2). w ∈ M_0 (montagem p-tempo,
só dois pedaços). Fals(w, α_i) = 1 por localidade (w = y_i em
at(α_i)). w(a_1) = i. Logo w ⊨ Φ_{N,i}. ∎

**(b) Para i = k: Φ_{N,k} é (C) — não decidida pelos axiomas do dossiê.**
Φ_{N,k} = (a_1 ↔ bit_1(k)) ∧ ¬α_k pergunta se os falsificadores de
α_k realizam o valor prescrito em a_1. Os únicos fatos sobre α_k
disponíveis são (S2) (disjunto), (S3) (P ⊢ α) e (S4) (falsificável) —
nenhum deles fixa a estrutura interna de α_k nem o padrão dos seus
falsificadores num átomo específico; nenhum teorema do dossiê decide
padrões de falsificadores em átomos individuais. Decidir Φ_{N,k}
exigiria fixar a estrutura interna de α_k, que o dossiê trata como
parâmetro (α satisfaz (S1)–(S4), sem forma concreta fixada).

*Observação de robustez (P).* Os argumentos acima não dependem de
|α_i| ser padrão: todas as colagens são padrão-finitas (dois pedaços).
Isto importa porque `J1_referee.md` F2 já registrou que nada em
(S2)–(S4) garante que a peça de índice padrão tenha tamanho padrão
("a peça 0 pode ser gigante") — a dicotomia de Φ sobrevive a essa
ressalva.

### §2.5 Lema (átomo fora, P) e corolário para B-std

**Lema (átomo fora, P).** Existe s ∈ At(α) com s ∉ at(α_0) ∪ at(α_1).

*Prova.* Suponha o contrário: At(α) ⊆ at(α_0) ∪ at(α_1). Para i ≥ 2,
at(α_i) = ∅, logo α_i é constante (⊤ ou ⊥); (S4) exclui ⊤ (não
falsificável), logo α_i = ⊥ para i ≥ 2. Então α = α_0 ∨ α_1
verdade-funcionalmente (disjungir ⊥ não muda nada). Por (S4), tome
falsificadores y_0 de α_0 e y_1 de α_1 em M_0; por (S2) (átomos
disjuntos), cole-os em w (w = y_0 em at(α_0), y_1 em at(α_1), 0 no
resto) — w ∈ M_0 por montagem padrão-finita; por localidade, w
falsifica α_0 e α_1, logo falsifica α. Mas (S3) dá π : P ⊢ α e Ref_P
(solidez de P) dá que α é tautologia — contradição. ∎

**Corolário (B-std para N = ⟨a_1⟩ com átomo fora, P).** Escolha a_1
espelhando s fora de at(α_0) ∪ at(α_1) (isto é, k ≥ 2, que existe pelo
Lema). Então, por §2.4(a), Φ_{N,0} e Φ_{N,1} são ambas (P)-satisfazíveis,
logo W_N = {0,1} = S_N^univ — **B-std vale (P) para este nome**.

### §2.6 Conclusão do teste: E1 não se estende ao padrão por aqui

- **Nenhum Φ_{N,i} com i ∈ S_N^univ é (P)-insatisfazível** para N = ⟨a_1⟩:
  para i ≠ k é (P)-satisfazível; para i = k é (C). Logo **E1 não se
  estende ao alcance padrão por este teste** — o contraexemplo não se
  replica no padrão com este nome.
- **B-std segue aberto (C) em geral**, mas agora vale (P) para mais uma
  classe: nomes constantes, nomes de r-átomo (disjuntos) e nomes de um
  único átomo-espelho fora de α_0, α_1. O caso duro é a **sobreposição
  i = k**, que é (C) e só se decide fixando a estrutura de α.
- O que falta não é outro nome com a mesma forma: qualquer nome padrão
  com sobreposição em i = k cai na mesma barreira (o padrão de bits
  realizável em sup(N) ∩ at(α_k) versus os falsificadores de α_k).
  A barreira é de **estrutura de α**, não de escolha de nome.

### §2.7 Generalização ℓ = 2 e próximo passo

**Generalização (P/C, mesma prova).** Para N = ⟨a_1, a_2⟩ (dois espelhos,
k_1, k_2 os disjunctos dos átomos): Φ_{N,i} é (P)-satisfazível para
i ∉ {k_1, k_2} (colagem (S4)+(S2)+localidade, com o padrão de bits
realizável) e (C) para i ∈ {k_1, k_2} (mesma barreira de estrutura).
Registrar, não testar exaustivamente: não quebra a barreira.

**Próximo passo (decisivo, não é outro nome).** Identificar a estrutura
concreta de α: o dossiê trata α como parâmetro satisfazendo (S1)–(S4).
Verificar em [K19] Problema 2.1 se α é uma fórmula **específica**
(e qual) — se for, computar Φ_{N,k} diretamente a partir dela; se o
artigo também a deixa paramétrica, provar ou refutar um lema estrutural
sobre os padrões de falsificadores de α_i (por exemplo, se (S3)+Ref_P
os restringem — hoje, nenhum argumento). Sem isso, o caso de
sobreposição de B-std permanece (C).

---

## §3. Resumo dos vereditos

| Item | Antes (abertos.md) | Agora |
|---|---|---|
| Condição de disparo (alternativa-total) | G vs L, (C) | **L fixada (P)** — D-L, §1.3 |
| (E-v) para N_{i₀} (alternativa-total) | (C) — G refuta, L prova | **Provada (P)** — E1-alt, §1.5 |
| Ramo-G (abertos §1.2) | teorema condicional a G | Condicional a leitura **rejeitada** — não decide (E-v) |
| Ramo-L (abertos §1.3) | prova com lacuna | **Reparado (P)** — E-flex⁺⁺, §1.4 |
| Φ_{N,i}, N = ⟨a_1⟩, i ≠ k | (C) | **Satisfazível (P)** — §2.4(a) |
| Φ_{N,k}, N = ⟨a_1⟩ | (C) | **(C)** — barreira de estrutura de α, §2.4(b) |
| B-std, N = ⟨a_1⟩ com átomo fora de α_0, α_1 | (C) | **Vale (P)** — §2.5 |
| B-std em geral | (C) | **(C)** — caso de sobreposição aberto |
| E1 no alcance padrão | (C) | **Não estendida por este teste** — §2.6 |

## §4. O que fica em aberto (atualização de `c-coord-abertos.md`)

1. **(E-v) — FECHADO (P)** para N_{i₀} sob R1 (Teorema E1) e sob a
   alternativa-total (E1-alt). A condição de disparo está fixada (L).
2. **B-std — aberto (C)**, reduzido agora a: decidir Φ_{N,i} nos casos de
   sobreposição (i = k), o que exige a estrutura concreta de α
   (§2.7). Novos casos (P): nomes de um espelho fora de α_0, α_1.
3. **(C-coord) como hipótese explícita (rota D)** — ressurge como reparo
   também para a alternativa-total (§1.5). Continua descartada como rota
   de ataque (decisão de 10/12), disponível como reparo.
4. **N.2/N.3, R-α, R-β, H-χ, Q-compactness — (C), inalterados.**
   E-flex bloqueia a rota H1/passo (2) para decidir (C1′) exceto
   condicionalmente a (C-coord) como hipótese explícita.
5. **Próxima tarefa concreta:** identificar a estrutura de α em [K19]
   Problema 2.1 (§2.7) — é o passo que decide o caso de sobreposição
   de B-std. Em paralelo, registrar no dossiê (após aprovação) a
   restrição de escopo do "Sentido" de H1 §1.1 e a fixação D-L.
