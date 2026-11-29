# ERRATA — correções aos resultados originais (Eixo 1, setembro/2026)

> **Status:** este arquivo é o **ponto único de entrada** para qualquer
> leitor que encontre, na história do projeto, uma afirmação das abaixo.
> Todas foram **retraídas/rejeitadas** por auditoria interna em
> **22/09/2026** (Fase 2) e confirmadas por auditorias externas de
> **11/10, 12/10 e 28/11/2026**. **Não usar como resultado.**
>
> **Estado atual do README (20/11/2026) já reflete todas as correções**
> (commit de downgrade: `b26aedb`, 21/09/2026; reescrita: `2b67578`,
> 11/10/2026). Este ERRATA consolida o que antes vivia espalhado em
> banners (`02_teoremas_principais.md` §topo), na tabela DESCARTADOS do
> `INDICE.md` e nos documentos de histórico.

---

## 1. Afirmações RETRAÍDAS

| # | Afirmação (como apareceu) | Por que é falsa/inválida | Quando |
|---|---|---|---|
| **D1** | "Barreira de interpretabilidade" (Teorema 1): sistema forte não é completo **e** polinomial | Enumeração exponencial ≠ tempo polinomial; Krajíček (2023) já faz a construção | retraído 22/09/2026 |
| **D2** | Tabela de bounds `2^{2^{|T_α|n}}` | Especulativa, sem derivação; sem teorema de transferência | 22/09/2026 |
| **D3** | Cortes ordinais `C(α)` | Não sabemos se a hierarquia é suficiente | 22/09/2026 |
| **D4** | **Teorema 4: `s_P ≥ 2^{c\|T_α\|n}`** (escala exponencial) | **REJEITADO:** contagem/busca exaustiva ≠ lower bound; `independência ≠ dureza`; `\|T_α\|` **ambíguo**; troca `n` vs `2^n`; decidir `Con_T(N)` finito ≠ prova de consistência — **falta o teorema quantitativo de transferência** | 22/09/2026 (reforçado por auditorias 11/10 e 28/11) |
| **D5** | Teorema 5: cortes estritos `C(α)` | **NÃO PROVADO:** falta a ponte teorias↔sistemas | 22/09/2026 |
| **D6** | Teorema 6(a)(b)(c): **gerador universal `T_*`** ("toda tautologia difícil reduz à máxima") | **NÃO PROVADO:** `T_* = ⋃{teorias r.e. consistentes}` **não é consistente nem r.e.** (união de `PA+φ` e `PA+¬φ`); incompletude não se aplica sem hipóteses; redução não definida | 22/09/2026 |
| **D7** | Observação `b(n)` genérico | **JÁ EXISTE** — Krajíček (2023), rodapé 3, Seção 3 | 22/09/2026 |
| **D8** | "g_T hard para sistemas que interpretam T" | **NÃO AFIRMADO** por Krajíček; hardness universal é problema aberto | 22/09/2026 |

## 2. Afirmações DESATUALIZADAS que apareceram no README de 20/09/2026

| Afirmação (commit `84638da`) | Estado atual |
|---|---|
| "Paper 1 (Barreira) \| **Completo**" | Nota exploratória; Teorema 1 retraído (D1) |
| "Paper 2 (Hierarquia) \| **Completo**" | Notas exploratórias; T5/T6 retraídos (D5/D6) |
| "Tightness (limite ótimo) \| **80% provado**" | **ABERTO** (corrigido em `b26aedb`, 21/09/2026) |
| "Escala exponencial `2^{c\|T_α\|n}` como resultado" | **RETRAÍDA** (D4) |
| "Formalização Lean: esqueleto funcional" | Frase **não localizada** em nenhum commit; hoje: `DDP.lean` compila com **2 `sorry`s permanentes documentados** e escopo declarado no README |

## 3. O que SUBSTITUI as afirmações retraídas

- **Programa de pesquisa** com taxonomia **(A)/(P)/(C)** e *referee
  hostile* interno por entrega (`INDICE.md`, `CONTRIBUICOES_DO_PROJETO.md`);
- **Eixo 2 (campanha DD_P)** sobre Krajíček arXiv:2506.20221 — linha atual
  (`krajicek_ddp/`), com lacuna F1 verificada contra a fonte primária;
- **Ponte L2→L3 declarada ABERTA** (`RELATORIO_CONSOLIDADO.md` §9.1) —
  nenhuma independência é convertida em lower bound sem teorema de
  transferência explícito (regra permanente do projeto).

## 4. Referência

- Detalhes: `INDICE.md` §DESCARTADOS (D1–D8) · `02_teoremas_principais.md`
  (banner no topo) · `EVOLUCAO_PROJETO.md` Fase 2 (22/09/2026) ·
  `CRITICA_EXTERNA_2026-10-11.md`, `_2026-10-12.md`, `_2026-11-28.md`
  (verificações ponto-a-ponto) · histórico git: `84638da` → `b26aedb` →
  `2b67578`.

*Documento vivo — adicionar aqui qualquer nova correção, nunca apagar as
existentes.*
