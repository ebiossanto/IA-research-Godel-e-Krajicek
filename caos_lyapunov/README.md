# caos_lyapunov — extração da linha irmã de sistemas dinâmicos (3 repos)

**Proveniência:** análise de **3 repositórios públicos do próprio autor**
(clone + auditoria em **28/11/2026**; credenciais varridas = **limpo**, sem
tokens/segredos; builds e testes executados por esta extração):

| Repo (github.com/ebiossanto/) | HEAD (28/11) | Papel | Estado verificado |
|---|---|---|---|
| `IA-Research-Indecidibilidade-Caos` | `bbc43c7` (15/10/2026) | Eixo A — indecidibilidade de bacias | ✅ `lake build` **7 jobs OK** · `pytest` **26/26 OK** |
| `IA-Research-Orbitas-Complexidade-Provas` | `a93a109` (15/10/2026) | Eixo B — provas de ausência de órbitas | ❌ **stub**: 3 arquivos, `Ponte.lean` **corrompido** (não migra) |
| `IA-Research-Lyapunov-Aritmetica-Limitada` | `d5bcb00` (15/10/2026) | Eixo A′ — Lyapunov × aritmética limitada | ⚠️ build padrão OK (6 jobs), **mas `S2.lean` e `Complementar.lean` NÃO compilam** (fora do `lakefile`) |

Linha irmã do workspace **IA-RESEARCH** (mesmo autor, mesmo método
ten-proofs e mesma árvore `formal-certification/` de `motor_fractal_rea/`).
**O INDICE não referenciava nada destes 3 repos** (lacuna fechada nesta
extração).

## Conteúdo migrado (documental + dado bruto; código vive no repo-fonte)

| Arquivo | O que é |
|---|---|
| `RESULTADOS_caos.md` | **Núcleo do Eixo A:** H1 (proxy de Kolmogorov) **REFUTADA** — fronteira de `z²+c` comprime **0,140 bits/símbolo** vs **3,766** do aleatório → consistente com **Braverman–Yampolsky** (Julia computável); **E5: redução halting → bacia (Moore 1990) 7/7 concordância** → predicado indecidível para mapas construídos; E1 dimensão box-counting Basílica **2,011**; E3 Markov fronteira 0,987; **liitura honesta:** o proxy mede *entropia da dinâmica*, não complexidade computacional do conjunto |
| `MATH_CODE_MAP_caos.md` | **Padrão de rastreabilidade a copiar:** cada definição/lema/teorema/axioma (D/L/T/A) → função Python → teste → resultado, com nota de honestidade ("axiomas NÃO verificados pelo kernel"). Candidato a modelo para o catálogo `FERRAMENTAS.md` |
| `RELATORIO_TEN_PROOFS_lyapunov.md` | Relatório do Eixo A′ (níveis 0–4): **F2/F2b/C1/M1 provados no kernel** (ranking ⇒ sem ciclos; correção do verificador; cota 2ⁿ de monômios); razão buscar/verificar ≈ 4×; correlações Lyapunov→DRAT; **§S²₂ e §ECCR = REJEITADOS nesta extração** (ver flags) |
| `e5_ponte_H1.json` (sha `96D1296FEB0A4E08…`) | 12 pontos: `corr(grau, prova)=−0,20` · `corr(cláusulas, prova)=0,993` · rampa linear ≈263·N (campo `expoente` = **mislabeled**) |
| `e_compilador_lyapunov_drat.json` (sha `FD78979B10F3BAB2…`) | **180 linhas = 30 instâncias CNF únicas × 6 (3 graus × 2 métodos)**: `corr(cláusulas, DRAT)=0,961` · `corr(grau, DRAT)=0,00` — **mas ver referee: `drat_linhas` não depende do certificado** (medido pelo glucose sobre o CNF) |

**Fora da extração (referenciar por URL/SHA):** código completo
(`experiments/*.py`, `formal/`), 26 testes, cadeia Ten-Proofs
(`formal-certification/`, idêntica byte-a-byte à de `motor_fractal_rea/` —
`certifier_core.py` sha `dd7a2e14…`), resultados E1–E4, `Ponte.lean`
(corrompido — evidência documentada no referee).

## Classificação (A)/(P)/(C)

- **(A):** Moore 1990 (indecidibilidade em dinâmica), Turing 1936,
  Braverman–Yampolsky 2009 — **não reivindicar como nosso**; a E5 é a
  *reprodução computacional* (7/7) de (A);
- **(P) da vertente irmã:** teoremas F2/F2b/C1/M1 + T1–T3 do
  `ChaosBasins` (transferência de indecidibilidade por redução many-one,
  **provados no kernel — lema reaproveitável** na linha Gödel) + a lição
  do proxy cego;
- **(P) nosso, nesta extração:** referee que **refuta a leitura da
  correlação Eixo D** (§flags) e mostra que `corr(grau)=0,00` é
  **estrutural** (o certificado não entra na medição);
- **(C):** família Tseitin de órbitas periódicas como **benchmark
  UNSAT/DRAT** paralelo ao `php` (requer reimplementação — glucose de
  caminho fixo `C:\Lab\...`); cross-check `corr(cláusulas,DRAT)` como
  contexto do doc 34 (**após** o caveat do referee).

## Flags de integridade (registradas na análise de 28/11 — ver `referee_integracao_caos_lyapunov.md`)

1. **`S2.lean` NÃO compila** (import `LyapunovCert.Verifier` ≠ arquivo
   `Verificador.lean`) e **`Complementar.lean` NÃO compila** (5+ erros);
   o `lakefile` **exclui ambos do build** → `lake build` verde é
   **enganoso**; o `RELATORIO` afirma "S2 compila (7 jobs)" = **falso**;
2. **Axioma `S12_collection` trivialmente provável como escrito** (falta
   `∀x≤m` no antecedente) → a claim "**H1 teorema em S²₂**" **não tem
   conteúdo** (axiomatizar o óbvio não prova H1) → **REJEITADO**;
3. **Escopo contaminado:** teoremas sobre resiliência de redes
   (`R*<1`, ECCR) dentro do módulo de lógica — **fora do eixo, não migrado**;
4. **Correlação Eixo D com medição estruturalmente cega:** o
   `drat_linhas` gravado vem de `medir_prova_drat(cnf, N)` (glucose sobre
   o CNF, **independente de grau/método**); a prova que o "compilador"
   gera a partir do certificado (`_gerar_prova_*`) é calculada e
   **descartada** → `corr(grau)=0,00` é **por construção**, não achado
   empírico; 180 pontos = **30 únicos × 6 duplicatas**;
5. **e5 (12 pts): grau confundido com família** (`descendente_g1`→grau1,
   `votacao`→grau2) → `corr=−0,20` não interpretable como efeito de grau;
   campo `expoente_prova_vs_N: 1116,83` = rampa, **não expoente**;
6. **Eixo B (`Órbitas`) é stub quebrado:** `Ponte.lean` com **65 `\n`
   literais** (1 linha real), keyword `teorema` inexistente, H2/H3
   "provados" por `trivial` citando correlação empírica, import de
   módulo inexistente — README promete estrutura inexistente;
7. **Caminho fixo de glucose** (`C:\Lab\solvers\...`) — não portátil;
   reimplementar com `GODEL_GLUCOSE_EXE`/CaDiCaL antes de usar.

## Impacto no projeto (por que migrou)

1. **Cross-check do doc 34** (`minref` plano vs `drat` crescente): a
   leitura "instância domina tamanho de prova" ganha **apoio externo
   fraco** (`corr(cláusulas)=0,96` em 30 instâncias) — **com o caveat do
   referee item 4**: NÃO citar `corr(grau)=0,00` como evidência;
2. **Família Tseitin de órbitas** (com divisores próprios p/ período
   exato) = candidata **(C)** a nova família de benchmark no pipeline
   `minref`/`dd-cert` (paralela ao `php`);
3. **Lema `indecidivel_por_reducao_turing`** (ChaosBasins T1): formal
   e provado — reaproveitável/citável na linha Gödel (`07_pontos_fixos`);
4. **Padrão `MATH_CODE_MAP`** → candidato a estruturar o
   `FERRAMENTAS.md` (matemática↔código↔teste por ferramenta);
5. **Armadilha do proxy cego** → caveat registrado para **D4′**
   (nossos boxdim/saltos medem estrutura, não "complexidade
   computacional" — mesma armadilha que refutou H1 aqui).

## Relatório referee

`referee_integracao_caos_lyapunov.md` — rodada r1 (28/11/2026): ataca a
própria extração (itens 1–7 acima + achados novos). Nada aqui é claim
sem resposta do referee.
