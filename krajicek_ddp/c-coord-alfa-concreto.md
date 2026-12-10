# (C-coord): a estrutura concreta de α em [K19] Problema 2.1

**Data:** 10/12/2026
**Tarefa pedida por Euzébio:** identificar a estrutura concreta de α no Problema 2.1 de [K19] — se α for uma fórmula específica, Φ se computa diretamente.
**Método:** leitura direta do artigo [K19], arXiv:2506.20221, nas versões **v4** e **v5** (HTML do arXiv, lidas na íntegra em 10/12/2026). v5 é a versão corrente (LMCS, vol. 22, fasc. 2, art. 14; última revisão 05/05/2026); v4 é a versão anterior. A correspondência Teorema 4 (v4) = Teorema 3 (v5) foi verificada por leitura direta das duas versões, não herdada do dossiê.
**Base no dossiê:** `c-coord-disparo-phi.md` (§2.4(b), §2.7: o caso duro é a sobreposição i = k; Φ_{N,k} pergunta se os falsificadores de α_k realizam o valor prescrito em a_1); `c-coord-abertos.md` (§2 B-std).
**Classificação:** (A) = afirmação de fonte / axioma; (P) = provado; (C) = conjectura / aberto. Citações ao artigo são paráfrases; os fragmentos verbais curtos somam bem menos de 50 palavras.

---

## §0. A pergunta, em uma frase

O teste de Φ travou no caso de sobreposição i = k porque o dossiê trata α como parâmetro satisfazendo (S1)–(S4), sem forma concreta fixada. A pergunta é se [K19] fixa essa forma — e a resposta, verificada por leitura direta, é **não**: α é genérico no artigo, e além disso **nenhuma fórmula padrão pode ser α**. O que resta é uma pergunta precisa sobre modelos de S, formulada no §5.

---

## §1. O que [K19] diz sobre α — leitura direta

### §1.1 O Problema 2.1 não contém α (P)

O Problema 2.1 ([K19] §2, nas duas versões) pergunta, para M ⊨ T_PV satisfazendo a Condição 1, se existem M ⊆ M* ⊆ M′ com M* preservando as propriedades Σ^b_1(PV) de M, M′ ⊨ T_PV + (¬φ) ∈ SAT e Log(M*) = Log(M′). A única fórmula mencionada é **φ ∈ M**, uma fórmula proposicional arbitrária no sentido do modelo. **α não aparece no Problema 2.1.** Logo o problema que dá nome ao dossiê não fixa — nem menciona — nenhuma α.

### §1.2 §1: α é parâmetro de entrada do problema DD_P (P)

A definição de DD_P ([K19] §1, nas duas versões) é: entrada é um par (π, ⋁̇_i α_i) com π : P ⊢ ⋁̇_i α_i; solução é qualquer i com α_i ∈ TAUT. A disjunção é arbitrária — **qualquer** par prova + disjunção disjunta qualifica como entrada. α não é uma fórmula do artigo: é a variável de entrada do problema de busca. O artigo não exibe nenhuma instância concreta de entrada em parte alguma da prova do teorema principal.

### §1.3 Teorema 3 (v5) / Teorema 4 (v4), passo (2): α é uma constante da teoria S (P)

No passo (2) da prova (idêntico nas duas versões), o artigo considera a teoria S na linguagem L_PV estendida por dois símbolos de constante, π e α, com os axiomas: T_PV; α é uma disjunção disjunta da forma ⋁̇_{i<m} α_i (m determinado por α); π : P ⊢ α; e ∀i<m, (¬α_i) ∈ SAT. O modelo M de S é necessariamente não-padrão. Em palavras: **α é um símbolo de constante** — um elemento arbitrário de M satisfazendo esses quatro axiomas — e os α_i são os componentes (α)_i da lista α em M. Nada no artigo especifica conectivos, átomos ou quantificadores de α ou dos α_i.

### §1.4 Correspondência exata com (S1)–(S4) do dossiê (P)

Os quatro axiomas de S são exatamente os (S1)–(S4) do dossiê: (S1) α é disjunção disjunta; (S2) átomos disjuntos entre disjunctos; (S3) π : P ⊢ α; (S4) cada α_i é falsificável. O tratamento paramétrico do dossiê é, portanto, **fiel ao artigo** — não é uma lacuna do dossiê, e sim a forma do próprio [K19]. O que o dossiê chama de "α" é a constante α de S, e o que chama de "m" é o comprimento da lista α em M.

### §1.5 O template τ(g) e o problema D_P — o concreto que o artigo oferece, e por que não serve (P)

O artigo oferece, na Introdução, um template concreto de fórmulas: as fórmulas τ(g), da forma γ(p,q) = ⋁_i β_i(p, q^i), com os tuplos q^i disjuntos e os átomos p partilhados entre os disjunctos (fórmula (2) da Introdução). E o problema D_P (§1) tem como entrada (π, ⋁_i β_i(p,q^i), a), com a uma atribuição aos átomos p. Duas razões pelas quais esse template **não** é um α concreto para o dossiê:

- **É do tipo D_P, não DD_P.** Os disjunctos β_i partilham os átomos p. O α do dossiê é do tipo DD_P (totalmente disjunto). O artigo declara explicitamente que formula o resultado e os argumentos **sem referência a geradores de complexidade de prova** — o template é motivação, não material do teorema.
- **Viola (S4).** Pelo exposto na Introdução ((1)–(4)): β_i(a, q^i) é tautologia se e somente se o i-ésimo bit de g(a) difere de b_i — e como b ∉ Rng(g), para cada a existe ao menos um i nessas condições. Logo, em toda instância do template, **ao menos um disjuncto é tautologia**, ou seja, (¬β_i) ∉ SAT para esse i. A condição (S4) — todos os disjunctos falsificáveis — falha. O template não pode ser importado como α do dossiê. (A equivalência de dureza DD_P ⟺ D_P, Lema 1, é uma equivalência de complexidade via reduções — entre elas a substituição de a em p — e não uma tradução de fórmulas que preserve (S4).)

### §1.6 Veredito: α é genérico (P)

**α é genérico em [K19].** Não é uma fórmula específica: é a variável de entrada de DD_P (§1.2) e a constante da teoria S no Teorema 3 (v5) / Teorema 4 (v4) (§1.3), e o Problema 2.1 sequer a menciona (§1.1). O único material concreto do artigo, o template τ(g), é do tipo errado (D_P) e viola (S4) (§1.5).

---

## §2. Consequência imediata: Φ_{N,k} não se computa a partir de [K19] (P)

Não há fórmula concreta para "plugar" em Φ_{N,k}. O cálculo direto pedido por Euzébio — computar Φ_{N,k} a partir da estrutura de α em [K19] — **não pode ser feito**, porque essa estrutura não existe no artigo. O caso de sobreposição de B-std não se decide por leitura do artigo. Isso não é um fracasso da busca: é o veredito (P) da busca. O §4 mostra o que se pode computar apesar disso, e o §5 formula a pergunta que resta.

---

## §3. Teorema: não existe α padrão (P)

O veredito do §1 pode ser fortalecido: não é só que [K19] não fixa α — **nenhuma fórmula padrão pode ser α**.

> **Teorema (não existe α padrão, (P)).** Não existe fórmula proposicional padrão α satisfazendo (S1)–(S4) simultaneamente. Em todo modelo M ⊨ S, m é não-padrão e α é uma lista de comprimento não-padrão.

*Prova.* Suponha m padrão e (S1), (S2), (S4) valendo. Para cada i < m, tome um falsificador y_i de α_i (S4). Os α_i têm átomos disjuntos (S2); colando os y_i (montagem padrão-finita — m é padrão) obtém-se w que falsifica cada α_i, logo falsifica ⋁_{i<m} α_i. Mas (S3) dá π : P ⊢ α e Ref_P (solidez de P, válida em M ⊨ T_PV) dá que α é tautologia em M — contradição. Logo m não é padrão. ∎

**Corolário (P).** A pergunta "qual é a fórmula concreta α?" não tem resposta padrão: α só existe como elemento não-padrão de M. Isso é consistente com o artigo ("M é necessariamente não-padrão") e com M.0 do dossiê (m não-padrão). O programa de testar Φ não pode proceder por "substituir a fórmula do artigo" — precisa das rotas do §6.

*Observação (P).* O argumento é o mesmo do Lema (átomo fora) de `c-coord-disparo-phi.md` §2.5, que só funciona para colagens padrão-finitas (dois disjunctos). A impossibilidade é exatamente a impossibilidade de colar falsificadores para **todos** os i < m quando m é não-padrão — a mesma obstrução de coleção (BB) que estrutura todo o artigo.

---

## §4. Do que Φ_{N,k} depende, exatamente — e os cálculos condicionais (P)

Para N = ⟨a_1⟩, Φ_{N,k} = (a_1 ↔ bit_1(k)) ∧ ¬α_k. Sua satisfatibilidade depende **só** de α_k e do bit prescrito:

> **Lema (caracterização de Φ_{N,k}, (P)).** Φ_{N,k} é insatisfazível ⟺ todo falsificador de α_k discorda do bit prescrito em a_1 ⟺ ((a_1 ↔ bit_1(k)) → α_k) ∈ TAUT. Ou seja: Φ_{N,k} é insatisfazível exatamente quando α_k é tautologia sob a atribuição parcial a_1 = bit_1(k).

*Prova.* Φ_{N,k} insatisfazível ⟺ não há atribuição com a_1 = bit_1(k) e ¬α_k ⟺ toda atribuição com a_1 = bit_1(k) satisfaz α_k ⟺ a implicação é tautologia. ∎

**Cálculos condicionais (P)** — "se α_k tem tal forma, então Φ vale tanto":

| Forma de α_k (hipotética) | Φ_{N,0} = ¬a_1 ∧ ¬α_k | Φ_{N,1} = a_1 ∧ ¬α_k |
|---|---|---|
| α_k = a_1 (átomo único) | satisfazível (¬a_1) | **insatisfazível** (a_1 ∧ ¬a_1) |
| α_k = ¬a_1 | **insatisfazível** (¬a_1 ∧ a_1) | satisfazível (a_1) |
| α_k = a_1 ∨ a_2 (a_2 outro átomo de α_k) | satisfazível (¬a_1 ∧ ¬a_2) | **insatisfazível** (a_1 ∧ ¬a_1 ∧ ¬a_2) |
| α_k = a_1 ∧ a_2 ("balanceada": falsificadores realizam a_1 = 0 e a_1 = 1) | satisfazível (a_1 = 0) | satisfazível (a_1 = 1, a_2 = 0) |

A condição de insatisfatibilidade é ampla — qualquer α_k implicado pela atribuição parcial a_1 = bit serve, não só literais — e a de satisfatibilidade também. **Nada em (S1)–(S4) decide entre os dois padrões:** os axiomas mencionam α_k apenas via disjunção e falsificabilidade. A forma de α_k é, do ponto de vista dos axiomas, livre.

---

## §5. A pergunta que resta: (Q-α_k) (C)

A barreira de estrutura de α reduz-se agora a uma pergunta precisa sobre modelos de S:

> **Pergunta (Q-α_k, (C)).** Seja k padrão (k ∈ {0,1} no teste) e b = bit_1(k). A teoria S + "((a_1 ↔ b) → (α)_k) ∈ TAUT" — isto é, S mais "todo falsificador de α_k tem a_1 = ¬b" — é consistente? Em palavras: existe um modelo M ⊨ S em que α_k é tautologia sob a_1 = b?

**Por que (Q-α_k) é a pergunta certa (P).** Pelo Lema §4, Φ_{N,k} é insatisfazível exatamente nessa condição. E pela redução de `c-coord-abertos.md` §2.2 (B-std ⟺ Φ_{N,i} satisfazível para todo i ∈ S_N^univ) combinada com §2.1 (B-std ⟺ (C-coord)^tot para nomes padrão): se (Q-α_k) tem resposta **sim** para k ∈ {0,1} = S_N^univ, então Φ_{N,k} é insatisfazível nesse modelo, B-std falha para N = ⟨a_1⟩, e **E1 estende-se ao alcance padrão** — sem nenhum E-flex novo: a redução já entrega o G universal com ν_G(N) = k (k ∈ S_N^univ) e a ausência de testemunha q ∈ M com code(N,q) = k. Se (Q-α_k) tem resposta **não** para ambos os k, então Φ é satisfazível para este nome e B-std ganha apoio — mas continua sem prova geral.

**Por que (Q-α_k) não está decidida (C).** Três fatos, nenhum decisivo:
- (S1)–(S4) não a decidem (§4): a forma de α_k é livre perante os axiomas.
- O template τ(g) não a decide (§1.5): viola (S4), logo não testemunha nem um lado.
- O argumento KPT de consistência de S não se estende visivelmente a S + a prescrição sobre α_k: a prescrição é uma sentença sobre a constante α, e nada no argumento KPT — que produz um estudante para DD_P a partir da inconsistência dos três primeiros axiomas — toca a estrutura interna de um disjuncto fixo. "Nenhum argumento visível" não é prova de consistência nem de inconsistência: a pergunta fica (C), formulada com precisão.

**Sub-pergunta (C).** A mesma pergunta para a forma mais fraca: S + "(α)_k é um literal em a_1 de polaridade errada"? É o caso mais simples da tabela §4; responder sim para ele já basta para estender E1 ao padrão.

---

## §6. O programa de testar Φ, reestruturado (P/C)

Com o veredito do §1, o programa de `c-coord-disparo-phi.md` §2.7 ("identificar a estrutura concreta de α") está **encerrado como busca no artigo** — e reestruturado em três rotas:

**(a) Cálculos condicionais (P, feito no §4).** A tabela do §4 é o máximo que se computa sem fixar α_k: para cada forma hipotética de α_k, o valor de Φ. Não decide B-std, mas fixa exatamente o que uma forma teria de ser para decidir.

**(b) Lema estrutural sobre padrões de falsificadores (C, aberto).** Provar, a partir de (S1)–(S4) (+ T_PV, Ref_P), alguma restrição sobre os padrões de falsificadores de α_k num átomo — por exemplo, que (a_1 ↔ b) → α_k **não** pode ser tautologia, ou que pode. Hoje não há argumento visível em nenhuma das duas direções (§5). Esta é a rota teórica; seu sucesso dispensaria modelos.

**(c) Consistência / construção de modelo com α_k prescrito (C, aberto — a rota concreta).** Responder (Q-α_k): construir (por compacidade + Henkin, no estilo de R-α) um modelo de S com α_k de forma prescrita, ou provar a inconsistência de S + a prescrição. Esta é a rota que estenderia E1 ao padrão por construção. Note-se a afinidade metodológica com R-α (∗′): ambas pedem um modelo de uma teoria com uma omissão/prescrição — e o template de verificação padrão-finito de E-flex (`c-coord-rota-e.md` §8.3) é o que se aplicaria aos argumentos de subconjunto finito.

**Rota fechada (P): extrair α concreto de [Kra11]/[Kra25].** Fechada como está: os τ(g)-fórmulas violam (S4) (§1.5), e nenhuma fórmula padrão pode satisfazer (S1)–(S4) (§3). Uma extração só serviria se produzisse um α **não-padrão** com todos os disjunctos falsificáveis — o que os geradores não produzem.

---

## §7. O que isto muda em E1, (E-v) e B-std

| Item | Antes | Agora |
|---|---|---|
| Teorema E1 (¬(C-coord)^tot sob R1, não-padrão) | (P) | **Inalterado (P).** E1 usa só (S1)–(S4) + E-flex; nada sobre a estrutura interna de α_k. A não-padronidade de α (§3) já estava incorporada ao framework (m não-padrão, i₀ possivelmente não-padrão). |
| (E-v) sob a alternativa-total | (P) — E1-alt | **Inalterada (P).** Provada sob L para N_{i₀} com (S1)–(S4) + E-flex⁺⁺; independente de α_k. |
| B-std (cobertura, nomes padrão) | (C) — reduzido a Φ | **(C), com diagnóstico preciso.** A questão é exatamente (Q-α_k) (§5): B-std falha para N = ⟨a_1⟩ sse S admite modelo com α_k tautologia sob a_1 = bit. Sem (Q-α_k), B-std não se decide — e não se decide "por outro nome", pois a barreira é de estrutura de α, não de escolha de nome (`c-coord-disparo-phi.md` §2.6). |
| Direção ⟸ do "Sentido" | Refutada (P) | **Inalterada (P).** |
| O programa de Φ | "Identificar α em [K19]" | **Encerrado como busca (P)** — substituído pelas rotas (a)–(c) do §6. |

**Consequência para DD16 (P).** Nada muda no estado registrado: E1 fechado (P); B-std aberto (C). O que muda é o conteúdo do "aberto": o próximo passo de B-std deixa de ser "identificar α" e passa a ser "responder (Q-α_k)".

---

## §8. Referee hostil interno

| # | Objeção | Resposta |
|---|---|---|
| H-28 | "α tem de ser concreto, porque a prova substitui 'os bits de α' — isso exige uma fórmula específica." | Não (P): substituir os bits de α é uma operação sintática sobre o código α em M; α é uma constante de S e seus bits são os componentes (α)_i em M. Nenhuma concretude é necessária — o passo (4) do teorema trabalha com α como lista em M. |
| H-29 | "O Problema 2.1 fala de φ, e φ é a tradução de uma sentença universal — talvez α = φ." | Não (P): φ no Problema 2.1 / Teorema 2 é uma fórmula proposicional arbitrária em M; no Teorema 3, φ(r) é construída **a partir** de α (tradução de A_Q com os bits de α substituídos). φ depende de α; não é α. |
| H-30 | "As fórmulas τ(g) **são** α's concretos — basta tomar γ(p,q) como α." | Não (P): γ tem átomos p partilhados (tipo D_P, não DD_P) e, após substituir a, ao menos um disjuncto é tautologia, violando (S4) (§1.5). γ não satisfaz (S1)–(S4). |
| H-31 | "Se não existe α padrão, o α do dossiê não existe — o framework é vácuo." | Não (P): modelos não-padrões de S existem assumindo (ST) (argumento KPT); α existe em M como lista não-padrão. "Não existe α padrão" é um teorema sobre fórmulas padrões, não uma vacuidade. |
| H-32 | "Φ_{N,k} insatisfazível exige α_k literal — especial demais para importar." | Não (P): a condição é ((a_1 ↔ bit) → α_k) ∈ TAUT — satisfeita por qualquer α_k implicado pela atribuição parcial (ex.: a_1 ∨ a_2, §4). A classe é ampla; e a pergunta é sobre modelos de S, onde a forma de α_k é livre perante os axiomas. |
| H-33 | "A consistência de S + prescrição sobre α_k deve seguir do mesmo KPT que dá a consistência de S." | Não demonstrado (C): o KPT aplica-se à teoria universal dos três primeiros axiomas e produz um estudante para DD_P a partir da inconsistência; a prescrição sobre α_k é uma sentença sobre a constante α que o argumento não toca. Estender o argumento é trabalho, não corolário — registrado como parte de (Q-α_k), rota (c). |

---

## §9. Fontes

[K19] J. Krajíček, "On NP∩coNP proof complexity generators", arXiv:2506.20221 — **v5** (corrente, LMCS vol. 22, fasc. 2, art. 14; rev. 05/05/2026) e **v4**, lidas na íntegra (HTML do arXiv) em 10/12/2026: Abstract e §1 (definição de DD_P e de D_P; Lema 1); Introdução, fórmula (2) (template τ(g)) e (1)–(4); §2 Problema 2.1; §3 Teorema 3 (v5) / Teorema 4 (v4), passos (1)–(5), eq. (6)–(8). `c-coord-disparo-phi.md` §§2.4–2.7 (teste de Φ; Lema átomo fora); `c-coord-abertos.md` §2 (redução B-std; Teorema §2.2); `c-coord-rota-e.md` §§1–8 (E-flex, Teorema E1); `q1-plano-fechamento.md` (§§1–8); [Kra95] §4.2, §9.4 Teo. 9.4.2; [Kra19] §1.1.
