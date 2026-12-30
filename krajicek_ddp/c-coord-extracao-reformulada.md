# A extração reformulada — sem o Cor. 2.2 como premissa, condicional a (Q-aut) SIM

**Data:** 10/12/2026. **Status:** extração reformulada **ABERTA (C)** — com a forma-estudante **IMPOSSÍVEL (P)** e as demais formas sem rota viva. Nada no GitHub; Krajíček não contatado.

**Documentos anteriores:** `c-coord-q-aut.md` (§6 — a extração órfã de premissa); `c-coord-fixar-d.md` (D fixado; (Q-aut) como fato sobre o código α); `c-coord-q-reach.md` (K-equiv exato; N.2/N.3 com (Q-aut) entre os travamentos — (∗′_fin) e R-β são independentes, v6.74–6.76); `c-coord-q-compactness.md` (§§1, 5, 6 — o papel da extração na alternativa (A) de H1 §3.3); `c-coord-n2-n3-k1-k3.md` (Teorema G0; (K1) ⟺ (Q-aut)); `c-coord-q-w.md` (o `T_f` de `N_s`; Q-compactness provada); `H1_colecao_refutacao.md` §§1.2–1.3, 2.1–2.2, 3.1–3.3, §4, §5.

**Classificação:** **(A)** = afirmação de fonte; **(P)** = leitura própria verificada a partir da fonte; **(C)** = conjectura / questão aberta. Nada marcado (P) aqui é "provado" fora do escopo indicado.

---

## 0. Veredito em uma tabela

| Item | Veredito |
|---|---|
| Extração original (via Cor. 2.2 de `T_f`) | **MORTA (P)** — premissa impossível; derivação quebrada na raiz (`c-coord-q-aut.md` §§2–4) |
| Extração reformulada E*-S (estudante) | **IMPOSSÍVEL (P)** — §4.1 |
| Extração reformulada E*-φ (interna) | **ABERTA (C)** — sem rota visível; aponta para o lado errado — §4.2 |
| Extração reformulada E*-C (circuito) | **ABERTA (C)** — duplamente condicional; padrão [Kra98] sem transferência exibida — §4.3 |
| Candidato X (refutação P-bounded) | **ABERTO (C)** — obstáculo exato: a parte `¬τ_{N_s}` — §4.4 |
| Alternativa (A) de H1 §3.3 | **BLOQUEADA (C)** — Q-compactness provada (P); extração sem rota viva — §5 |
| N.2/N.3 (dicotomia) | **(C), inalterada** — (C1′) segue aberta; rotas vivas: R-α e R-β — §5 |

---

## 1. O que a extração deveria fazer

### 1.1 A redução de H1 §3.3 (P)

H1 §3.3, Proposição 3.1 (A), enuncia a redução honesta:

> Fechar a reductio do Teorema 4 corrigido sob `NP=coNP` é **equivalente** a um dos dois: **(A)** provar **Q-compactness afirmativa** (existe `T_f` finito refutado internamente) **e** a extração de contradição do Cor. 2.2 sob p-boundedness/completude (candidato `X`: a refutação é `P`-bounded em tamanho — `≤ poly(|α|)` — tornando-a objeto de busca do estudante — `(C)`); **ou (B)** aceitar a alternativa de Q-compactness (só refutações "globais", não-padrões) — aí nada finito se extrai e a rota forcing/claim é **estruturalmente inalcançável** do lado de `M`.

A reductio em questão é a do Teorema 4 de [K19] (Teorema 3 em v5): assumir (ST) e `NP=coNP` e derivar uma contradição. Os passos (3)–(5) do artigo deveriam produzir essa contradição; G1/G2 mostraram que o passo (5) é impossível — a configuração que ele exige (um `M′ ⊨ T_PV` com `(¬φ) ∈ SAT` e `(F-sent)`, ou um `M*` com (8) e `i_0 ∈ M*`) é **falsa em ZFC** (G2, Thm 2.1 e Cor. 2.2, (P)). A reductio corrigida precisa, portanto, de outra rota para a contradição — e a Prop. 3.1 diz que essa rota é (A) ou (B).

### 1.2 O que mudou desde H1 §3.3 (P)

- **(B) está REFUTADA (P).** `c-coord-q-w.md` §4: (Q-W) SIM — o `T_f = {δ_{N_s} → τ_{N_s}}` é unitário, está em `𝒯`, e é refutado internamente (`[⋀T_f] = 0` em `B(p)`). Logo Q-compactness vale e (B) ⟺ ¬Q-compactness cai.
- **Q-compactness está PROVADA (P)** pelo mesmo `T_f`, e o Teorema 1.1 (no-G) segue via Q-equiv.
- Resta, portanto, **só a extração** — o segundo ingrediente de (A). É o último `(C)` da cadeia, nas palavras de H1 §4 item 3: "o objeto cuja extração sob p-boundedness é o último (C) da cadeia".

### 1.3 O que a extração deveria entregar — e a especificação incompleta (P)

A extração deveria: **da autologia em índice novo, produzir uma contradição com (ST) + `NP=coNP`**, fechando a reductio. Mas H1 não enuncia a extração como um teorema preciso — ela é especificada apenas pelo candidato X ("a refutação é P-bounded, tornando-a objeto de busca do estudante"). Isso deixa três perguntas sem resposta na especificação original:

1. **Qual contradição?** Com (ST) (via um estudante), com o passo (1) do no-G, ou com uma hipótese sobre `M` (via um circuito)?
2. **O que o estudante faz com a refutação?** X diz que a refutação se torna "objeto de busca do estudante" — mas encontrar a refutação não é, por si só, uma contradição: a refutação é uma derivação EF sobre um nome específico (`N_s`), que não entrega nenhum índice ao estudante.
3. **Qual é a premissa exata?** A autologia vinha do Cor. 2.2 — que não segue de `T_f` (§2). Sem premissa, não há o que extrair.

O §3 deste documento resolve (3) tomando (Q-aut) SIM como hipótese, e resolve (1) desambiguando a extração em três formas. A pergunta (2) permanece sem resposta — e é parte do veredito (§4.4).

---

## 2. Por que a versão original está quebrada (P)

A versão original da extração tinha como premissa o **Cor. 2.2** (H1 §2.2, condicional): sob a hipótese de existir `T_f` refutante, existe `v` com `i := code(N_j,v) ∈ M`, `i < m`, tal que `(α)_i` não tem falsificador real — uma autologia em índice novo. A cadeia de derivação era (H1 §2.2, corrigido pelo referee S2/S3):

1. **Thm 2.1:** `T_f` refutante + "todos os `N_j` cobertos" ⟹ `EF ⊢ φ` em `M`, contradizendo o item (1). Logo todo `T_f` refutante usa algum candidato **não-coberto**.
2. De `N_j` não-coberto, extrair `v` com `i := code(N_j,v)` novo e `(α)_i` sem falsificador real.

Cada elo está quebrado (`c-coord-q-aut.md` §§2–4, (P)):

- **"Coberto" é trivial (P).** Todo nome é coberto, por (S4): para todo `v` com `code(N,v) ∈ M_0` e `code(N,v) < m`, (S4) + absolutidade de `Fals` dão um falsificador real de `(α)_{code(N,v)}`. A hipótese "todos os `N_j` cobertos" do Thm 2.1 é **vacua** — vale sempre, para todo `T_f`.
- **O Thm 2.1 original é FALSO (P), não só lacunar.** Testemunha: o `T_f = {δ_{N_s} → τ_{N_s}}` de (Q-W) é refutante, seu único nome `N_s` é coberto, e o item (1) vale — o teorema concluiria `EF ⊢ φ`, contra o item (1). A prova falha na "união compatível": para `N_s`, o falsificador de `(α)_{s(x)}` é **incompatível** com `x`, que satisfaz `(α)_{s(x)}` pela definição do seletor. (Caveat: sob a convenção operativa de `[τ_N]` — Ambiguidade 9; sob a leitura literal de H1 §1.1, o teorema volta a ser apenas lacunar.)
- **A derivação do Cor. 2.2 está quebrada na raiz (P).** O Cor. 2.2 deriva de "algum `N_j` não-coberto" — e nenhum nome é não-coberto. A premissa da derivação é impossível. Além disso, "existe `v` com `i ∈ M` e `i ∉ M`" é incoerente como escrito.
- **A versão corrigida do Thm 2.1 não salva a premissa (P).** O Thm 2.1-corrigido (com a hipótese exata (J), `c-coord-q-compactness.md` §5) sobrevive — mas **todo `T_f` refutante viola (J)**, incluindo o `T_f` de (Q-W). Logo a versão corrigida tampouco produz autologia a partir de `T_f`.

**Consequência (P):** a extração original fica **órfã de premissa** — não há autologia de onde extrair (`c-coord-q-aut.md` §6). A rota H1 para (C1′) não é "falta só a extração"; é "falta a autologia (questão sobre `D`) **e** a extração".

---

## 3. A extração reformulada — condicional a (Q-aut) SIM

> **Nota editorial (30/12/2026 — Amb. 11, decisão de Euzébio: (K3) + reformulação (d)).**
> Nenhuma estipulação (K1) é adotada: (Q-aut) permanece aberta como fato sobre o código
> `α`, por modelo. Todo enunciado da rota H1 neste documento que invoca autologia deve
> ser lido com **(Q-aut) SIM como hipótese explícita sobre `α`** — parâmetro declarado
> do dossiê, não teorema pendente. Os travamentos de N.2/N.3 são três e independentes:
> (Q-aut), (∗′_fin) e R-β.

### 3.1 A nova premissa (P)

A premissa substituta é **(Q-aut) SIM como hipótese**: existe `i < m` em `M[G]`, com `i ∉ M_0`, tal que `(α)_i` não tem falsificador em `M_0` — isto é, `D(α,i)` é uma tautologia no sentido de `M_0`. Com `D` fixado como projeção de lista (`c-coord-fixar-d.md`, (P)), (Q-aut) é um fato sobre o código `α` (Ambiguidade 11), não sobre os axiomas (S1)–(S4). A fixação de `D` não decide (Q-aut) — ela apenas localiza a pergunta.

Duas leituras da premissa, que a extração precisa distinguir (P):

- **(a) Autologia semântica em `M_0`:** nenhum `y ∈ M_0` falsifica `(α)_i`. É o que (Q-aut) SIM afirma.
- **(b) Tautologia em `M[G]`:** nenhum `y ∈ M[G]` falsifica `(α)_i`. É o que o professor precisaria falhar para que o estudante vencesse no índice novo — e (a) **não implica** (b): `M[G]` tem mais atribuições que `M_0`.

A variante provada (`EF ⊢ Taut((α)_i)`) é mais forte que (a) (`c-coord-q-aut.md` §5.3, (P)): se `EF ⊢ Taut((α)_i)`, então nenhum `y ∈ M_0` falsifica `(α)_i`. Mas a recíproca falha. A extração reformulada toma (a) como premissa — a forma mais fraca — e registra onde (b) seria necessária.

Também H1 §3.1: sob `NP=coNP`, `P` strong p-bounded completo é plausível **(C)**; então a autologia tem `P`-prova real — "uma resolução real de `(π, α, m)` em índice novo". Registre-se: "P-prova real" aqui é (C) em dois sentidos — depende de `NP=coNP` e da completude de `P`, e o sentido de "tautologia" ao qual a completude se aplica é o da leitura (a) ou (b) conforme o caso (§4.1).

### 3.2 Enunciado reformulado E* (P)

> **Extração reformulada E*.** Sejam `M_0 ⊨ T_S`, `NP=coNP`, `P` strong p-bounded completo, e **(Q-aut) SIM** (leitura (a)). Então, da autologia `(α)_i` em índice novo `i`, extrai-se uma **contradição com (ST) + `NP=coNP`** — fechando a reductio do Teorema 4 corrigido.

Como H1 não fixa o que "extrair uma contradição" significa, E* se desambigua em três formas — cada uma com hipóteses exatas e entrega precisa. São as únicas três formas que H1/G2 especificam ou sugerem:

| Forma | Hipóteses (além de `M_0 ⊨ T_S`, `NP=coNP`, `P` p-bounded completo, (Q-aut) SIM) | Entrega |
|---|---|---|
| **E*-S (estudante)** | — | Funções p-tempo que computam os movimentos de um estudante que resolve `DD_P` em `O(1)` rodadas — contradizendo (ST) |
| **E*-φ (interna)** | — | `EF ⊢ φ` em `M_0`, combinada com algo que produza contradição (a combinar — ver §4.2) |
| **E*-C (circuito)** | `SAT_n(M_0)` não é reconhecível por circuito em `M_0` (hipótese adicional de [Kra98], **não** assumida para `M_0`) | Circuito de tamanho `≤ poly(|α|)` em `M_0` reconhecendo `SAT_n(M_0)` — contradizendo a hipótese |
| **Candidato X** | — | A refutação EF de `{δ_{N_s} → τ_{N_s}}` tem tamanho `≤ poly(|α|)` — tornando-a objeto de busca do estudante |

Observações sobre o enunciado (P):

- As três formas **não são equivalentes** — e H1 não diz qual delas é "a" extração. Julgá-las separadamente é o conteúdo do §4.
- E*-S é a forma que contradiz (ST) diretamente: (ST) diz que nenhum estudante p-tempo resolve `DD_P` em `O(1)` rodadas; exibir um é a contradição. O protocolo S-T (`A_teoremas_exatos.md` §1.5, (A)): o estudante propõe candidatos `i_1, i_2, …`; o professor, arbitrário e sem restrição de tempo, refuta cada candidato errado com um contra-exemplo `w` (um falsificador); o estudante vence quando propõe um `i` correto.
- E*-φ é a forma que H1 §2.2 visava (`EF ⊢ φ` contradizendo o item (1)) — mas o item (1) é uma afirmação sobre `M[G]`, não sobre `M_0`, e a combinação que produziria contradição nunca é especificada (§4.2).
- E*-C é a forma recomendada por G2 §2.6 como "o ataque para a próxima rodada": o padrão de [Kra98, Claim 1] (refutação ⟹ circuito para `SAT_n(M)`).
- O candidato X não é, por si só, uma extração: é uma afirmação de tamanho sobre a refutação do `T_f` de (Q-W). Sua relação com E* é tratada no §4.4.

### 3.3 O que a extração precisa — e o que ela não precisa (P)

- **Precisa:** da autologia (agora hipótese, não derivação); de `NP=coNP` + completude de `P` (para a P-prova da autologia); e de um mecanismo que converta a autologia (ou a refutação) numa contradição.
- **Não precisa:** do Cor. 2.2 como derivação; de (C-coord) — a extração não passa pelo passo (2) do no-G; de nenhum `T_f` além do de (Q-W), que já existe.
- **Não precisa (e não pode usar):** de (C1′) — a extração é o *meio* de decidir (C1′), não pode assumi-la.

---

## 4. Tentativa de prova — onde cada forma trava

### 4.1 E*-S (estudante): IMPOSSÍVEL (P)

> **Teorema (E*-S impossível, (P)).** Nenhum estudante p-tempo vence `DD_P` na entrada `(π, α, m)` em `M_0` — em número algum de rodadas, quanto mais `O(1)`. Em particular, a autologia não produz estudante algum.

**Prova.** Dois lemas, ambos (P):

- **Lema 1 (nenhum índice antigo é resposta válida).** Para todo `j ∈ M_0`, `j < m`, `(α)_j` tem falsificador em `M_0`, por (S4) — e a avaliação é absoluta (`Fals` p-tempo). No protocolo S-T, o professor refuta o candidato `j` enviando esse falsificador como contra-exemplo. Logo todo candidato antigo perde a rodada.
- **Lema 2 (as saídas do estudante estão em `M_0`).** Os movimentos do estudante são computados por funções p-tempo. Em `M_0`, `M_0 ⊨ PV` fecha `M_0` sob funções p-tempo (referee S4 em H1 §3.2, (A)); um estudante real propõe inteiros padrão, que estão em `M_0`. Em ambos os sentidos, cada candidato proposto `i` satisfaz `i ∈ M_0`.

Pelos dois lemas, todo candidato que o estudante pode propor é antigo e é refutado pelo professor. O estudante nunca vence nesta entrada — a única resposta correta seria um índice novo, inalcançável. ∎

**Corroborações e segunda razão independente (P):**

- H1 §3.2 TF-2 já registra o teorema de extração exigido ("índice novo ⟹ procedimento p-tempo com saída em `M ∩ m`") como **impossível** (G1, Thm 4.3 + G2, Thm 2.1(a′)). Os lemas acima dão a prova direta do mesmo fato, sem passar por `M′`.
- **A autologia é específica de uma entrada; o estudante é uniforme.** Mesmo que o estudante pudesse propor o índice novo, resolver uma entrada não é resolver `DD_P` — e (ST) é uma afirmação sobre todas as entradas. A única ponte conhecida de "prova" para "estudante" é KPT, que exige a **inconsistência de uma teoria universal** — e a autologia é coerente com `S` (H1 §3.1, (P): "(S4) protege só índices antigos. Nenhuma contradição emerge livremente."). Não há inconsistência de onde KPT extraia um estudante.
- **(Q-reach) não ajuda (P).** (Q-reach) SIM diz que todo índice novo é `code(N_id, v)` para `v ∈ M[G]` — mas `v` é externo a `M_0`; o estudante, cujos movimentos são computados em `M_0`, não tem acesso a `v`. Alcançabilidade em `M[G]` não é computabilidade em `M_0`.
- **A leitura (b) tampouco salva E*-S (P).** Mesmo sob (b) — `(α)_i` tautologia em `M[G]`, de modo que o professor falharia no índice novo — o estudante continua sem poder *propor* `i` (Lema 2). A barreira é de saída, não de verificação.

**Veredito de E*-S: IMPOSSÍVEL (P)** — não aberta. É a única forma da extração com veredito de impossibilidade.

### 4.2 E*-φ (interna): ABERTA (C) — e aponta para o lado errado

A forma interna pediria `EF ⊢ φ` em `M_0`. Três obstáculos, em ordem:

1. **A autologia aponta para o lado errado (P).** A autologia `(α)_i` com P-prova `σ` **falsifica** `φ` em `M[G]`, não a prova: tome `r_i := σ`; então `φ(r) = ⋀_{i<m} ¬(r_i : P ⊢ α_i)` tem o `i`-ésimo conjunto falso, pois `σ : P ⊢ (α)_i`. Logo `M[G] ⊨ (¬φ) ∈ SAT` — que é o passo (1) do no-G, não uma prova de `φ`. A autologia alimenta o lado de `(¬φ) ∈ SAT`; para provar `φ` ela não contribui nada.
2. **A única rota conhecida para `EF ⊢ φ` está bloqueada (P).** É o Thm 2.1-corrigido (`c-coord-q-compactness.md` §5): de um `T_f` refutante que satisfaça (J), concluir `EF ⊢ φ`. Mas todo `T_f` refutante conhecido viola (J) — o de (Q-W) viola — e a autologia não repara (J): (J) é uma condição sobre os nomes do `T_f`, e a autologia vive num índice diferente, fora do `T_f`. Nenhum outro `T_f` refutante é conhecido.
3. **Mesmo `EF ⊢ φ` não entregaria a contradição especificada (P).** `φ` é uma conjunção sobre `i < m` **em `M_0`**; a autologia vive num índice novo, fora dessa conjunção — logo `EF ⊢ φ` é compatível com a autologia. E `EF ⊢ φ` em `M_0` é compatível com `(¬φ) ∈ SAT` em `M[G]` (`M[G]` tem mais atribuições que `M_0`). A forma E*-φ não especifica com o que `EF ⊢ φ` contradiria — e nenhuma das combinações visíveis produz contradição.

**Veredito de E*-φ: ABERTA (C)** — sem rota visível, e com a direção errada. Não é impossível como teorema isolado (`EF ⊢ φ` pode valer ou não por outras razões), mas como *extração a partir da autologia* não há caminho.

### 4.3 E*-C (circuito): ABERTA (C) — duplamente condicional

G2 §2.6 recomenda esta forma: "sob `NP=coNP` + p-boundedness, alguma refutação EF interna de condições de coleção produz um circuito/derivação contradizendo (S4) ou (ST) — fechando a reductio sem construir `M′`. Este é exatamente o padrão de [Kra98, Claim 1] (refutação ⟹ circuito para `SAT_n(M)`)". Dois condicionais, ambos abertos:

1. **A transferência do padrão não está exibida (P).** O padrão de [Kra98, Claim 1] converte uma refutação da **semente do forcing** `T` — um conjunto de fórmulas sobre `p` desenhado para forçar decisões — num circuito. A refutação de que dispomos é a do `T_f = {δ_{N_s} → τ_{N_s}}`: uma derivação EF sobre um nome específico (`N_s`), usando M.2 (o seletor se autoderrota) e o invariante de laço de `δ_{N_s}`. Ela não contém procedimento de decisão para fórmulas arbitrárias, e não há análogo dos `W`'s e `Z`'s da semente de [Kra98] nela. O padrão não se transfere como enunciado — transferir exigiria exibir o mecanismo de combinação, que não existe no material.
2. **A hipótese de não-reconhecibilidade não é assumida para `M_0` (P).** Mesmo com um circuito, a contradição exigiria que `SAT_n(M_0)` **não** seja reconhecível por circuito em `M_0` — a "exigência adicional" de [Kra98] §4 sobre o modelo. `M_0` é um modelo arbitrário de `T_S`; nada no material assume essa hipótese para ele. Além disso, o `n` relevante não está especificado em G2 §2.6.

**Veredito de E*-C: ABERTA (C)** — precisa de dois ingredientes novos: (i) a transferência do padrão de [Kra98] para refutações de `T_f`; (ii) a hipótese de não-reconhecibilidade para `M_0` (ou sua prova a partir de `T_S`).

### 4.4 Candidato X: ABERTO (C) — obstáculo exato na parte `¬τ_{N_s}`

O candidato X pergunta se a refutação EF do `T_f` de (Q-W) tem tamanho `≤ poly(|α|)`. A refutação é `EF ⊢ δ_{N_s} ∧ ¬τ_{N_s}` (`c-coord-q-w.md` §4, (P)). As duas partes se comportam diferentemente:

- **Parte `δ_{N_s}`: plausivelmente P-bounded (P, pelo argumento de `c-coord-q-w.md` §4).** `δ_{N_s}` é o circuito `[s(v) < m]`; a prova é o invariante de laço — desenrolar o laço do seletor e checar o invariante passo a passo em EF; cada passo custa `O(|α_i|)`, total `O(|α|)` (polinomial, não exponencial); a construção é função PV, logo a prova está em `M_0`. (Corroboração: tradução de Paris–Wilkie–Cook — teoremas universais de `T_PV` têm traduções EF polinomiais.)
- **Parte `¬τ_{N_s}`: o obstáculo exato (C).** `τ_{N_s}` é a grande disjunção sobre todos os `q ∈ M_0` de "`q` falsifica `(α)_{s(q)}`"; `¬τ_{N_s}` é a grande conjunção correspondente, com `~2^t` conjuntos (`t` = número de átomos de `p`). A prova ingênua — provar cada conjunto separadamente (cada um é uma avaliação concreta, de custo `poly(|α|)`) — tem tamanho `~2^t · poly(|α|)`, **exponencial**. Uma prova uniforme/simbólica — raciocinar sobre o circuito do seletor como função de `q`, via variáveis de extensão de EF, em vez de caso a caso — não está exibida: desenrolar simbolicamente um laço não-padrão em EF, com o invariante carregado por variáveis de extensão, é trabalho não feito, e não é óbvio que feche. **O travamento exato de X:** exibir uma prova EF de `¬τ_{N_s}` de tamanho `≤ poly(|α|)`, ou provar que nenhuma existe.

**E mesmo se X fosse provado, ele não fecharia a extração (P).** X tornaria a refutação *encontrável* pelo estudante — mas H1 não especifica o que o estudante faz com ela: a refutação é uma derivação sobre `N_s` e não entrega nenhum índice (o estudante continua barrado pelo Lema 2 do §4.1). X é necessário para a forma E*-S (um objeto não-P-bounded não é buscável), mas não suficiente. A especificação da extração é incompleta também neste ponto (§1.3).

**Veredito de X: ABERTO (C)** — não refutado: X falso não mataria (A) como questão (outro `T_f` poderia ter refutação P-bounded), mas nenhum outro `T_f` refutante é conhecido.

### 4.5 O que os resultados já provados não dão (P)

- **Q-compactness (P):** dá o `T_f` e sua refutação interna — a matéria-prima — mas não a extração: a refutação não é provadamente P-bounded (§4.4) e, mesmo que fosse, nenhuma contradição segue dela sozinha.
- **no-G (P):** é um teorema sobre `M[G]` (nenhum `G` universal realiza `𝒯`); não é uma prova de `φ` em `M_0`, não dá estudante nem circuito.
- **G0 (P):** dá um índice novo **satisfeito** em `M[G]` (`c-coord-n2-n3-k1-k3.md` §2.4) — satisfatibilidade, não infalsificabilidade; é silente sobre (Q-aut) e sobre a extração.
- **(Q-reach) (P):** todo índice novo é `code(N_id, v)` com `v ∈ M[G]` — mas `v` é externo; não dá computabilidade em `M_0` (§4.1).

Nenhum dos quatro implica qualquer forma de E* — nem E*-S, nem E*-φ, nem E*-C, nem X.

---

## 5. Veredito — e o que significa para (A) e para N.2/N.3

### 5.1 Veredito da extração reformulada

> **A extração reformulada E* está ABERTA (C) como questão — mas sem rota viva.** Sua forma-estudante é **IMPOSSÍVEL (P)**; sua forma interna aponta para o lado errado e não tem rota (§4.2); sua forma-circuito é duplamente condicional sem transferência exibida (§4.3); e o candidato X, que a tornaria buscável, está aberto com o obstáculo exato na parte `¬τ_{N_s}` (§4.4).

A reformulação em si é um avanço de precisão: H1 §3.3 deixava a extração como um candidato ("a refutação é P-bounded, tornando-a objeto de busca do estudante"); agora ela tem enunciado (E*), três formas com hipóteses exatas, e um veredito por forma. O que não há é um caminho de prova.

### 5.2 Para a alternativa (A)

(A) = Q-compactness **(P)** + extração **(sem rota viva)**. Logo:

- **(A) está BLOQUEADA (C) — não refutada, não provada.** Declarar (A) morta seria overclaim: a extração é uma questão aberta, não uma impossibilidade provada — exceto na forma E*-S. O veredito preciso é: (A) sobrevive apenas como "Q-compactness + uma extração a ser inventada".
- **A rota H1 para (C1′) está bloqueada na extração.** A cadeia era: `T_f` refutante ⟹ autologia (Cor. 2.2) ⟹ contradição (extração) ⟹ (C1′). O primeiro elo foi substituído por (Q-aut) como hipótese; o terceiro elo não tem rota. Mesmo com (Q-aut) SIM, (A) não fecha.
- **Correção de D-2/D-3 (P).** A lista de ingredientes de (A) após (Q-W), (Q-aut) e este documento é: "**(Q-aut) + extração**" — com a extração agora desambiguada em E*-S (impossível), E*-φ (aberta, lado errado), E*-C (aberta, duplamente condicional) e X (aberto).

### 5.3 Para N.2/N.3 (dicotomia)

- **N.2/N.3 segue ABERTA (C).** (C1′) não se decide por esta rota. Nada aqui muda o veredito de `c-coord-n2-n3-k1-k3.md` e `c-coord-q-reach.md`: (Q-aut) continua sendo o único travamento *da rota H1* — e a extração é o segundo travamento, agora explicitado.
- **Rotas vivas para (C1′):** **R-α** (construir `M_0 ⊨ T_S` com (C1′)) e **R-β** (relação com (C1′) indeterminada, não decide diretamente). Exibir `EF ⊢ Taut(α)` diretamente segue sem rota.
- **A decisão (K1)/(K3) continua sendo de Euzébio, não um teorema.** Se (K1) for adotada, (Q-aut) = NÃO (K-equiv exato) e a rota H1 morre na premissa; se (K3) for mantida, a rota H1 vive condicionalmente a (Q-aut) SIM **e** a uma extração a ser inventada.
- **O que (Q-aut) SIM daria, sem a extração (P):** uma autologia em índice novo — um fato sobre o código `α` — mas nenhuma contradição. A autologia, sozinha, é coerente com `S` (H1 §3.1).

---

## 6. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-X1 | "E*-S impossível é forte demais — o estudante poderia propor o índice novo se a autologia lhe der um circuito que o computa." | Não (P): o circuito computaria `i` a partir de quê? A entrada do estudante é `(π, α, m)`; `i` é novo em `M[G]`, não computável a partir da entrada por função p-tempo — a saída estaria em `M_0` (Lema 2). A autologia dá uma P-prova `σ` de `(α)_i`, não um procedimento que computa `i`. (Q-reach) não ajuda: o `v` que realiza `i` está em `M[G]` (§4.1). |
| H-X2 | "TF-2 já dizia que a extração é impossível — este documento não acrescenta nada." | Acrescenta (P): TF-2 mata a forma "índice novo ⟹ procedimento p-tempo com saída em `M ∩ m`"; este documento (a) dá a prova direta (S4 + `Ref_P` + fecho PV) e (b) separa as três formas — TF-2 não distinguia E*-φ e E*-C, que permanecem abertas (não impossíveis), e não localizava o obstáculo exato de X na parte `¬τ_{N_s}`. |
| H-X3 | "E*-φ poderia seguir do no-G provado?" | Não (P): no-G é um teorema sobre `M[G]` (nenhum `G` universal realiza `𝒯`); `EF ⊢ φ` é uma afirmação em `M_0`. no-G não a entrega (§4.5). |
| H-X4 | "Se X for falso — a refutação for exponencial — isso mata (A) de vez?" | Não (P): X é sobre o `T_f` específico de (Q-W); outro `T_f` poderia ter refutação P-bounded. Mas nenhum outro `T_f` refutante é conhecido — e X está aberto, não refutado (§4.4). |
| H-X5 | "E*-C poderia usar o invariante de laço do `T_f` de (Q-W) para construir o circuito de `SAT_n`?" | Não (P): o invariante de laço decide `δ_{N_s}` (o seletor cai abaixo de `m`), não `SAT_n` para fórmulas arbitrárias. Não há mecanismo que generalize do seletor para `SAT_n` (§4.3). |
| H-X6 | "Se a extração não tem rota viva, por que não declarar (A) morta e N.2/N.3 decidida por R-α/R-β?" | Porque (A) como enunciado não foi refutada (P): a extração é uma questão aberta, não uma impossibilidade provada — exceto E*-S. Declarar (A) morta seria overclaim. O veredito preciso é "bloqueada, sem rota viva"; R-α/R-β são as rotas vivas, mas (C1′) segue aberta (§5). |
| H-X7 | "A prova de E*-S impossível usa que o professor tem o falsificador de (S4) — e se o professor não tiver acesso a `M_0`?" | O professor é arbitrário e sem restrição de tempo (A, `A_teoremas_exatos.md` §1.5); o falsificador de (S4) existe em `M_0` e a avaliação é absoluta. Nada no protocolo impede o professor de usá-lo — e, em `M_0`, o estudante interno já falha por TF-2. Se o professor fosse restrito, o jogo não seria o de (ST). |

---

## 7. Próximos passos e registro no dossiê

**Próximos passos (ordem sugerida, nada decidido):**

1. **Auditoria de R-α** — a rota viva para (C1′): auditar a lacuna de N3 §2.4 (subconjuntos finitos exigindo `χ ≡ ⊤` global) contra o arcabouço `B(p)`/finito-padrão: os modelos de subconjuntos finitos podem ser construídos por colagem finito-padrão (como em `c-coord-rota-e.md` §8.3)? Se sim, a lacuna estreita; se não, registrar exatamente onde a coleção M-finita é indispensável.
2. **(D-loc)** — a forma local de (C-coord), restrita aos nomes de um `T_f` dado; aberta; para o `T_f` de (Q-W) vale vacuamente.
3. **Ambiguidade 9** — convenção operativa de `[τ_N]` vs. leitura literal de H1 §1.1; os veredictos que a usam (Q-compactness, no-G, Thm 2.1 refutado) herdam-na.
4. **Ambiguidade 11** — os valores de `D(α,i)` para `i` novo; (Q-aut) é a pergunta sobre eles.
5. **Decisão (K1)/(K3)** — de Euzébio, não um teorema; adotar (K1) é adotar (Q-aut) = NÃO.

**Registro no dossiê (após aprovação de Euzébio; nada no GitHub até lá):**

- DD16 atualizada: extração reformulada E* — E*-S impossível (P); E*-φ, E*-C e X abertos com obstáculos exatos; (A) bloqueada; N.2/N.3 inalterada (C).
- Correções: D-2/D-3 (lista de ingredientes de (A) passa a "(Q-aut) + extração", com a extração desambiguada); TF-2 corroborada pela prova direta do §4.1.
- Novo documento: `krajicek_ddp/c-coord-extracao-reformulada.md` (este); INDICE v6.72 → v6.73; adendo §21 no relatório consolidado.

---

## 8. Fontes

`c-coord-q-aut.md` §§1–6 (Cor. 2.2 quebrado; "coberto" trivial; Thm 2.1 falso; extração órfã; (Q-aut) SIM/ NÃO); `c-coord-fixar-d.md` (D como projeção de lista; (Q-aut) como fato sobre α; Ambiguidades 10/11); `c-coord-q-reach.md` ((Q-reach) SIM; K-equiv exato; `N_id`); `c-coord-q-compactness.md` §§1, 5, 6 (Q-equiv; Thm 2.1-corrigido; (J); (A)/(B); Ambiguidade 8); `c-coord-q-w.md` §§4, 6 (`T_f` de `N_s`; `[δ]=1` por invariante de laço; Ambiguidade 9); `c-coord-n2-n3-k1-k3.md` §§2.3–2.4 (K-equiv; Teorema G0; (K1)/(K3)); `c-coord-abertos.md` §3.2 (lema da transferência; ⟸ refutada); `H1_colecao_refutacao.md` §§1.2–1.3, 2.1–2.2, 3.1–3.3, §4, §5 (Thm 1.1; Thm 2.1; Cor. 2.2; TF-1/TF-2; Prop. 3.1); `G2_semente_Fsent.md` §2.6 (a forma-circuito como ataque recomendado); `A_teoremas_exatos.md` §§1.5–1.9 (protocolo S-T; (ST)); [K19] arXiv:2506.20221 (Teorema 4/3; passos (3)–(5)); [Kra98] §4, Claims 1–2 (padrão refutação ⟹ circuito).
