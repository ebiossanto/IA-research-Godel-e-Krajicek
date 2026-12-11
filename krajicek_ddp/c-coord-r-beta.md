# R-β — auditoria da compressão π aberta → EF

Data: 10/12/2026. Estado: ABERTA (C) — e mal enunciada.

## 1. Enunciado

Fixe os dados: `M_0 ⊨ T_S`, `α = ⋁̇_{i<m} α_i` com `m` não-padrão (P),
`(S3) π : P ⊢ α` com `α` **aberta**, e `Taut(α) := ⋀_v (eval(v,α)=1)`,
sentença **fechada**, de tamanho `≥ 2^{at(α)}`. N.1 (P) dá a redução exata
`M_0 ⊨ EF ⊢ σ_s ⟺ M_0 ⊨ EF ⊢ Taut(α)`. R-β é a pergunta sobre a outra
ponta: o que a prova `π` em `P` entrega para `EF ⊢ Taut(α)`?

"Comprimir `π` aberta para EF" funde **três** perguntas distintas, nunca
separadas no dossiê (P, por inspeção de N1 §§0, 4–5 e N2 §3):

- **(R-β1) Simulação:** `π : P ⊢ α` (aberta) dá `EF ⊢ α` (aberta)? Nem a
  convenção do que é "EF provar uma fórmula aberta" está fixada (P).
- **(R-β2) Fechamento:** `EF ⊢ α` (aberta) dá `EF ⊢ Taut(α)` (fechada)
  em `M_0`?
- **(R-β3) Tamanho:** a prova de `Taut(α)`, se existir, é `≤ poly(|α|)`
  ("compressão" no sentido forte) ou apenas de tamanho não-padrão
  `≥ 2^{at(α)}` (legítimo em `M_0`, N1 §5.7)?

A "montagem particular" (N2 §3(b′), §7) é um nome sem conteúdo
especificado (P): nunca se diz **qual** `π`, **qual** instância, **qual**
mecanismo — é o rótulo de uma construção não construída, não um plano.

## 2. O que a auditoria encontrou

1. **O enunciado de R-β está mal definido (P).** N2 §3 tem duas linhas
   para R-β; N1 §0.3, citado como o bloqueio, não existe como seção — o
   conteúdo vive em N1 §0 item 3 e §4 (P, correção bibliográfica).
   "Comprimir" oscila entre simulação, fechamento e tamanho, e cada
   leitura tem estatuto diferente. Enquanto não for desambiguado, R-β não
   é uma pergunta — são três, e o dossiê não diz qual está em jogo.
2. **A direção `Taut(α)`-prova ⟹ `α`-prova é plausível, não provada (C).**
   O "carregador" `e_T` (N1 §0.3) é conjeturado, não exibido (P). Não há
   estritude provada nessa direção; afirmar a implicação seria overclaim.
3. **A direção `α`-prova ⟹ `Taut(α)`-prova não tem prova, e a rota
   natural está morta (P).** Passar da prova esquemática de `α` (aberta)
   ao big-and fechado sobre todos os `v` exige instanciar por-`v` e
   **coletar** as instâncias — coleção sharply-bounded, indisponível em
   `M_0` (G2 §2.3; K.2, item 5). Mas indisponibilidade da rota natural
   **não** é impossibilidade do teorema (P): uma prova uniforme/simbólica,
   que raciocine sobre o circuito sem enumerar os `v`, contornaria a
   coleção — e nenhuma foi exibida nem refutada. O estatuto correto é
   "sem prova, com uma rota morta", não "impossível".
4. **Há dois bloqueios empilhados, não um (P).** O passo aberta→fechada
   (R-β2) é o bloqueio nomeado, mas R-β1 (simulação `P`→`EF` na aberta)
   já é (C) por si só: N1 §5.6 registra que "`P ⊢ α` não dá `EF ⊢ α`;
   'não simulável' é (C)". Mesmo que o fechamento fosse resolvido por
   argumento uniforme, a simulação restaria; mesmo que a simulação
   valesse, o fechamento restaria. Nomear só o passo do meio subestima
   R-β.
5. **K.2 mata só o esquema global BB (P).** `T_PV + BB + (S2)(S3)(S4) ⊢ ⊥`
   (J1, K.2) mata qualquer argumento que use o **esquema** de coleção
   dentro de `M_0`. Sobrevive (P): (i) instâncias particulares de
   coleção — a inconsistência do esquema não refuta instâncias
   individuais num `M_0` dado; (ii) coleção externa, na meta-teoria;
   (iii) provas uniformes que dispensam coleta; (iv) a compressão
   **externa** sob `NP=coNP` (G2 §2.5.1, N1 §4) — que é externa, em
   `ZFC+NP=coNP`, e não deve ser confundida com prova interna em `M_0`
   (confusão já corrigida no dossiê). A "montagem particular" sobrevive
   exatamente nesse espaço — instâncias particulares ou argumento
   uniforme, para este `π`, neste `M_0` — mas, sem especificar quais
   instâncias ou qual uniformidade, ela é só o nome desse espaço (C).
6. **O obstáculo de tamanho já tem nome no dossiê: é o obstáculo de X
   (P).** A refutação do `T_f` de (Q-W) trava na parte `¬τ_{N_s}`: a
   prova ingênua enumera `~2^t` casos (exponencial); a prova
   uniforme/simbólica não está exibida
   (`c-coord-extracao-reformulada.md` §4.4). O fechamento de R-β2 é o
   mesmo fenômeno — enumeração por-`v` versus prova simbólica — agora na
   direção da tautologia. R-β3 (tamanho) colapsa, na prática, na mesma
   pergunta que X: existe prova EF uniforme de tamanho `poly(|α|)` para
   a grande conjunção? (C), com o obstáculo exato já localizado.
7. **R-β não decide (C1′) por nenhuma rota exibida (P).** (C1′) é
   por-modelo (`M_0 ⊨ EF ⊬ Taut(α)`). Um sucesso de R-β (compressão
   exibindo `EF ⊢ Taut(α)` neste `M_0`) decidiria o chifre (α) **para
   este modelo** — não excluiria outro modelo omitente, que é o trabalho
   de R-α. Um fracasso de R-β (não há compressão de `π`) tampouco
   provaria (C1′), pois `Taut(α)` poderia ter prova EF sem relação com
   `π`. R-β é uma pergunta sobre uma **rota** para a prova, não sobre a
   **provabilidade**; é independente de (C1′) nos dois sentidos, no
   estado atual — como R-α é independente de (Q-aut).

## 3. Veredito

**R-β permanece ABERTA (C) — e, pior que R-α, mal enunciada.** A auditoria
não fecha nem refuta nada, mas estreita o mapa: R-β são três perguntas
empilhadas (simulação, fechamento, tamanho), das quais só a do meio estava
nomeada; a rota natural do fechamento está morta por K.2, mas a
impossibilidade não está provada; a montagem particular é um espaço de
sobrevivência (instâncias particulares, argumento uniforme), não uma
construção; e o obstáculo de tamanho é o mesmo já localizado em X.

**Sobre N.2/N.3: inalterada (C) (P).** Nenhum chifre se move: R-β, mesmo
resolvida no sentido forte, decidiria no máximo o chifre (α) para um
modelo, e sua resolução negativa não provaria (C1′). A dicotomia continua
travada em (Q-aut) (rota H1) e (∗′_fin) (rota R-α); R-β é um terceiro
travamento independente, não um atalho.

## 4. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-B1 | "Desambiguar o enunciado já é o resultado — a auditoria não avançou nada." | O avanço é o mapa (P): três perguntas onde havia uma, dois bloqueios onde havia um, e a localização do obstáculo de tamanho em X. Um (C) com o obstáculo localizado vale mais que um (C) com o mapa errado — o mesmo padrão da auditoria de R-α. |
| H-B2 | "A rota natural morta por K.2 já basta para declarar R-β impossível." | Não (P, §2 item 3): K.2 mata a rota por enumeração+coleção, não o teorema. Uma prova uniforme contornaria a coleção. Declarar impossibilidade seria overclaim. |
| H-B3 | "Se R-β não decide (C1′), por que auditar — não é só outro (C)?" | Porque o mapa estava errado (P): N2 §3 fundia três perguntas, N1 §0.3 não existe como seção, e a "montagem particular" era um nome sem conteúdo. Sem a auditoria, o próximo ataque partiria do enunciado errado. |
| H-B4 | "R-β3 colapsar em X é só renomear o problema." | É fundir dois itens abertos no mesmo obstáculo (P, §2 item 6): enumeração exponencial versus prova simbólica. Se forem a mesma pergunta, ataca-se uma só — e o próximo passo 2 testa exatamente isso. |

## 5. Próximos passos

1. **Fixar o enunciado** (antes de qualquer ataque): reescrever R-β como
   R-β1/R-β2/R-β3, com a convenção de "EF ⊢ fórmula aberta" declarada, e
   registrar que a "montagem particular" significa "instâncias
   particulares de coleção ou prova uniforme para este `π`".
2. **Testar o colapso com X:** decidir se R-β3 é a mesma pergunta que o
   candidato X (prova uniforme de `¬τ_{N_s}`); se sim, fundir os dois
   itens e atacar um só.
3. **Buscar obstrução finita ao fechamento** (análogo de (∗′_fin) para
   R-α): um `A ⊆ T_PV` finito com `A + (S2)(S3)(S4)` bloqueando a coleta
   das instâncias por-`v` — ou registrar que não há obstrução finita
   visível.
4. **(D-loc)** — a forma local de (C-coord), restrita aos nomes de um
   `T_f` dado; aberta; para o `T_f` de (Q-W) vale vacuamente.
5. **Ambiguidade 9** — convenção operativa de `[τ_N]` vs. leitura literal
   de H1 §1.1; os veredictos que a usam (Q-compactness, no-G, Thm 2.1
   refutado) herdam-na.
6. **Ambiguidade 11** — os valores de `D(α,i)` para `i` novo; (Q-aut) é a
   pergunta sobre eles.
7. **Decisão (K1)/(K3)** — de Euzébio, não um teorema; adotar (K1) é
   adotar (Q-aut) = NÃO.

**Registro no dossiê (após aprovação de Euzébio; nada no GitHub até lá):**

- DD16 atualizada: R-β auditado — enunciado desambiguado em R-β1/R-β2/
  R-β3; correção bibliográfica de N1 §0.3; dois bloqueios empilhados;
  K.2 mata só o esquema global BB; obstáculo de tamanho colapsa em X;
  R-β independente de (C1′) nos dois sentidos; N.2/N.3 inalterada (C).
  Adendo §6: atalho (Q-W)+N.1 bloqueado; relações exatas R-β/(C1′);
  mecanismo `e_T` explicitado; correção da equivalência de
  q-compactness §1 (direção ⟸ aberta para `T_f` não-padrão).
- Correções: N2 §3 (três perguntas fundidas); N1 §0.3 (seção inexistente);
  "montagem particular" (nome sem conteúdo especificado).
- Novo documento: `krajicek_ddp/c-coord-r-beta.md` (este); INDICE v6.75 →
  v6.76; adendo §24 no relatório consolidado.

## 6. Adendo — o atalho (Q-W)+N.1, as relações exatas com (C1′) e o mecanismo `e_T`

Adendo de 10/12/2026 (segunda passada sobre R-β): o documento acima deixa
um atalho aparente sem exame — (Q-W)+N.1 pareceria dar `EF ⊢ Taut(α)` sem
compressão — e duas precisões. Nada aqui muda o veredito do §3.

### 6.1 O atalho (Q-W)+N.1 — examinado e bloqueado (P)

(Q-W) prova `[C_{N_s}] = 0` em `B(p)`, i.e. `[σ_s] = 1`, e o documento
identifica isso com "`M_0 ⊨ EF ⊢ ¬⋀T_f` — refutação EF interna"
(`c-coord-q-compactness.md` §1). N.1 daria então `M_0 ⊨ EF ⊢ Taut(α)` —
o alvo de R-β, sem compressão nenhuma. Se o atalho valesse, (C1′)
estaria refutada e R-β seria inócua.

Não vale — e o ponto é sintático (P). A prova (⇒) de N.1 minera, da
derivação `e` de `σ_s`, a instância de `¬τ_{N_s}` que `e` encerra, e
extrai daí os fatos por-`v` (`¬Fals(v, α_{s(v)})`, via N.0(c)). Para
isso, `e` tem de ser uma derivação da sentença **literal**
`σ_s = δ_{N_s} ∧ ¬τ_{N_s}`, com `τ_{N_s}` a big-disjunção sobre todos
os `q` (H1 §1.1). O que (Q-W) entrega é `[σ_s] = 1` em `B(p)` sob a
convenção operativa — `[τ_{N_s}] = 0` via o representante constante
(`c-coord-q-w.md` §5.2). A "derivação" que essa computação entrega é,
em substância, a prova do **Lema δ** (invariante de laço, `O(|α|)`):
uma derivação de `δ_{N_s}`, que **não contém** nenhuma instância de
`¬τ_{N_s}` e nada diz sobre os disjunctos de `τ`. A travessia entre
as duas é a prova literal de `¬τ_{N_s}`, de tamanho `~2^t`, cuja
existência em `M_0` é aberta — é a Ambiguidade 9, agora localizada
na ponte de N.1.

> **Teorema (bloqueio do atalho, (P)).** A refutação de (Q-W) não
> alimenta a prova (⇒) de N.1. (C1′) segue aberta; R-β segue sendo
> a rota viva do lado (α).

### 6.2 As relações lógicas exatas entre R-β e (C1′) (P)

A frase "independente nos dois sentidos" do §2 item 7 precisa de
precisão — as relações exatas são:

- R-β resolvida no sentido forte (compressão + montagem exibindo
  `EF ⊢ Taut(α)` neste `M_0`) ⟹ ¬(C1′) para este `M_0`. (C1′) é
  por-modelo, logo decidir o chifre (α) para este `M_0` é decidir
  (C1′) como enunciada.
- (C1′) ⟹ R-β2 falha: se `EF ⊬ Taut(α)`, o fechamento não pode
  valer (o fechamento daria a prova).
- R-β sem sucesso **não** implica (C1′): `Taut(α)` poderia ter
  prova EF sem relação com `π`.
- (C1′) **não** implica R-β1 falha: `EF ⊢ α` (aberta) pode valer
  mesmo com `EF ⊬ Taut(α)` (fechada).

Logo: R-β e (C1′) não são logicamente independentes — há
implicações num sentido — mas nenhuma rota exibida decide (C1′),
que é o conteúdo correto do §2 item 7.

### 6.3 O mecanismo do carregador `e_T` (C)

A direção `EF ⊢ Taut(α)` ⟹ compressão era "plausível (carregador
`e_T`, (C))" (N1 §0 item 3). O mecanismo pode ser explicitado: dada
uma derivação `e_T` de `Taut(α)` (a tabela-verdade de `α`), deriva-se
a fórmula aberta `α` por análise de casos sobre os átomos, cada ramo
lendo a linha correspondente da tabela. Tamanho `poly(|e_T|)` —
polinomial no tamanho da prova da tabela. Falta exibi-lo como função
PV em `M_0` e conferir contra a convenção de `Taut(α)` (big-and vs.
forma universal `∀v∃i<m ¬Fals(v,α_i)`). Até lá, segue (C).

### 6.4 Correção: a equivalência de q-compactness §1 (P)

A equivalência "`[⋀T_f] = 0` ⟺ `M_0 ⊨ EF ⊢ ¬⋀T_f`" de
`c-coord-q-compactness.md` §1 vale como **convenção operativa** na
direção ⟹ (por sonoridade, `Ref_EF ∈ T_PV`); a direção ⟸ é a
**completude de EF relativa a `B(p)`**, aberta (C) para `T_f`
não-padrão. O veredito "Q-compactness SIM" de `c-coord-q-w.md` deve
ser lido com essa qualificação: vale sob a convenção operativa; a
refutação literal (a derivação de `¬(δ→τ)` com `τ` literal) segue
aberta.

## 7. Fontes

`N2_residuals_RA_RB.md` v5 (§§2–4, 7 — R-β; K.2; montagem particular);
`N1_refutacao_interna_CN_s.md` §§0, 4–5 (§0 item 3; §4; §5.6–5.7);
`H1_colecao_refutacao.md` §§1.1–1.3, 2.2, 3.3, §4;
`G2_semente_Fsent.md` §2.3 (coleção sharply-bounded), §2.5.1 (compressão
externa sob NP=coNP);
`c-coord-abertos.md` §4.3 (R-β), §4.1 (N.2/N.3);
`c-coord-r-alfa.md` §7 (próximos passos);
`c-coord-r-alfa-fin.md` ((∗′_fin));
`c-coord-extracao-reformulada.md` §§4–5 (candidato X; (A) bloqueada);
`c-coord-q-w.md` §4 (`T_f` de `N_s`; Q-compactness provada);
[K19] arXiv:2506.20221.

## Classificação epistêmica

- (A) Fontes: N1 §§0, 4–5; N2 §3; G2 §§2.3, 2.5.1; J1 (K.2).
- (P) A desambiguação em R-β1/R-β2/R-β3; a correção bibliográfica de
  N1 §0.3; os dois bloqueios empilhados; K.2 matar só o esquema global
  BB; o colapso do obstáculo de tamanho em X; a independência de R-β
  em relação a (C1′) nos dois sentidos.
- (C) Cada uma das três perguntas R-β1/R-β2/R-β3; a existência de prova
  uniforme; o colapso R-β3 = X; qualquer obstrução finita ao fechamento.
- (P, adendo §6) O bloqueio do atalho (Q-W)+N.1; as relações exatas
  R-β/(C1′); a equivalência de q-compactness §1 como convenção operativa
  (direção ⟸ aberta para `T_f` não-padrão).
- (C, adendo §6) O mecanismo `e_T` por eliminação da tabela-verdade.
