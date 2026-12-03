# Resposta de Krajíček a Q2–Q4 (e-mail de 30/11/2026)

**Data de recebimento:** 30/11/2026 (~04:00 UTC) · **registrada e incorporada
em 01/12/2026** (após a rotina de varredura `pequalnp/` do dia).
**Remetente:** Jan Krajíček · **em resposta a:** `CARTA_FINAL_ENVIO.md`
(e-mail de 11/10/2026 18:14, seção *Four questions*). Idioma: inglês.

> **Escopo (honestidade de classificação):** tudo abaixo que é *afirmação do
> autor sobre o seu próprio artigo* está classificado **(A)** com esta fonte
> (o e-mail, transcrito *verbatim*); leituras nossas são **(P)**; hipóteses de
> reconciliação são **(C)**. Nada aqui é prova formal.

---

## 1. Texto original (inglês — verbatim)

> Dear colleague, re your questions:
>
> Q2: yes —
>
> Q3: I do not see any (8) anywhere. Conditions in the problem: M* gives a
> room to arrange some extra properties of a model that may be needed in the
> construction of M' and which M may not have (e.g. in the {Thm.9.4.2}[7] this
> is that lengths n^c, c standard, are not cofinal in Log(M*)) and (i)
> implies, in particular, that the existence of proofs is preserved. The
> theorem in [7] then yields M' satisfying (ii) and also (iii).
>
> — Q4: hypothesis about M —
>
> Best, J.Krajicek

## 2. Tradução (PT, revisada)

> Prezado colega, sobre suas perguntas:
>
> Q2: sim —
>
> Q3: não vejo nenhum (8) em lugar algum. As condições no problema: M* dá
> espaço para organizar propriedades extras de um modelo que podem ser
> necessárias na construção de M' e que M pode não ter (ex.: no
> {Teo. 9.4.2}[7] isto é que comprimentos n^c, c padrão, não são cofinal em
> Log(M*)) e (i) implica, em particular, que a existência de provas é
> preservada. O teorema [7] então produz M' satisfazendo (ii) e também (iii).
>
> — Q4: hipótese sobre M —
>
> Melhores cumprimentos, J. Krajíček

**Nota de rótulo:** ele respondeu começando em **Q2** — a **Q1 da carta
(semântica de `τ_N`: leitura (R1), `q` total?) não houve resposta**; as
perguntas do *corpo* da carta (a dicotomia "leitura forte × item (5) sem
argumento" com o chifre `P≠NP`, e "am I missing an argument?") também não
foram endereçadas diretamente.

---

## 3. Decomposição Q-a-Q

### Q2 — convenção de código: "yes" → **(A)**

A pergunta enviada (`CARTA_FINAL_ENVIO.md` L97–99): *"do the bits of α enter
the formulas as **constants**?"*. Resposta: **sim**.

- **(A✔)** Os bits de `α` entram nas fórmulas como **constantes** — confirma
  a leitura que sustenta o **Lema (iv)** do apêndice da carta e a convenção de
  código do dossiê (`G2`/`J1`).
- **(A✔) verificação textual correlata:** no artigo, a equação **(8)**
  `M* ⊨ ∀i<m (¬α_i) ∈ SAT` é derivada de `M*` *preservar as propriedades
  `Σ^b_1(PV)` de elementos de `M`* (v5 HTML L800–804; v4 HTML L791) — coerente
  com leitura por constantes.
- **Propagação:** `C2_ddres_k.md` (nota epistolar), `L1` L.1′ (convenção
  `bits de α = constantes` já (A✔) pelo referee; agora **autor- confirmada**).

### Q3 — (8), condições do Problema 2.1, característica de [7, Thm 9.4.2]

Três sub-perguntas; três respostas:

1. **"(8) era exigido em M′?" → "I do not see any (8) anywhere."**
   - **Leitura mais forte (P):** ele respondeu **no espaço das condições**:
     a frase seguinte ("Conditions in the problem: …") lista as condições e
     **(8) não está entre elas** — (8) **não é condição do Problema 2.1**,
     é uma **equação derivada** na prova (dois passos após (7)), exatamente
     como nosso apêndice classificou ("`(1)…(8)` são equações do artigo").
   - **Verificação nossa (A-verificação de fonte):** a equação numerada
     **(8)** existe **uma vez** em cada versão — v4 HTML L791 e v5 HTML L802,
     conteúdo `M* ⊨ ∀i<m (¬α_i) ∈ SAT` — e **não é referenciada por número
     em mais nenhum ponto** do texto HTML de nenhuma das duas versões
     (grep `\(8\)`: 1 ocorrência por arquivo). Ou seja: nunca é *invocada*
     como premissa numerada — só exibida.
   - **Hipóteses de reconciliação (C), não afirmadas ao autor:**
     (C-a) ele leu a pergunta "was (8) required in M′?" como "existe (8) entre
     as condições?" e respondeu em espaço de condições; (C-b) a versão com que
     trabalha (LMCS/publicada) numera as exibições de outro modo. **Não
     contestamos a resposta dele** — as duas constatações (a dele e a nossa)
     são compatíveis com (C-a), que é a leitura que a própria estrutura da
     frase impõe.

2. **"Leitura pretendida de (i)–(iii)" → descrição do autor → (A).**
   - As condições, segundo ele: `M*` = **sala para arranjar propriedades
     extras** que `M` pode não ter; **(i) ⇒ em particular a existência de
     provas é preservada**; **o teorema [7] produz `M′` satisfazendo (ii) e
     (iii)**.
   - **Mapeamento nosso (P) com verificação textual (A):** no Problema 2.1
     (v4/v5 HTML): item **(1)** = `M*` preserva todas as propriedades
     `Σ^b_1(PV)` de elementos de `M` (v5 L585–589); item **(2)** =
     `M′ ⊨ T_PV + (¬φ) ∈ SAT` (v5 L590–593); item **(3)** =
     `Log(M*) = Log(M′)` (v5 L594–597) — esta é a equação **(7)** (v5
     L790–792). A carta e a resposta dele usam a notação romana
     `(i)(ii)(iii)`; o HTML rotula `(1)(2)(3)`.
   - **Leitura (P):** (ii)+(iii) são **conclusões do teorema [7, Thm 9.4.2]**
     na construção — i.e., a rota é `M → M* → M′` com `Log` igual entre
     `M*` e `M′` obtida **pelo teorema [7]**, não por manipulação textual.

3. **"Que característica de [7, Thm 9.4.2] você tinha em mente no item (5)?"
   → "lengths n^c, c standard, are not cofinal in Log(M*)" → (A).**
   - **(A)** a característica pretendida é a **não-cofinalidade de
     `{n^c : c padrão}` em `Log(M*)`** — a propriedade extra que `M*` existe
     para garantir e que `M` pode não ter.
   - **Leitura (P):** isto responde ao *sub-ponto* da pergunta "qual
     característica de [7]", **não** à pergunta do corpo ("uma característica
     da força em [7, Thm 9.4.2] que **também impeça novos elementos de medida
     velha abaixo de `m`**?") — não-cofinalidade de comprimentos em `Log(M*)`
     não é, por si, essa barreira. **A pergunta do corpo segue sem resposta.**

### Q4 — Condition 1: "hypothesis about M" → **(A)**

A pergunta enviada (L105–108): *Condition 1 (φ sem prova em M em nenhum pps)
— hipótese **sobre** o modelo ou algo a ser **derivado**?* Resposta: **hipótese
sobre M**.

- **(A✔)** Condition 1 é **hipótese imposta sobre o modelo base `M`**, antes
  da construção — confirma nossa leitura do Lema (iv) e é **verbatim do
  artigo**: o Problema 2.1 abre com *"Assume `M ⊨ T_PV` and that it satisfies
  Condition 1 in Theorem 2"* (v5 HTML L572).
- **(A✔) consequência registrada:** a objeção da carta ("como hipótese,
  instancia a própria incompletude que você avisa em L21–22") **perde o status
  de mal-entendido de leitura** — a leitura é a dele; o que permanece é
  nosso **(P)/(C)**: o que *se segue* disso para a instância (a discussão
  L.1′ permanece com o referee final, §4 abaixo).

---

## 4. Referee hostil (auto-auditoria da interpretação)

**(R1) "Ele não viu (8) em lugar algum" × nossa verificação HTML.**
Objeção: estamos afirmando que (8) existe (tag numérica em v4 e v5) e que ele
afirma o contrário — contradição factual? Resposta: **não**, se (C-a) vale.
A frase dele é seguida imediatamente pela enumeração das *condições*; a
pergunta que ele estava respondendo era "(8) era **exigido em M′**?". A
formulação honesta é: **(8) não é condição (A, por ele); (8) é uma equação
exibida e nunca invocada por número (A, por verificação própria)**. Nunca
afirmar que "ele errou" ou que "(8) não existe no artigo". Se houver contato
futuro, a frase certa é: *"equation (8) is displayed once in v4/v5 but is
never referenced by number — which matches your reading"*. Resíduo (C-a) fica
marcado; não promover a (A) sem novo dado.

**(R2) As leituras (i)–(iii) dele enfraquecem o chifre da convenção-forte
(L.1′ §2)?** O chifre forte usa: `(1)` entrega `(8)` + fechamento/`Log` ⟹
`(1)+(2)+(3)` inconsistentes via `(8)`. A resposta dele: (i) é sobre **`M*`**
(como impresso), (ii)/(iii) são entregues por [7], `(8)` é derivada de (i)
no artigo (v5 L804: *"as it preserves the Σ^b_1(PV)-properties from M"*).
**O passo que o chifre precisa — transferência de `SAT` de `M*` para `M′`
ao longo de `Log(M*) = Log(M′)` — não é endereçado por ele.** Veredito: a
**dicotomia não é resolvida nem refutada**; ela ganha as leituras pretendidas
**(A)** e o *referee final* do §2 do `L1_phi_insatisfativel.md` **continua
pendente**, agora com menos graus de liberdade. Nada promover no `INDICE`
para "dicotomia fechada".

> **✚ 03/12/2026 — referee final CONCLUÍDO (rodada 4 de `L1_referee.md`).**
> A transferência foi **decomposta e endereçada**: **T1** (`i_0 ∈ M*` — cadeia
> `F1_REVISAO` §2, ressalvas r1–r3 (C), r1 aberta) e **T2** (`SAT M*→M′` — o
> *"hence by (8)"* do artigo v4 L807, (A✔) que ele o executa, justificativa (C))
> — ambos **herdados do próprio item (5) do artigo**, escritos na §2 com status;
> convenção forte **definida** (C1); fork na forma do NOTA MAIOR-3 (C3);
> instância 2.1-legítima declarada (C6). **Status: dicotomia fechada como
> referee — (P)+(A) CONDICIONAL a T1∧T2**; promovível no `INDICE` **só com a
> condicional explícita** (não como "dicotomia afirmada/fechada").

**(R3) "Q4: hypothesis about M" confirma o Lema (iv)?** Confirma o **status**
(hipótese sobre `M`), **não** a consequência meta que deduzimos (instanciação
da incompletude L21–22) — esta permanece **(P)** nossa. Não escrever "autor
confirmou a instância de incompletude".

**(R4) Coerência com F1 (29/11).** A verificação F1 reclassificou o item (5)
como **passo VÁLIDO (i) com ressalvas (C) r1–r3** (via `i₀ ∈ Log(M′)` —
autor 12/10 — + `(7)` + `M*` é `L_PV`-structure). A resposta atual é
**compatível**: ele dá a característica de [7] por trás de `M*`, não contradiz
a cadeia do `i₀`. **r1 (identidade de prefixo em modelos não-padrões) segue
aberta**; r2/r3 ganham apoio indireto (as leituras (i)–(iii) são as impressas).
O parágrafo de *confirmação* do rascunho ("Could you confirm this reading?")
**nunca foi enviado** (o rascunho `CARTA_FOLLOWUP_Q2Q4_RASCUNHO.md` ficou em
rascunho) — logo, **a confirmação explícita da cadeia do `i₀` segue não
pedida**; decidir se um e-mail de encerramento a pede (§6).

**(R5) "Ele respondeu Q2–Q4" — o que NÃO respondeu.** (1) **Q1 da carta =
semântica de `τ_N` (q total?) — segue aberta** (importa: `M.2` `C_{N_s}≡⊥`
continua **condicional** a `q` total — `M_canto_adversarial.md`, dossiê de
auditoria §M). (2) A dicotomia do corpo + o chifre `P≠NP` ("is it meant to be
accepted?"). (3) "Am I missing an argument?" (medida velha abaixo de `m`).
(4) A confirmação do `i₀` (R4). Nenhum desses foi respondido **nem prometido**
— não declarar "resposta completa de Q1–Q4".

**(R6) Parafrases internas nunca enviadas.** `CARTA_FINAL_RECEBIDA.md`
L54–56 rotulava Q2–Q4 como "range de `τ_N` / divergência hip / container H3".
A carta enviada (fonte de verdade) tem Q1 = `τ_N`, Q2 = constantes,
Q3 = `(8)`/(i)–(iii)/[7], Q4 = Condition 1 (o próprio rascunho L18–23 já
alertava para isso). **"Range de `τ_N`" = Q1 (segunda em aberto); "divergência
hip" e "container H3" nunca saíram do repositório** — são questões internas
**(C)**, não pendências de Krajíček. Corrigido em `CARTA_FINAL_RECEBIDA.md`.

---

## 5. Mapa de impacto (propagação executada em 01/12/2026)

| Fronte | Efeito | Status |
|---|---|---|
| Convenção de código (Lema (iv)) | constantes confirmadas pelo autor | **(A✔)** — `C2_ddres_k.md` |
| `(8)` × Problema 2.1 | (8) não é condição; exibida e nunca invocada | **(A)** (autor) + verificação (v4/v5) |
| Leituras (i)–(iii) | as impressas; (ii)+(iii) vêm de [7, Thm 9.4.2] | **(A)** |
| Característica de [7] no item (5) | não-cofinalidade de `n^c` (c padrão) em `Log(M*)` | **(A)** |
| Condition 1 | hipótese sobre `M` | **(A✔)** — `N3` §4 (calibração Q4), `L1` §2 |
| F1 item (5) | compatível; r1 abre; r2/r3 apoiados | **(P) mantido** — `F1_REVISAO_2026-11-29.md` |
| Dicotomia convenção-forte (L.1′ §2) | leituras (A) ganhas; passo de transferência **decomposto em T1/T2 e endereçado** (rodada 4) | **referee final CONCLUÍDO 03/12/2026 (C1–C6; (P)+(A) condicional a T1∧T2)** |
| `M.2` / `N2` / `C2` | **sem mudança**: dependem de Q1 (`τ_N`) / C2.2 | **abertos como antes** |
| Epistolário | Q2/Q3/Q4 **fechados**; rascunho de follow-up **obsoleto** em Q2–Q4 | `INDICE` DD8 |

## 6. Estado epistolar

- **Fechados:** Q2 (constantes), Q3 (três sub-pontos), Q4 (Condition 1).
- **Abertos junto ao autor (não endereçados):** Q1 (`τ_N`); dicotomia do
  corpo + chifre `P≠NP`; "missing argument" (medida velha); confirmação da
  cadeia do `i₀`.
- **Rascunho `CARTA_FOLLOWUP_Q2Q4_RASCUNHO.md`:** a parte Q2–Q4 está
  **obsoleta** (respondida pelo próprio e-mail original).
- **Decisão tomada (humana) em 01/12/2026:** enviar **apenas um e-mail de
  agradecimento** (sem novas perguntas) — texto pronto em
  **`CARTA_AGRADENCIMENTO_ENCERRAMENTO.md`** (referee dispensado: zero
  afirmações novas); **não enviado automaticamente**. As 4 perguntas acima
  ficam fora do epistolário (Q1/`τ_N` permanece como questão interna **(C)**).
