# FOLLOW-UP Q2–Q4 PARA KRAJÍČEK — RASCUNHO (NÃO ENVIADO)

> **🛑 OBSOLETO EM Q2–Q4 (01/12/2026):** o autor respondeu **espontaneamente
> em 30/11/2026** a Q2–Q4 do e-mail original — **não enviar este rascunho**.
> Registro da resposta: `CARTA_RESPOSTA_Q2Q4_RECEBIDA.md`. Se houver novo
> contato, **reusar apenas o parágrafo de confirmação de F1** (linhas abaixo —
> "Could you confirm this reading?") e reavaliar: (a) Q1 da carta (semântica
> de `τ_N`) segue **sem resposta**; (b) a confirmação explícita da cadeia do
> `i₀` **nunca foi pedida**. Qualquer frase nova exige referee.

> **Status:** **RASCUNHO — aguardando aprovação do autor do projeto.**
> NÃO enviado. Revisão referee: dispensada apenas se o corpo matemático for
> **literalmente** o das perguntas já enviadas em 11/10 (nada novo aqui);
> qualquer frase nova exige rodada.
>
> **Contexto (histórico):** carta original ENVIADA 11/10/2026 18:14
> (`CARTA_FINAL_ENVIO.md`); resposta parcial 12/10/2026 14:48 UTC
> (`CARTA_FINAL_RECEBIDA.md` — Q1 respondido: `i₀` = comprimento de elemento
> de `M'` ∈ `Log(M')`; autor: *"analisarei o resto quando tiver tempo"*).
> Janela de follow-up de 2–4 semanas **vencida** (6+ semanas em 28/11).
>
> **F1 (29/11/2026):** a verificação `F1_REVISAO_2026-11-29.md` reclassificou a lacuna
para **passo válido** — o parágrafo de confirmação (EN/PT) foi acrescentado acima; se o
autor confirmar, a errata perde o ponto principal e `DD3` é atualizado para **retirado**.

**Numeração:** este rascunho reusa **Q2/Q3/Q4 exatamente como recebidas
> na carta de 11/10** (o que ele tem na caixa de entrada). ⚠️ Nota de
> consistência: os docs internos (`PLANO`, `ONDE_ESTAMOS`) parafraseiam
> Q2–Q4 como "range de τ_N / divergência hip / container H3" — se qualquer
> dessas parafrases representar uma pergunta **diferente** da carta, ela
> NÃO deve entrar aqui sem reenviar a formulação original primeiro.
>
> **Canal:** `jan.krajicek@protonmail.com` (cc opcional
> `krajicek@karlin.mff.cuni.cz`) — mesmos endereços de 11/10.

---

## The e-mail (EN — pronto para copiar e colar)

**Subject:** *Follow-up: three remaining questions on arXiv:2506.20221
(Theorem 4 in v4 / Theorem 3 in v5)*

Dear Dr. Krajíček,

Thank you again for your reply of 12 October clarifying that i_0 is the
length of some element of M′ and therefore lies in Log(M′). We have adopted
that reading and updated our notes accordingly.

In fact, together with (7) and the observation that M* is an
`L_PV`-structure (so every element of Log(M*) is an element of M*),
this appears to **close item (5) of the proof for us**: the step
"But by (7) i_o is also already in M*" goes through via
i_0 ∈ Log(M′) = Log(M*) ⊆ M*. An earlier "gap" we reported was,
on reflection, only an expository compression. Could you confirm
this reading? If so, we will withdraw that part of our note entirely.

You mentioned that you would analyze the rest of our email when you had more
time. Since then, we have only re-checked our own side: the sentence at
item (5) of the proof ("But by (7) i_o is also already in M\*") is present
in both the arXiv v4 and the v5/LMCS HTML — with the theorem renumbered
4 → 3 — so nothing on our end has changed. To make a reply as short as
possible, here are the three questions that remain, in the order of our
original email; an answer to **any one** of them already helps us delimit
our analysis:

**Q2 (code convention).** Do the bits of σ enter the formulas as
**constants**? (We read the paper this way; this reading is what supports
our Lemma (iv) of the appendix.)

**Q3 (item (5) and Problem 2.1).** Was (8) required in M′? And what are the
intended readings of items (i)–(iii) of Problem 2.1? If you had a specific
feature of [7, Thm 9.4.2] in mind when writing item (5), which one?

**Q4 (Condition 1).** Is "σ has no proof in M in any pps" intended as a
hypothesis **on** the model, or as something to be **derived**?

If it would be easier, I can send a half-page appendix with the exact
locations (our consolidated notes are public at
https://github.com/ebiossanto/IA-research-Godel-e-Krajicek). There is no
deadline on our side at all — even a one-line answer to a single question
is genuinely helpful.

With best regards and respect for your work,

Euzebio Soares dos Santos
Independent researcher (no institutional affiliation)
euambiente@gmail.com · https://github.com/ebiossanto

---

## Tradução de referência (PT — NÃO enviar; só para conferência)

> Prezado Dr. Krajíček,
>
> Agradeço novamente sua resposta de 12 de outubro esclarecendo que i_0 é o
> comprimento de algum elemento de M′ e, portanto, pertence a Log(M′).
> Adotamos essa leitura e atualizamos nossas notas.
>
> Na verdade, somado a (7) e à observação de que M* é estrutura
> `L_PV` (todo elemento de Log(M*) é elemento de M*), isso parece
> **fechar o item (5) da prova para nós**: o passo "But by (7) i_o is
> also already in M*" vale via i_0 ∈ Log(M′) = Log(M*) ⊆ M*.
> Uma "lacuna" anterior que reportamos era, em reflexão, apenas
> compressão expositiva. Pode confirmar essa leitura? Se sim,
> retiraremos essa parte da nota por completo.
>
> Você mencionou que analisaria o resto do nosso e-mail quando tivesse mais
> tempo. Desde então, apenas reverificamos do nosso lado: a frase no item (5)
> da prova ("But by (7) i_o is also already in M\*") está presente tanto no
> v4 do arXiv quanto no HTML do v5/LMCS — com o teorema renumerado 4 → 3 —
> de modo que nada mudou do nosso lado. Para que a resposta seja o mais
> curta possível, eis as três perguntas restantes, na ordem do nosso e-mail
> original; a resposta a **qualquer uma** delas já nos ajuda a delimitar
> nossa análise:
>
> **Q2 (convenção de código).** Os bits de σ entram nas fórmulas como
> **constantes**? (Lemos o artigo dessa forma; é essa leitura que sustenta
> nosso Lema (iv) do apêndice.)
>
> **Q3 (item (5) e Problema 2.1).** (8) era exigido em M′? E qual a leitura
> pretendida dos itens (i)–(iii) do Problema 2.1? Se você tinha em mente
> alguma característica específica de [7, Thm 9.4.2] ao escrever o item (5),
> qual?
>
> **Q4 (Condição 1).** "σ não tem prova em M em nenhum pps" é pretendida
> como hipótese **sobre** o modelo, ou como algo a ser **derivado**?
>
> Se for mais fácil, posso enviar um apêndice de meia página com as
> localizações exatas (nossas notas consolidadas são públicas em [repo]).
> Não há prazo do nosso lado — mesmo uma resposta de uma linha a uma única
> pergunta é genuinamente útil.
>
> Com melhores cumprimentos e respeito pelo seu trabalho,
>
> Euzebio Soares dos Santos

---

## Checklist do envio (humanos)

- [ ] **Decidir o canal:** só `jan.krajicek@protonmail.com` (recomendado —
      é o endereço "all other matters"), ou cc institucional também;
- [ ] **Conferir a numeração** Q2–Q4 contra o arquivo enviado de 11/10
      (`CARTA_FINAL_ENVIO.md`, seção "Four questions") — este rascunho já
      usa essa numeração; se as parafrases internas (τ_N range etc.)
      forem uma pergunta diferente, decidir se entram como Q5 ou ficam de fora;
- [ ] **NÃO anexar** o pacote de auditoria (`auditoria_externa_ddres_GN_*`) —
      é para o especialista independente; oferecer só o apêndice/relatório;
- [ ] Revisar o tom: sem cobrança de prazo, sem "it has been 6 weeks";
- [ ] Guardar o protocolo (data/hora) em `EVOLUCAO_PROJETO.md` + `INDICE.md`
      (DD8) ao enviar;
- [ ] Ao receber: propagar a resposta para `C2_ddres_k.md` (Q2 condiciona
      C2) e `N2_residuals_RA_RB.md` (escopo N) antes de qualquer outro commit.

---

## Por que este formato (notas táticas)

1. **Abertura com gratidão + estado do nosso lado** (v4/v5 re-verificado)
   → mostra progresso sem reclamar da demora;
2. **"Any one of them"** → barreira de resposta mínima: uma linha basta;
3. **Sem prazo, sem "segue pendente"** → alinhado com a recomendação do
   próprio registro ("curto e não pressionante; nada intrusivo");
4. **Sem anexo pesado** → ele já tem o e-mail de outubro; o apêndice fica
   *oferecido*, não imposto;
5. **Zero claims novas** → o corpo é literalmente Q2–Q4 já enviados (por
   isso a dispensa de referee é condicionada a isso no cabeçalho).
