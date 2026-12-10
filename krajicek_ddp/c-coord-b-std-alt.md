# (C-coord): B-std-alt falha e E1-alt estende-se ao padrão

**Data:** 10/12/2026
**Tarefa:** fechar B-std-alt — o análogo de B-std sob a leitura
alternativa-total — o único item da DD16 que `c-coord-q-alfa-k.md` §9
deixou aberto (C) depois que E1 se estendeu ao padrão sob R1.
**Base:** `c-coord-q-alfa-k.md` (§§3–5, 9), `c-coord-disparo-phi.md`
(§1, definição D-L e Teorema E1-alt), `c-coord-abertos.md` (§§1–2, 5),
`c-coord-rota-e.md` (§8, E-flex e E-flex⁺⁺) e os arquivos do dossiê
`H1_colecao_refutacao.md`, `J2_ponto_fixo.md`, `M_canto_adversarial.md`
(clone de leitura em `/tmp/gk-dd16`, dossiê em INDICE v6.64, sem nenhuma
alteração no GitHub). Nada neste documento toca o GitHub nem Krajíček.
**Classificação:** (A) = afirmação de fonte / axioma; (P) = provado;
(C) = conjectura / aberto.

---

## §0. Vereditos

| Questão | Veredito |
|---|---|
| **B-std-alt** — para todo nome padrão N, (C-coord)^tot-alt vale? | **FALHA (P)** — para N = ⟨a_c⟩, no modelo de (Q-α_k) (§4). |
| **E1-alt estende-se ao padrão?** | **SIM (P)** — ¬(C-coord)^tot-alt vale com nome padrão (§4). |
| **Cirurgia nova?** | **Não** — o mesmo modelo de `c-coord-q-alfa-k.md` §5 faz o trabalho (§2); só falta um lema de ultrafiltro (§3), no estilo E-flex⁺⁺ mas mais simples. |
| **Dependência de leitura** | O resultado vale sob **L**, a leitura fixada (D-L). Sob G (rejeitada), a construção não dispara — §5. |

**O que decide B-std-alt.** Não é uma nova cirurgia em α nem um novo
E-flex: é a combinação de duas coisas já provadas — a **prescrição**
do modelo de (Q-α_k) (todo falsificador de α′′_0 tem c = 0) com o
**disparo local** D-L (o disjuncto de q só precisa concordar com v nos
espelhos que ele lê). Sob L, o disjuncto de índice 1 dispara sob um
ν_G com ν_G(N) = 0, porque o átomo c não pertence a α_1 — e nenhum
disjuncto de índice 0 pode disparar, porque a prescrição o impede.
A assimetria é exatamente a mesma que refutou B-std sob R1; a única
novidade é escolher o genérico G de modo que o disparo local aconteça.

---

## §1. A pergunta, precisada

### §1.1 (C-coord) sob a alternativa-total

Sob a leitura alternativa-total, com a condição de disparo fixada
**D-L** (`c-coord-disparo-phi.md` §1.3), o disjuncto de q (total,
q ∈ M) dispara sob v ⟺

> Fals(q, (α)_{code(N,q)}) = 1 ∧ ∀s ∈ at((α)_{code(N,q)}) (q(s) = v(a_s)).

Defina, para v atribuição a p, o conjunto dos **índices que disparam
sob v**:

> F_N(v) := { code(N,q) : q ∈ M dispara sob v }.

Então ν_G(τ_N) = 1 ⟺ F_N(ν_G) ≠ ∅, e a coordenação sob a
alternativa-total é a sentença:

> **(C-coord)^tot-alt:** para todo M_0 ⊨ T_S, todo G universal e todo
> nome N ∈ Names_M(p): (ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1) ⟹
> ν_G(N) ∈ F_N(ν_G),

isto é, algum disjuncto que dispara tem índice igual a ν_G(N).
A negação é: existe M_0, G universal e N com ν_G(δ_N) = 1,
F_N(ν_G) ≠ ∅ e ν_G(N) ∉ F_N(ν_G).

### §1.2 B-std-alt

> **B-std-alt:** para todo nome **padrão** N e todo M_0 ⊨ T_S,
> (C-coord)^tot-alt vale para N.

Como em `c-coord-abertos.md` §2.1 (caso R1), B-std-alt é uma afirmação
universal sobre modelos — um contra-modelo a refuta (cf. H-38 em
`c-coord-q-alfa-k.md` §10). A redução que falta estabelecer aqui não é
uma equivalência com W_N (que é R1-específica: sob a alternativa, o
que importa não é o conjunto dos índices falsificáveis, e sim o
conjunto dos índices que **disparam sob ν_G**, que depende de ν_G) —
é a negação direta de §1.1, que é o que §4 prova.

**Diferença estrutural em relação a R1 (P).** Sob R1, W_N é fixo (não
depende de v): basta um q falsificador com o índice certo. Sob a
alternativa-total, F_N(v) depende de v: o q tem de falsificar **e**
concordar com v nos espelhos lidos. Um índice pode estar em W_N e
fora de F_N(v) para um dado v — é por isso que B-std-alt não segue
de B-std e precisava de prova própria. O lema de §3 é o que fecha
essa lacuna: escolhe-se G de modo que o acordo aconteça.

---

## §2. O modelo: o mesmo de (Q-α_k), sem cirurgia nova

Trabalha-se no modelo final de `c-coord-q-alfa-k.md` §5:
(M_0, π′′, α′′) ⊨ S, sob (ST), com átomo fresco c ∈ at((α′′)_0)
e prescrição **Presc(c, 0, 0)**:

> todo falsificador de (α′′)_0 tem c = 0 — equivalentemente,
> ((c ↔ 0) → (α′′)_0) ∈ TAUT: toda atribuição com c = 0 satisfaz
> (α′′)_0.

Fatos reutilizados (P), todos de `c-coord-q-alfa-k.md` §5 e
`c-coord-disparo-phi.md` §2:

- **(F1)** c é fresco em α (Lema FA): c ∉ at(α_i) para todo i,
  em particular **c ∉ at((α′′)_1)**; e (α′′)_1 = α_1 (a cirurgia
  não tocou α_1).
- **(F2)** (S4) dá um falsificador y* ∈ M_0 de (α′′)_1.
- **(F3)** N := ⟨a_c⟩ é padrão (ℓ = 1, sup(N) = {a_c}
  padrão-finito); R(N) = {0,1} ⊆ m; S_N^univ = {0,1}
  (argumento de `c-coord-disparo-phi.md` §2.2, que não depende
  de α).
- **(F4)** Sob R1, W_N = {1} no modelo final (q-alfa-k §5):
  0 ∉ W_N pela prescrição; 1 ∈ W_N por y* estendido com c = 1.

Nada aqui é novo. O trabalho novo é só §3 (escolher G) e §4
(verificar o disparo e a não-coordenação).

---

## §3. Lema (G-alt, P)

**Lema G-alt (P).** No modelo de §2, seja y* ∈ M_0 um falsificador
de (α′′)_1. Existe G universal com **ν_G(a_c) = 0** e
**ν_G = y* nos espelhos de at((α′′)_1)** (isto é, ν_G(a_s) = y*(s)
para todo s ∈ at((α′′)_1)).

*Prova.* Mesmo framework de E-flex (`c-coord-rota-e.md` §8.3–§8.4)
e de E-flex⁺⁺ (`c-coord-disparo-phi.md` §1.4): o poset é B(p),
o filtro é gerado por uma semente mais as constantes-1, e Claims 1–2
(teorema do ideal primo) dão o ultrafiltro — que é universal
(EF-fechado + constantes-1). Semente:

> S := {[¬a_c]} ∪ L ∪ {constantes-1},

onde L é a família de literais que forçam o acordo com y* em
at((α′′)_1): {[a_s] : s ∈ at((α′′)_1), y*(s) = 1} ∪
{[¬a_s] : s ∈ at((α′′)_1), y*(s) = 0}.

Todo subconjunto **padrão-finito** de S é satisfazível em M_0,
com uma **única testemunha** w (nenhuma coleção é preciso):
w := y* em at((α′′)_1), w(a_c) = 0, 0 no resto. Não há conflito:
c ∉ at((α′′)_1) por (F1), logo w(a_c) = 0 não colide com w = y*
em at((α′′)_1); as constantes-1 são tautologias, satisfeitas por
qualquer w. Logo o filtro gerado é próprio; o ultrafiltro G o
estende; ν_G(a_c) = 0 (pois [¬a_c] ∈ G) e ν_G = y* nos espelhos
de at((α′′)_1) (todos os literais de L estão em G). ∎

**Observação.** A semente aqui é mais simples que a de E-flex⁺⁺:
não há T (nada sobre s(ν_G)) nem ¬α_{i*} — só o valor de a_c e o
acordo com y*. O preço pago é o mesmo de sempre (filtro próprio
por testemunha padrão-finita + Claims 1–2), e a observação de
`c-coord-rota-e.md` §8 sobre "finito = padrão-finito" aplica-se
da mesma forma (ambiguidade 7, resolvida lá).

---

## §4. Teorema (B-std-alt falha; E1-alt estende-se ao padrão, P)

**Teorema (P).** Seja G dado pelo Lema G-alt (§3) e N = ⟨a_c⟩.
Então ν_G(δ_N) = 1, ν_G(τ_N) = 1, e ν_G(N) ∉ F_N(ν_G).
Logo ¬(C-coord)^tot-alt vale com **nome padrão** — B-std-alt
falha e o Teorema E1-alt estende-se ao alcance padrão.

*Prova.* Seja y* como em §3 e defina q′ ∈ M_0 total por montagem
p-tempo ((S2), dois pedaços): q′ := y* em at((α′′)_1),
q′(a_c) = 1, 0 no resto.

1. **ν_G(δ_N) = 1 (P).** ν_G(N) = ν_G(a_c) = 0 < m (Lema G-alt;
   m não-padrão, M.0).
2. **ν_G(τ_N) = 1 (P).** O disjuncto de q′ dispara sob ν_G, por D-L:
   - code(N, q′) = q′(a_c) = 1, logo (α)_{code(N,q′)} = (α′′)_1;
   - Fals(q′, (α′′)_1) = 1, pois q′ = y* em at((α′′)_1) e y*
     falsifica (α′′)_1 (localidade);
   - q′ concorda com ν_G nos espelhos de at((α′′)_1): ambos são
     y* ali (q′ por construção; ν_G pelo Lema G-alt).
   Logo 1 ∈ F_N(ν_G), em particular F_N(ν_G) ≠ ∅, isto é,
   ν_G(τ_N) = 1.
3. **ν_G(N) ∉ F_N(ν_G) (P).** ν_G(N) = 0. Suponha, por absurdo,
   que algum q ∈ M dispare sob ν_G com code(N, q) = 0. Então
   q(a_c) = 0 e Fals(q, (α′′)_0) = 1. Mas q(a_c) = 0 significa,
   pela correspondência de espelhos (H1 §1.1, (A)), que a
   atribuição correspondente em At(α′′) tem c = 0 — e pela
   prescrição Presc(c, 0, 0) (§2), toda atribuição com c = 0
   **satisfaz** (α′′)_0. Contradição com Fals(q, (α′′)_0) = 1.
   Logo 0 ∉ F_N(ν_G).

De (1)–(3): ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1, mas nenhum disjuncto
que dispara tem índice ν_G(N) = 0. Isto é ¬(C-coord)^tot-alt
para o nome padrão N. Como B-std-alt quantifica sobre todos os
modelos de S e todos os nomes padrão, um contra-modelo a refuta.
∎

**Corolário (o "Sentido" sob a alternativa-total, P).** A direção
⟹ do "Sentido" de H1 §1.1 — a coordenação — falha agora também
no **alcance padrão** sob a alternativa-total (antes, só no
não-padrão, via N_{i₀}). Somada à refutação de ⟸ por N_s
(`c-coord-abertos.md` §3, que vale sob a alternativa-total
também, pelo trap fechado sob merge+(a)), o "Sentido" falha nas
duas direções também no padrão sob a alternativa-total — com a
ressalva de §5: tudo isto é sob a leitura L, a adotada pelo dossiê.

---

## §5. Dependência de leitura: por que fixar L foi decisivo

**Sob G (rejeitada), a construção de §4 não dispara (P).** A
leitura G exige acordo com v em **todos** os espelhos. O q′ de §4
tem q′(a_c) = 1, enquanto ν_G(a_c) = 0 — logo q′ **não** dispararia
sob G, e ν_G(τ_N) = 1 não estaria estabelecido por este q′ (de
fato, sob G nenhum disjuncto dispara sob este ν_G: disparar
exigiria q = ν_G em todos os espelhos, em particular q(a_c) = 0,
e aí Fals(q, (α′′)_0) = 1 é impossível pela prescrição — o mesmo
argumento de §4(3) — e os demais índices exigiriam falsificar
α_i com q = ν_G em tudo, o que não é dado). B-std-alt sob G é
uma questão **diferente**, e permanece (C) — mas G foi rejeitada
como leitura do dossiê (`c-coord-disparo-phi.md` §1.3, por (E1)
e (E2)), de modo que essa questão não decide (E-v) nem B-std-alt
no sentido adotado.

**A lição (P).** A fixação de D-L não foi um detalhe de notação:
ela é o que torna o disparo de q′ possível. Sob L, o disjuncto
só lê os espelhos de at(α_1) — e c não está lá, de modo que o
desacordo em a_c (q′(a_c) = 1 vs. ν_G(a_c) = 0) é **invisível**
para o disjuncto. É exatamente essa invisibilidade que a
prescrição explora: o índice é calculado em q (code = 1), mas
ν_G(N) = 0, e o disjuncto não vê a divergência. Sob R1, o mesmo
fenômeno aparecia como W_N = {1} ∌ 0; sob a alternativa-total,
ele reaparece como 1 ∈ F_N(ν_G) ∌ 0 — com o custo adicional do
Lema G-alt, que alinha ν_G com y* onde o disjuncto lê.

---

## §6. O que muda: DD16 e o que fica aberto

**DD16 — atualização proposta (não aplicada ao GitHub; aguardar
aprovação de Euzébio).** Em `c-coord-q-alfa-k.md` §9, DD16 registrava
"B-std-alt (leitura alternativa-total) aberto". Com este documento:

- **B-std-alt: refutado (P)** — este documento, §4.
- **E1-alt: estendido ao padrão (P)** — este documento, §4.
- **DD16 (nova formulação):** "E1 fechado (P) e estendido ao padrão
  (P) sob R1 e sob a alternativa-total; B-std refutado (P) e
  B-std-alt refutado (P); (E-v) provada (P) sob R1 e sob a
  alternativa-total. Abertos (C): N.2/N.3, R-α, R-β, H-χ,
  Q-compactness (inalterados)."

**O que fica aberto (C), inalterado:**

- N.2/N.3, R-α, R-β, H-χ, Q-compactness — nada neste documento os
  toca. A lição metodológica de `c-coord-q-alfa-k.md` §8
  (enfraquecimento vs. omissão) continua valendo como guia para
  R-α; o Lema G-alt é mais um exemplo de construção por ultrafiltro
  no framework B(p)/padrão-finito, não um modelo-base — logo não
  transfere nada para R-α, como já registrado em
  `c-coord-abertos.md` §4.
- **B-std-alt sob G** — (C), mas moot: G é leitura rejeitada (§5).
- **O flip (Caso 2)** — condicional ao fecho por substituição de
  pps fortes (`c-coord-q-alfa-k.md` §6); item de checagem em
  [Kra25, Thm. 2.4.4], sem urgência, não usado aqui.
- **Registro da restrição de escopo do "Sentido" de H1 §1.1** —
  item pendente desde `c-coord-abertos.md` §5; agora mais forte
  (§4, corolário): a restrição vale também no padrão sob a
  alternativa-total.

**Próximos passos sugeridos (para decisão de Euzébio):**

1. Registrar a atualização de DD16 no dossiê (INDICE v6.65) —
   após aprovação do conteúdo deste documento.
2. Auditoria do gap de N3 §2.4 contra o framework B(p)/padrão-finito
   (item pendente desde `c-coord-abertos.md` §5) — o próximo
   item substantivo da DD16 que resta, com afinidade com R-α.
3. O modelo Lean toy (`lean4/CcoordToy.lean`, proposto, não
   tentado) — agora com mais um teorema a modelar (a cirurgia é
   elementar; o Lema G-alt é filtro + ultrafiltro, fora do
   alcance do toy).

---

## §7. Referee hostil interno

**H-42 — O q′ está mesmo em M?** q′ é montado por função PV a
partir de y* ∈ M_0 e de constantes (0/1) — dois pedaços, colagem
padrão-finita por (S2). *Resposta:* sim — o mesmo tipo de montagem
usado em `c-coord-disparo-phi.md` §1.4 (ramo-L reparado) e em
`c-coord-q-alfa-k.md` §5 (1 ∈ W_N). Nenhuma coleção não-padrão.

**H-43 — ν_G = y* em at((α′′)_1) exige acordo em não-padrão-muitos
átomos — o ultrafiltro entrega isso?** *Resposta:* sim — cada
literal de L é um elemento do filtro individualmente; o ultrafiltro
contém todos eles (o filtro gerado contém cada gerador). Não há
enumeração nem limite: é o teorema do ideal primo, não uma
construção por densos (a correção de framework de
`c-coord-rota-e.md` §8.1). A testemunha w satisfaz todo subconjunto
padrão-finito de uma só vez, logo o filtro é próprio.

**H-44 — A prescrição fala de atribuições a At(α′′), mas o disparo
fala de q sobre espelhos — a transferência é legítima?**
*Resposta:* sim — é a correspondência de espelhos de H1 §1.1 (A),
já usada em `c-coord-q-alfa-k.md` §5 para o mesmo passo (0 ∉ W_N).
Fals(q, (α′′)_0) = 1 significa que a atribuição correspondente
falsifica (α′′)_0; com c = 0, a prescrição diz que ela satisfaz.
A contradição é no nível da atribuição correspondente, não dos
espelhos.

**H-45 — B-std-alt é universal sobre modelos?** *Resposta:* sim —
(C-coord)^tot-alt é "para todo M_0 ⊨ T_S, todo G universal, todo N"
(§1.1, como `q1-plano-fechamento.md` §8 para o caso R1), e B-std-alt
restringe N aos padrão. Um contra-modelo (o de (Q-α_k), sob (ST))
refuta a afirmação universal. O modelo é legítimo (sob (ST)); a
refutação vale no mesmo sentido que a de B-std em q-alfa-k §5.

**H-46 — O resultado depende de a_c ser o átomo fresco — e se α_1
contivesse c?** *Resposta:* impossível por construção — c é fresco
em α inteira (Lema FA), e a cirurgia que cria a prescrição modifica
só α_0. (F1) é (P), não hipótese. Se outro modelo de S⁺ fosse usado
(sem átomo fresco), o argumento precisaria de c ∉ at(α_1) — que é
exatamente o que o Lema FA entrega.

**H-47 — Sob a alternativa-total, ν_G(τ_N) = 1 não exige também
ν_G(δ_N) = 1 para a coordenação?** *Resposta:* a coordenação
(§1.1) tem antecedente ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1 — ambos valem
aqui (§4(1)–(2)), logo o antecedente está satisfeito e a falha é
genuína, não vacuidade do antecedente.

**H-48 — O Lema G-alt usa Claims 1–2 de [Kra98] — a mesma fonte
de E-flex?** *Resposta:* sim, exatamente a mesma (poset B(p),
filtro + ultrafiltro, Claims 1–2 de [Kra98, Thm. 4.1], via
`G1_log_forcing.md` §1.1 e `G_CONTEXTO_FORCING.md` §1.3). Nenhuma
hipótese nova sobre [Kra98] é introduzida; a semente é até mais
simples que a de E-flex⁺⁺.

---

## §8. Fontes

- **Dossiê (clone `/tmp/gk-dd16`, INDICE v6.64):** H1 §1.1
  (definição de τ_N, correspondência de espelhos); J2 §2 (nomes,
  K-FP′, Nota sobre compatibilidade); M §2 (N_s); N2 §2.4
  (lema (∗′) = R-α); N3 §§2.4, 3.1 (compacidade + Henkin + χ≡⊤,
  gap de separação).
- **[K19] v5, §1 (A, verificado por leitura direta em 10/12/2026):**
  pps forte = extensão de EF; hipótese (ST); passo (2) do Teorema 3
  (consistência de S por KPT).
- **[Kra98, Thm. 4.1] (A, via `G1_log_forcing.md` §1.1 e
  `G_CONTEXTO_FORCING.md` §1.3):** poset B(p), Claims 1–2
  (filtro + ultrafiltro, universalidade).
- **Documentos da meta:** `c-coord-q-alfa-k.md` (§§3–5: Lema FA,
  Lema M, Teorema (Q-α_k), W_N = {1}; §9: DD16, B-std-alt aberto);
  `c-coord-disparo-phi.md` (§1: D-L, E-flex⁺⁺, E1-alt; §2: N = ⟨a_1⟩,
  S_N^univ, dicotomia de Φ); `c-coord-abertos.md` (§§1–5: (E-v),
  B-std, redução R1, DD16); `c-coord-rota-e.md` (§8: E-flex,
  Teorema E1, framework B(p)/padrão-finito); `q1-plano-fechamento.md`
  (§8: (C-coord) formal).
