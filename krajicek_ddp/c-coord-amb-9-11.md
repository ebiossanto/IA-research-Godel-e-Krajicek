# Ambiguidades 9 e 11 — estado, resolução e o que cada resolução muda

**Data:** 10/12/2026
**Documentos anteriores:** `c-coord-q-w.md` (§§4–5 — o caveat da Amb. 9);
`c-coord-fixar-d.md` (§§1–3 — a Amb. 11; (K1)/(K3));
`c-coord-q-reach.md` (§§2, 4 — (Q-reach) SIM; K-equiv exato).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura.

## 0. Vereditos em uma tabela

| Item | Veredito |
|---|---|
| **Amb. 9** — qual leitura de `[τ_N]` vale? | **Resolvível por decisão (P)** — fixar H1 §1.1 na convenção operativa; a via por prova está aberta (C) — §1 |
| **Amb. 11** — valores de `D` em índices novos | **Não resolvível por prova a partir dos axiomas (P)** — só por decisão (K1)/(K3) ou por construção de modelo (C) — §2 |
| Independência entre as duas | **Independentes (P)** — Amb. 9 afeta Q-compactness/no-G/M.4; Amb. 11 afeta (Q-aut)/rota H1 — §3 |

---

## 1. Ambiguidade 9 — a leitura de `[τ_N]`

### 1.1 O que está em aberto, com precisão (P)

Os vereditos de `c-coord-q-w.md` §4 — Q-compactness SIM, no-G provado via
Q-equiv, (B) refutada, M.4 refutada — valem **sob a convenção operativa
pós-Q1**: `[τ_N] = 1 ⟺ W_N ≠ ∅`, i.e., `τ_N` como elemento de `B(p)` com
representante constante (`c-coord-q-w.md` §§4, 5.3). Sob a leitura
**literal** de H1 §1.1 (`τ_N` como a disjunção internamente finita sobre
todos os `q`), a refutação interna de `T_f = {δ_{N_s} → τ_{N_s}}` exigiria
a prova de `¬(big-OR)`, de tamanho `~2^t`, cuja existência em `M_0` é
**aberta** — e a própria disjunção pode nem estar em `M_0`, se
`2^t ∉ M_0` (`c-coord-q-w.md` §§5.2–5.3). M.4 tem razão sob a leitura
literal. O que está em aberto é, portanto, **qual leitura H1 §1.1 fixa**
— não um teorema sobre `τ_N`.

### 1.2 Resolução por decisão — disponível (P)

`τ_N` é objeto do dossiê (H1 §1.1), não do artigo [K19]. O dossiê é livre
para desambiguar a sua própria definição — e é isso que falta fazer: uma
edição de H1 §1.1 fixando que `τ_N` denota o elemento de `B(p)` com
representante constante, e que "`EF ⊢ ¬⋀T_f`" é lido no nível dos
circuitos representantes. É uma **decisão de Euzébio**, não um teorema —
e é a resolução recomendada, porque a convenção operativa já é a usada
em todos os vereditos desde Q1.

**O que essa decisão muda nos vereditos já registrados (P): nada no
conteúdo; tudo no escopo.** Q-compactness SIM, no-G provado, (B)
refutada e M.4 refutada **permanecem** — passam a ser citados com o
escopo explícito: são vereditos **no nível de `B(p)`** (sobre os
circuitos representantes). O que muda é o estatuto da leitura literal:
ela deixa de ser "a outra leitura de H1 §1.1" e passa a ser uma questão
separada e aberta, registrada aqui como **(Q-τ-lit) (C)**: existe em
`M_0` uma prova EF de `¬(big-OR)` (tamanho `~2^t`)? — sem a qual nada
sobre a disjunção literal pode ser afirmado.

### 1.3 Resolução por prova — aberta, sem rota visível (C)

Provar que as duas leituras coincidem exigiria exibir a prova `~2^t`
em `M_0` — ou uma prova uniforme/simbólica de `¬τ` que a dispensasse.
A prova ingênua é exponencial (`c-coord-q-w.md` §5.2) e nenhuma prova
simbólica está exibida. Não há argumento visível nem obstrução visível
para (Q-τ-lit). Esta via não é o caminho recomendado para fechar a
Amb. 9: a ambiguidade é definicional, e definições se resolvem por
decisão.

### 1.4 O outro ramo da decisão — o que aconteceria se a leitura literal fosse adotada (P)

Se, em vez da operativa, H1 §1.1 fixasse a leitura literal como
canônica, os quatro vereditos do §1.2 **reverteriam a abertos (C)**:
Q-compactness, no-G via Q-equiv, (B) refutada e M.4 refutada passariam
a depender de (Q-τ-lit), aberta. É por isso que a Amb. 9 é fundacional
e não cosmética: a escolha da leitura decide o estatuto de quatro
vereditos. A recomendação do §1.2 (adotar a operativa) é também a
escolha que **preserva** o trabalho feito.

---

## 2. Ambiguidade 11 — os valores de `D` em índices novos

### 2.1 O que está em aberto, com precisão (P)

Com `D` fixado como a projeção de lista padrão `D(α,i) := (α)_i`,
`len(α) = m` (`c-coord-fixar-d.md` §1), os valores de `D(α,i)` para
`i < m` em `M[G]` com `i ∉ M_0` não são determinados pelos axiomas
(S1)–(S4) nem pela definição de `D`: o default `⊥` não se aplica a
índices novos (estão dentro do domínio, `i < len(α)`); os axiomas só
quantificam sobre `M_0`; nenhum circuito PV pode distinguir
antigo/novo (`c-coord-fixar-d.md` §2). São **fatos sobre o código
`α`** no modelo `M_0` dado — e (Q-aut) é a pergunta por esses valores
(`c-coord-fixar-d.md` §3.3). O que está em aberto é, portanto, se
alguma entrada nova é tautológica (sem falsificador em `M_0`).

### 2.2 Por que não há resolução por prova a partir dos axiomas (P)

O Teorema de não-decisão de `c-coord-fixar-d.md` §3.1 já prova isto:
nada no material decide se alguma entrada nova é tautologia. A
Amb. 11 **não** é uma ambiguidade de definição (essa era a 10, já
respondida) — é uma indeterminação do conteúdo de `α` pelos axiomas.
Nenhum lema novo sobre `D`, sobre (S1)–(S4) ou sobre `M[G]` pode
resolvê-la, porque a prova do §3.1 mostra que os axiomas são
compatíveis com os dois desfechos.

### 2.3 O que (Q-reach) mudou — e o que não mudou (P)

(Q-reach) = SIM (`c-coord-q-reach.md` §2) tornou o Teorema K-equiv
**exato**: `(K1) ⟺ ¬(Q-aut)`, sem ressalva de alcançabilidade
(`c-coord-q-reach.md` §4.1). O que isto faz com a Amb. 11 é tornar a
decisão (K1)/(K3) **exatamente** a decisão sobre (Q-aut): adotar (K1)
**é** adotar (Q-aut) = NÃO; manter (K3) **é** deixar (Q-aut) aberta
por modelo. O que (Q-reach) **não** faz é tocar no conteúdo de `α`:
alcançabilidade diz que o índice existe como `code(N,v)`; (Q-aut)
pergunta se o disjunto naquele índice tem falsificador em `M_0`
(`c-coord-q-reach.md` §5, H-R4). A Amb. 11 sobrevive intacta a
(Q-reach) — só a forma da decisão sobre ela ficou exata.

### 2.4 As três vias de resolução — e o que cada uma muda (P/C)

**(a) Decisão (K1) — disponível, de Euzébio (C, proposta).** Estipular
mansidão de `α` (toda entrada nova falsificável em `M_0`) dá
(Q-aut) = NÃO por estipulação (`c-coord-fixar-d.md` §4, (K1)). **O que
muda:** a Amb. 11 fecha-se por hipótese; a rota H1 para (C1′) morre
(sem autologia, não há o que extrair — e a extração torna-se
irrelevante para a dicotomia); (C1′) só se decidiria por R-α/R-β.
**Custo:** (K1) é hipótese substantiva sobre o modelo (a condição
(F-sent) para (S4)), não gratuita.

**(b) Decisão (K3) — o default, de Euzébio (C, proposta).** Nenhuma
estipulação nova: (Q-aut) fica aberta como fato sobre `α`, por modelo.
**O que muda:** nada nos vereditos; a Amb. 11 permanece aberta, e a
rota H1 vive condicionalmente a (Q-aut) SIM + extração reformulada.
**Custo:** nenhum — é o default honesto.

**(c) Construção de modelo — trabalho aberto (C).** Exibir dois modelos
de `S` (ou dois códigos `α` satisfazendo (S1)–(S4)), um com
(Q-aut) = SIM e outro com (Q-aut) = NÃO, provaria a independência
plena — exigindo construir os códigos com controle sobre as entradas
novas (`c-coord-fixar-d.md` §3.2). **O que mudaria:** a Amb. 11
passaria de "fato sobre `α` não determinado" a "independente dos
axiomas, provado por dois modelos". **Limite preciso (P):** mesmo um
modelo com (Q-aut) = SIM decidiria a questão **para o modelo
construído**, não para o `M_0` do dossiê — que é um modelo fixo, mas
não especificado. A construção prova realizabilidade, não o veredito
sobre o `M_0` dado. Por isso a construção não substitui a decisão
(K1)/(K3) no nível do dossiê: ela informa a decisão, não a dispensa.

**(d) Reformulação — disponível, sem custo (P).** Reescrever os
enunciados da rota H1 com (Q-aut) SIM como **hipótese explícita**
sobre `α`, onde quer que a rota seja invocada. Isto não fecha a
Amb. 11 — torna explícito que ela é um parâmetro do dossiê, não um
teorema pendente. É a versão editorial de (K3), e pode ser adotada
junto com (K3) sem esperar a decisão (K1)/(K3).

---

## 3. Independência entre as ambiguidades e o que resta

**As duas ambiguidades são independentes (P).** A Amb. 9 é sobre a
leitura de `τ_N` — o objeto da refutação de `T_f` — e afeta
Q-compactness, no-G, (B) e M.4. A Amb. 11 é sobre os valores de `D`
em índices novos — o objeto de (Q-aut) — e afeta a rota H1 e a
decisão (K1)/(K3). Nenhuma resolução de uma toca na outra: a
convenção operativa para `[τ_N]` usa `W_N`, definido via falsificadores
em `M_0`, sem envolver `D` em índices novos; e os valores de `D` em
índices novos não entram na prova de `[δ_{N_s}] = 1` nem em
`W_{N_s} = ∅`.

**O que resta, depois deste documento (P):**

| Item | Estado |
|---|---|
| Amb. 9 | Resolvível por decisão — falta a decisão de Euzébio (adotar a operativa em H1 §1.1) e a edição correspondente; (Q-τ-lit) fica como questão aberta separada |
| Amb. 11 | Não resolvível por prova — falta a decisão (K1)/(K3) de Euzébio, ou a construção de modelos (C); a reformulação (d) pode ser feita já |
| N.2/N.3, (C1′) | (C), inalteradas — os travamentos continuam (Q-aut) e (∗′_fin), independentes |
| R-β, (D-loc) | (C), abertos — próximos passos |

---

## 4. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-A1 | "Fixar H1 §1.1 na convenção operativa é mudar a definição para salvar os vereditos — petição de princípio." | Não (P): a convenção operativa já é a usada em todos os vereditos desde Q1 (`c-coord-q-compactness.md` §4); a edição apenas a registra como definição, em vez de deixá-la implícita. O que seria petição seria afirmar os vereditos sem dizer sob qual leitura valem — que é o estado atual, e é o que a Amb. 9 registra. |
| H-A2 | "Se a leitura literal reverteria quatro vereditos, então os vereditos são frágeis — a Amb. 9 não está resolvida, está escondida." | A fragilidade é real e está registrada no §1.4 (P): os vereditos são relativos à convenção. Resolvê-la por decisão não a esconde — explicita a dependência e isola a questão restante em (Q-τ-lit), que é uma pergunta matemática precisa, não uma ambiguidade de leitura. |
| H-A3 | "A construção de um modelo com (Q-aut) SIM decidiria a Amb. 11 — basta exibir o código." | Não para o `M_0` do dossiê (P, §2.4(c)): decidiria a realizabilidade, não o valor no modelo dado. O dossiê trabalha com um `M_0` fixo e não especificado; a pergunta sobre ele só se fecha por estipulação (K1) ou por especificação do `α` do dossiê — que é genérico por desenho. |
| H-A4 | "A Amb. 11 é só a (Q-aut) com outro nome — este documento não acrescenta nada." | Acrescenta a localização exata (P): a 11 não é "a (Q-aut) renomeada", é o estatuto da pergunta — fato sobre o código `α`, não determinável pelos axiomas (§2.2) — e o mapa completo das vias de resolução, com o que cada uma muda (§2.4) e o limite da via por construção (§2.4(c)). |
| H-A5 | "Se as duas ambiguidades são independentes, por que tratá-las juntas?" | Porque são as duas ambiguidades de fundação que restam na DD16 (P): a 9 trava o estatuto dos vereditos já registrados; a 11 trava a rota H1. Tratá-las juntas mostra que nenhuma resolução de uma resolve a outra — e que o trabalho restante é duas decisões de Euzébio, não um teorema. |

---

## 5. Fontes

`c-coord-q-w.md` §§4–5 (Q-compactness, no-G, (B), M.4; Ambiguidade 9;
a prova `~2^t`); `c-coord-fixar-d.md` §§1–4 (D fixado; os três lemas;
Teorema de não-decisão; Ambiguidade 11; (K1)/(K2)/(K3));
`c-coord-q-reach.md` §§2–4 ((Q-reach) SIM; K-equiv exato; H-R4);
`c-coord-q-compactness.md` §4 (a convenção operativa `[τ_N] = 1 ⟺
W_N ≠ ∅`); H1 §1.1 (a semente 𝒯, `δ_N`, `τ_N`, `D`).
