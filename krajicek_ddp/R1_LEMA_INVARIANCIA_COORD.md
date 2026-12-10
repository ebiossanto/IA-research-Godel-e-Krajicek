# R1* — lema de invariância e (C-coord)

**Data:** 10/12/2026
**Destino no dossiê:** `krajicek_ddp/R1_LEMA_INVARIANCIA_COORD.md` (arquivo novo, parte do patch de R1*)
**Origem:** extraído de `q1-plano-fechamento.md` (§§2, 3 e 8), sem alterar nenhuma definição. Este arquivo é o conteúdo completo do arquivo novo do patch; os diffs de `INDICE.md` e de `RELATORIO_CONSOLIDADO.md` não estão incluídos aqui porque foram redigidos a partir da leitura do texto e não puderam ser testados com `git apply` neste ambiente — precisam de verificação num checkout limpo antes de aplicar.
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura.
**Contexto:** Q1 (carta a Jan Krajíček, 11/10/2026) perguntava a semântica pretendida de `τ_N` — `q` total ou parcial? A resposta de 30/11/2026 confirmou Q2 e esclareceu Q3/Q4, mas deixou Q1 sem resposta. Decisão de 01/12/2026: Q1 fica como questão interna; nenhum contato novo com o autor é proposto aqui.

---

## 1. R1* — leitura de trabalho

> **R1*.** A leitura R1 **restrita a `q` totais**, com a seguinte cláusula de alcance: as consequências de `τ_N` (ponto fixo, `C_N ≡ ⊤`) são afirmadas **apenas para nomes padrão** com a guarda `R(N) ⊆ m` (automática em todo modelo, por M.0+M.5). Para nomes não-padrão, R1* **não afirma** ponto fixo nem valor de `τ_N` — registra apenas o comportamento conhecido: `τ_{N_s} ≡ 0` sob `q` total (M.2).

Formalmente: `τ_N^{R1*} := ⋁_{q total} (Fals(q, (α)_{code(N,q)}) = 1)`.

### O que R1* entrega (P, por redução a resultados do dossiê)

1. **Para nomes padrão:** K-FP′ (`J2` §2) dá `τ_N^{R1*} ≡ 1` (constante); o construtor-joint (`J2` §3, Prop. J.6-a′) estende a famílias finitas-padrão sem `¬φ`, sob **ambas** as leituras (R1 e alternativa), com testemunha comum `q†`. Logo **C.3 é negativa nesse alcance**, independente do modelo.
2. **Para `N_s` (não-padrão):** M.2 dá `τ_{N_s}^{R1*} ≡ 0` e `C_{N_s} ≡ ⊥` em todo `M_0 ⊨ T_S` — o canto adversarial permanece real sob R1*.
3. **N.1 firme no escopo R1*:** a redução `EF ⊢ σ_s ⟺ EF ⊢ Taut(α)` (`N1` §3) usa M.2, que vale sob R1* — logo N.1 vale sob R1*.

### O que R1* deliberadamente não faz (C)

- Não decide Q1-a/Q1-b para nomes não-padrão sob merge: é uma **reformulação de trabalho**, não uma decisão semântica.
- Não resolve a pressão (ii) — a coordenação continua ausente fora do alcance padrão.
- Não toca N.2/N.3, R-α, R-β, H-χ, Q-compactness.

### Por que R1* é a reformulação certa (P)

R1* é exatamente a conjunção do que o dossiê **já provou**: K-FP′ (padrão) + M.2 (não-padrão, total). Ela não acrescenta nenhuma hipótese nova — apenas **declara o alcance** em que cada resultado vale e **restringe a disjunção a `q` totais**, que é a noção-padrão de Kra95/Kra19 (atribuição definida como total: Kra95 §4.2, p. 25; Kra19 §1.1, p. 12). Qualquer resposta futura do autor a Q1 só poderia **alargar** R1*, nunca contradizê-la no alcance padrão.

---

## 2. Lema de invariância — versão autônoma, restrita a nomes padrão

### Enunciado

> **Lema de invariância (nomes padrão).** Seja `N` um nome padrão, com `R(N) ⊆ m` (guarda automática em todo modelo, por M.0+M.5). Seja `τ_N^tot` a disjunção de `τ_N` restrita a `q` totais. Então `τ_N^tot ≡ 1` (constante) e `τ_N ≡ 1` na mesma leitura — isto é, restringir a disjunção a `q` totais não muda o valor de `τ_N` para nomes padrão. O lema afirma **existência de uma testemunha total**, não validade para todo `v`.

### Prova (esboço, por redução a K-FP′)

- **Direção (⇐): provada (P).** Todo disjuncto de `τ_N^tot` é um disjuncto de `τ_N`. Logo `τ_N^tot(v) = 1 ⟹ τ_N(v) = 1`, em qualquer leitura, por inclusão de conjuntos de disjunctos.
- **Direção (⇒), nomes padrão: por K-FP′ (P).** O argumento não estende um `q` dado — estender `q` pode mudar `code(N,q)`, e essa é a lacuna do caso geral. Em vez disso, constrói um testemunho total independente: por `J2` §2 (Teorema K-FP′), para `N` padrão com `R(N) ⊆ m`, existe `q*` **total** em `M_0` com `Fals(q*, (α)_{code(N,q*)})` — o ponto fixo, construído por colagem dos falsificadores `g_i` sobre os `D_i` disjuntos por (S2), com escolha sobre padrão-muitos índices. Logo `τ_N^tot = 1` para tais `N` — e `τ_N = 1` também, pois `q*` é um disjuncto de `τ_N` em qualquer leitura (sob a alternativa-merge, `q*` total fundida com `v` é `q*`).
- **Qualificação do merge-padrão.** Sob merge, o construtor-joint dá uma testemunha comum `q†` (total) para a família — mas a versão "para **todo** `v*`" de J.6-a **colapsa**; o que vale é a existência da testemunha certa, não a validade para todo `v` (`J2` §1; `J2` §3; `J2` §2 Nota). Essa qualificação está incorporada ao enunciado acima.

**Status:** (P) por redução a K-FP′ — a conclusão segue de K-FP′, mas a redação como lema autônomo **ainda não foi submetida ao referee hostil interno** do dossiê. É o próximo passo de verificação, não um teorema já auditado.

### Veredito sobre o lema em geral

| Alcance | Status |
|---|---|
| Direção (⇐), qualquer leitura | **Provado** (inclusão) |
| Nomes padrão, `R(N) ⊆ m` (automática) | **Provado via K-FP′** (lema autônomo acima; referee pendente) |
| Nomes não-padrão, sob R1 | **Plausível (C)** — depende de fixar `Fals` só para totais |
| Nomes não-padrão, sob merge parcial | **Falso ou aberto** — `N_s` é o contraexemplo candidato (M.2) |
| Enunciado universal (todo `N`) | **Não provado; falso sob merge** |

**Conclusão honesta:** o lema de invariância **não** fecha Q1 em geral. Ele fecha Q1 **no alcance padrão** (via K-FP′) e **sob R1** (por coerência definicional). O que resta em aberto é exatamente o território não-padrão sob a leitura merge — onde vive M.2 e onde a pressão (ii) morde.

---

## 3. (C-coord) — a coordenação que falta (pressão (ii))

No passo (2) da prova do Teorema 1.1 (no-G) em `H1` §1.2, a inferência `ν_G(τ_N) = 1 ⟹ M[G] ⊨ (¬(α)_i) ∈ SAT` com `i = ν_G(N)` exige o seguinte, que **nada fornece**:

> **(C-coord).** Para todo `M_0 ⊨ T_S`, todo `G` universal em `B(p)` e todo nome `N ∈ Names_M(p)`:
>
> ```
> ( ν_G(δ_N) = 1  ∧  ν_G(τ_N) = 1 )
>   ⟹  ∃q ∈ M ( q codifica atribuição
>              ∧ Fals(q, (α)_{code(N,q)}) = 1
>              ∧ code(N,q) = ν_G(N) )
> ```
>
> onde a igualdade `code(N,q) = ν_G(N)` é avaliada em **`M[G]`**, com `code(N,q) ∈ M` visto pela imersão canônica `M ↪ M[G]` (cofinal, `Σ^b_1`-elementar).

Em palavras: **o `q` que testemunha `ν_G(τ_N) = 1` falsifica `(α)_i` com `i` igual ao valor genérico do nome** — e não um índice qualquer `i' ≠ ν_G(N)`.

**Variantes conforme Q1-b:**

- **(C-coord)^tot**: o quantificador é `∃q ∈ Q_tot`, onde `Q_tot = {q ∈ M : q` codifica uma atribuição **total**`}`. É a versão que o passo (2) precisa sob R1 e sob a alternativa-total.
- **(C-coord)^par**: o quantificador é `∃q ∈ Q_par`, onde `Q_par` admite `q` parciais. **Esta versão é mal-formada até que se fixe uma semântica de `Fals(q, ·)` para `q` parcial** — tal semântica não existe em Kra95/Kra19 como noção-padrão. Sob a leitura merge, (C-coord) sequer pode ser enunciada sem esse pré-requisito.

**Negação exata — ¬(C-coord):** existe `M_0 ⊨ T_S`, existe `G` universal e existe nome `N` tais que `ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1 ∧ ∀q ∈ M ( (q codifica atribuição ∧ Fals(q, (α)_{code(N,q)}) = 1) ⟹ code(N,q) ≠ ν_G(N) )`. Isto é: `τ_N` avalia 1 sob o genérico, mas **todo** falsificador testemunha aponta para um índice diferente do valor genérico do nome. ¬(C-coord) é exatamente o conteúdo da rota do contraexemplo (rota (E) abaixo).

### Cinco ambiguidades registradas

1. **Domínio de `q` (Q1-b).** É a própria Q1-b; (C-coord) herda a ambiguidade e por isso foi parametrizada em `^tot`/`^par`. Não há como enunciá-la sem decidir, ao menos provisoriamente, o domínio.
2. **`Fals` para `q` parcial.** Sob merge, o predicado `Fals(q, ·)` não tem semântica fixada (Kra95/Kra19 só definem atribuição total).
3. **`ν_G(N)` vs `code(N,q)`.** O primeiro vive em `M[G]`; o segundo, em `M`. A igualdade só faz sentido pela imersão `M ↪ M[G]`. Lida como igualdade **em `M`**, a sentença seria sem sentido.
4. **O `q` genérico não está na disjunção.** A restrição da atribuição genérica aos átomos de `N` é um objeto de `M[G]`, não de `M`. (C-coord) **não** afirma que esse `q` genérico testemunha `τ_N` — afirma apenas que *algum* `q ∈ M` testemunha com o índice certo, que é exatamente o que o passo (2) precisa.
5. **(C-coord) é só metade do "Sentido".** O "Sentido" de `H1` §1.1 é uma **equivalência**; (C-coord) é a direção `⟹` restrita a testemunhas em `M`. A direção `⟸` exigiria um falsificador **em `M`**, que `SAT` em `M[G]` não fornece. É um problema **separado**, também não resolvido.

### Rotas para a coordenação

| Rota | Ideia | Status |
|---|---|---|
| **(A) Restringir ao alcance padrão (K-FP′)** | Para nomes padrão, o ponto fixo `q*` está em `M_0`; a coordenação é interna e não há lacuna | **Funciona — é R1* (§1)**. Custo: nada diz sobre nomes não-padrão, onde vive M.2 |
| **(B) Provar a coordenação via forcing ([Kra98] Claims 1–2)** | Mostrar que, para o genérico `G`, o `q` testemunha pode ser tomado como a restrição genérica, com `code(N,q) = ν_G(N)` | **Aberta (C)**. Exigiria um argumento de forcing novo; nenhum arquivo do dossiê tenta esta rota |
| **(C) Redefinir `τ_N` com a coordenação embutida** | Disjunção sobre `q` com a condição adicional `code(N,q) = j` amarrada ao valor do nome | **Bloqueada (P)**. `ν_G(N)` não é exprimível como circuito em `B(p)` |
| **(D) Aceitar (C-coord) como hipótese condicional** | Assumir (C-coord) explicitamente; M.2/N.1 passam a valer **condicionalmente** a ela fora do alcance padrão | **Disponível agora (C)**. Honestidade, não progresso matemático — mas impede que a lacuna seja esquecida |
| **(E) Contraexemplo: modelo onde a coordenação falha** | Construir `M_0` e `G` com `ν_G(τ_N) = 1` mas testemunha de índice `i' ≠ ν_G(N)` | **Aberta (C)**. Seria o fechamento negativo de Q1 no alcance não-padrão; nenhuma tentativa registrada |

**Veredito (P):** a pressão (ii) **não tem solução no dossiê hoje**. A rota (A) dissolve-a no alcance padrão e é o conteúdo de R1*. As rotas (B) e (E) são os dois únicos caminhos matemáticos reais para além de R1* — e ambas estão completamente abertas.

---

## 4. Tabela 3 × 2 — anexo de escopo

**Como ler.** "M.2 vale?" = o fenômeno de M.2 (`C_N ≡ ⊥`, trap fechado) vale para nomes nesse alcance? "N.1 vale?" = a redução de N.1 (`M_0 ⊨ EF ⊢ σ_s ⟺ M_0 ⊨ EF ⊢ Taut(α)`) vale nesse alcance? M.2 e N.1 são teoremas **sobre o seletor `N_s`** (não-padrão); na coluna padrão, a célula registra o **análogo** (K-FP′/J.6-a′), com essa qualificação explícita. Estado epistêmico: **(P)** = provado no dossiê (com referee); **(C)** = conjectura; **aberto** = não decidido.

| | **Nomes padrão** (`R(N) ⊆ m`, automática por M.0+M.5) | **Nomes não-padrão** |
|---|---|---|
| **R1** (`q` total; `τ_N` independente de `v`) | **M.2: NÃO.** Não há trap: `τ_N ≡ 1` (constante) por K-FP′; nomes padrão nunca são adversariais. Fonte: `J2` §2 (K-FP′); `M` §3 (M.3(b), M.5). Estado: **(P)**. **N.1: NÃO SE APLICA** (N.1 é sobre `σ_s`, i.e. sobre `N_s`). Análogo: (Hjoint) vale e C.3 é negativa nesse alcance (J.6-a′). Fonte: `J2` §3. Estado: **(P)**. | **M.2: SIM.** `C_{N_s} ≡ ⊥` em todo `M_0 ⊨ T_S` (`δ ≡ 1`, `τ ≡ 0`). Fonte: `M` §2, Teo. M.2 (v4 RECOMENDADO). Estado: **(P)**. **N.1: SIM** (como equivalência, no escopo). Fonte: `N1` §0.1, §3, Teo. N.1 (escopo declarado: R1 ou alternativa com `q` total). Estado: **(P)** — a equivalência está provada; *qual* chifre da dicotomia N.2 vale é que permanece aberto (C1′ é (C)). |
| **Alternativa com `q` total** (`τ_N` depende de `v`; `q ⊗ v = q`) | **M.2: NÃO.** Mesmo veredito que sob R1: o trap fecha igual para `q` total; K-FP′ sobrevive sob qualquer leitura. Fonte: `M` §2 ressalva; `M` §4 (alinhamento); `J2` §2 Nota. Estado: **(P)**. **N.1: NÃO SE APLICA** (mesmo análogo que sob R1). O construtor-joint fecha **ambas** as leituras, com testemunha comum `q†`. Fonte: `J2` §3 (Prop. J.6-a′). Estado: **(P)**. | **M.2: SIM.** O trap fecha igual (`q ⊗ v = q`). Fonte: `M` §2 ressalva; `M` §4. Estado: **(P)**. **N.1: SIM** (como equivalência, no escopo). Fonte: `N1` §0.1, §3 (escopo inclui a alternativa-total). Estado: **(P)** — mesmo comentário sobre a dicotomia N.2. |
| **Alternativa merge parcial** (`q` parcial fundida com `v`) | **M.2: NÃO** (com qualificação). Nomes padrão continuam não-adversariais: o construtor-joint dá uma testemunha comum `q†` (total) para a família — mas a versão "para **todo** `v*`" de J.6-a **colapsa**; o que vale é a existência da testemunha certa, não a validade para todo `v`. Fonte: `J2` §1; `J2` §3; `J2` §2 Nota. Estado: **(P)** com a qualificação registrada. **N.1: NÃO SE APLICA** (mesmo análogo; a qualificação acima vale aqui também). | **M.2: ABERTO.** O trap **pode abrir**: o índice é mau para `q ⊗ v`, mas o falsificador avaliado é `q` — `τ_{N_s}(v)` pode valer 1 para algum `v` enquanto `τ_{N_s}^tot ≡ 0`. Fonte: `M` §2 ressalva; `M` §6 (lacunas honestas). Estado: **aberto** — `N_s` é o contraexemplo candidato. **N.1: NÃO VALE / NÃO SE APLICA.** O escopo de N.1 exclui o merge: sob `q` parcial, `σ_s` pode ser **falsa** e a equivalência não se aplica. Fonte: `N1` §0.1, §5.1 (ressalva 1). Estado: **fora do escopo** — não é uma refutação de N.1, é a fronteira do seu escopo. |

### Critério de aceite — atendido, com duas qualificações

**Critério:** a tabela deve mostrar, sem ambiguidade, que a resposta a Q1 só muda as células não-padrão sob merge — e que, em todas as outras células, R1* já decide.

**Veredito: ATENDIDO.**

1. **Coluna padrão é invariante por leitura (veredito).** Nas três linhas, o veredito é o mesmo: M.2 não ocorre; N.1 não se aplica e o análogo (K-FP′/J.6-a′) está provado. A única diferença é de **forma**, não de veredito: sob merge, J.6-a vale como existência de testemunha comum, não como validade para todo `v*`.
2. **Coluna não-padrão: linhas R1 e alternativa-total são idênticas em veredito.** M.2 sim; N.1 sim (como equivalência). A distinção R1 vs alternativa-total **não muda nenhum veredito** da tabela — só o mecanismo. **Só a linha merge difere, e só na coluna não-padrão** (M.2 aberto; N.1 fora do escopo).

**Consequência (P).** A tabela isola o conteúdo decisório de Q1: **Q1-a (R1 vs alternativa) é inerte para M.2/N.1; o que decide é Q1-b (`q` total vs parcial), e só no alcance não-padrão.** R1* decide 5 das 6 células; a 6ª, merge/não-padrão, fica explicitamente aberta.

**O que a tabela NÃO mostra (e não devia mostrar).** A tabela não decide (C-coord): ela mostra **onde** a falha de (C-coord) faria diferença (a célula merge/não-padrão), mas não prova nem refuta (C-coord). Em particular, não diz nada sobre a direção `⟸` do "Sentido" nem sobre as rotas (B)/(E).

---

## 5. O que falta agora

1. **Referee interno do lema autônomo da §2** (passo 2 do plano de fechamento).
2. **Decidir a rota para (C-coord)^tot:** hipótese explícita agora (rota (D)), ou forcing (B) / contraexemplo (E) como pesquisa aberta.
3. **Registrar R1* no `INDICE.md` (v6.62: DD7 passa de condicional a firme sob R1*; nasce a frente DD15) e no `RELATORIO_CONSOLIDADO.md`** (nota de atualização em M.2, item de Q1 reescrito, adendo de 10/12) — com a tabela da §4 como anexo de escopo. Os diffs desses dois arquivos precisam de verificação com `git apply` num checkout limpo antes de aplicar.
4. **Formalizar em Lean 4 o fragmento padrão** (K-FP′ + M.0/M.5) — o único fragmento fechado.
5. **Não afirmar fechamento de Q1 além de R1*.** Fechar Q1 em geral exigiria decidir a célula merge/não-padrão — rotas (B) ou (E), ambas abertas.
6. Depois: célula merge/não-padrão, R-α e R-β, H-χ, Q-compactness e auditoria externa; e o envio do e-mail de agradecimento a Krajíček, que continua aguardando envio manual.

---

## Fontes

`H1_colecao_refutacao.md` §1.1–1.2; `J2_ponto_fixo.md` §§1–3; `M_canto_adversarial.md` §§1–3, 6; `N1_refutacao_interna_CN_s.md` §§0.1, 3, 5.1; `CARTA_RESPOSTA_Q2Q4_RECEBIDA.md` §§2, 6; [K19] arXiv:2506.20221 (v4/v5); Kra95 §4.2, p. 25; Kra19 §1.1, p. 12. Detalhe completo por afirmação em `q1-plano-fechamento.md` §6.
