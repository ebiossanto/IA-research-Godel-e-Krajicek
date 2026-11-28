# Referee Hostile — integração `caos_lyapunov/` (3 repos da linha irmã)

**Rodada:** r1 (28/11/2026) · **Alvo:** extração `caos_lyapunov/`
(README + 5 artefatos migrados) · **Postura:** atacar a extração, o que
ela afirma dos repos-fonte e o que ela propõe usar no projeto. Nada
promovido no `INDICE.md` sem resposta.

## A. Achados sobre os REPOS-FONTE (já documentados nas flags do README)

### A1 (GRAVE) — `lake build` verde do Eixo A′ é enganoso

`lakefile.lean` declara `roots := [Raiz, Basic, Lemas, Verificador]`.
`Raiz.lean` importa só esses. **`S2.lean` e `Complementar.lean` nunca
entram no build.** Verificação desta rodada:

- `lake env lean LyapunovCert/S2.lean` → **erro**: `object file
  LyapunovCert/Verifier.olean does not exist` (import `Verifier` ≠
  arquivo `Verificador.lean`);
- `lake env lean LyapunovCert/Complementar.lean` → **5+ erros**
  (type mismatch `Fin (k+1)` vs `Fin (k+1+1)`, `unknown tactic`,
  unsolved goals);
- `lake build` padrão → **6 jobs OK** (nunca toca os dois).

**O `RELATORIO_INTEGRACAO_TEN_PROOFS.md` afirma "S2 … compilando com
sucesso (7 jobs)" = FALSO no estado do repo (`d5bcb00`).**
**Resposta:** aceito como fato verificado; a extração **não migrou** o
RELATORIO como autoridade — migrou como artefato com esta flag; a claim
de compilação fica **REJEITADA** até o autor corrigir o import e incluir
os módulos no `lakefile`.

### A2 (GRAVE) — "H1 como teorema em S²₂" não tem conteúdo

`S2.lean` declara
`(∃x≤m, ∃y, A x y) → ∃z, ∃x≤z, ∃y≤z, A x y`.
Como escrito, o antecedente só produz **um** par `(x,y)`; basta
`z = x+y` (ou `max`) — **prova trivial em `Nat`**, não precisa de
collection. O esquema Σ2-collection de verdade é `∀x≤m ∃y A → ∃z ∀x≤m
∃y≤z A` (**universal faltando**). Além disso: **nenhum teorema** no
arquivo conecta o axioma a H1 (só comentários em prosa) e o próprio
arquivo não compila (A1).
**Resposta:** **REJEITADO** — a extração classificou como flag e não
migrou a claim; nenhum texto do projeto pode citar "H1 teorema em S²₂".

### A3 (GRAVE) — `corr(grau, DRAT) = 0,00` é estrutural, não empírico

Leitura do código (`proof_compiler.py`, função
`compilador_lyapunov_drat`): o CNF vem de `codificar_orbita(r, N)`
(**sem grau, sem método**); a medição final é
`drat_linhas = medir_prova_drat(cnf, N).drat_linhas` — **glucose sobre
o CNF**. A prova que o "compilador" gera do certificado
(`_gerar_prova_ranking_otimizado` / `_margem`) é atribuída a
`drat_linhas`… e **substituída** pela medição da glucose; só serve como
flag `sucesso`. Confirmado nos dados:

- **180 linhas = 30 instâncias CNF únicas × 6** (3 graus × 2 métodos);
- dentro de cada instância, `drat_linhas` **constante** (30/30);
- `corr(grau, drat)` = 0,0 **exato** — impossível ser outra coisa.

**Consequência:** a frase do relatório "o grau do certificado não
correlaciona com tamanho de prova" **não foi testada** por este
experimento — o certificado jamais entra na medição. (A intuição pode
até ser correta, mas **esta evidência não a sustenta**.)
**Resposta:** aceito; a extração registra o caveat **item 4** e
**proíbe** citar `corr(grau)=0,00` como evidência; o único número
usável é `corr(cláusulas, DRAT)=0,96` **sobre 30 instâncias** (n=30, não
n=180), com caveat de dependência (6 tamanhos de CNF distintos, 1:1 com
`(n,N)` → a correlação é essencialmente `drat ~ tamanho da instância`).

### A4 — e5 (12 pontos): grau confundido com família + campo mislabeled

`descendente_g1` → grau 1 (9 pts) · `votacao` → grau 2 (3 pts): **grau
≡ família** — `corr=−0,20` não separa efeito de grau de efeito de
família. Campo `expoente_prova_vs_N: 1116,83` (e `683,0`) são **rampas
lineares** (≈263·N), não expoentes; a própria `leitura` do JSON fala em
"expoente ≈ 1" — unidade internamente inconsistente.
**Resposta:** aceito; migrado como **dado bruto**, não como claim;
rampa linear registrada como o fato correto (crescimento linear em N
**por família** — consistente com (A) sobre expansão da órbita).

### A5 — Eixo B (`Órbitas`) é stub; `Ponte.lean` não é código

65 sequências `\n` **literais** (o arquivo tem 5 quebras reais);
keyword `teorema` (inexistente em Lean); `h2`/`h3` provados por
`trivial` com comentários citando correlações empíricas (uma corr não é
proposição provável por `trivial`); importa `LyapunovCert.*` que **não
existe no repo**; `def tamanho_prova_drat := N*n*8` = fit empírica
codificada como definição; README promete `docs/`, `experiments/`,
`tests/`, `traceability/` — **nenhum existe**.
**Resposta:** aceito; **nada migrado** deste repo; apenas o veredito
documentado. Status: **stale/quebrado — não é fonte de nada**.

### A6 — glucose em caminho fixo

`codificacao_sat.py` → `C:\Lab\solvers\glucose\glucose_release.exe`
(sem fallback real além de `GODEL_GLUCOSE_EXE`). Não portátil.
**Resposta:** aceito; qualquer uso futuro no pipeline `minref` exige
reimplementação com o solver do projeto (CaDiCaL/Z3 já usados em
`28_PONTE_*`).

## B. Achados sobre a EXTRAÇÃO (ataque ao meu próprio trabalho)

### B1 — Cópia seletiva poderia distorcer o repo-fonte

Copiei `RELATORIO_TEN_PROOFS_lyapunov.md` **com** seus §S²₂/ECCR
contaminados dentro. Risco: leitor futuro citar o arquivo daqui como se
fosse endossado.
**Resposta:** aceito com condição: o `README.md` da pasta marca
explicitamente "**§S²₂ e §ECCR = REJEITADOS**" (flags 2–3) e o referee
está indexado ao lado; o arquivo é **fidelidade ao original**, não
endosso. Condição mantida: qualquer citação interna ao RELATORIO deve
passar pelas flags.

### B2 — Chamar `corr(cláusulas)=0,96` de "cross-check do doc 34" é forte demais

O doc 34 compara **minref vs DRAT** no `php`; aqui é
**cláusulas vs DRAT** num CNF de órbitas (n=30, 6 tamanhos). São
proposições diferentes: "tamanho da instância domina tamanho da prova"
é **quase tautológico** para resolução sobre instâncias da mesma
família (mais cláusulas ⇒ mais linhas disponíveis).
**Resposta:** aceito com condição de redação: no `INDICE.md` o item
aparece como **contexto (A)-nc**, com "n=30, 6 tamanhos, relação quase
tautológica" **na própria linha** — não como evidência que "apoia" o
doc 34. O apoio real do doc 34 segue sendo os nossos próprios dados.

### B3 — Padrão `MATH_CODE_MAP` pode já ter equivalente interno

Antes de propor adotá-lo no `FERRAMENTAS.md`, verificar se
`gk_claims_lint.py` R5/R9 + a tabela `FERRAMENTAS.md` já cobrem o
matemática↔código↔teste (senão é duplicata cosmética).
**Resposta:** aceito — **ação registrada**: revisão de sobreposição
**antes** de qualquer mudança no `FERRAMENTAS.md`; por ora o MATH_CODE_MAP
é apenas **referência de leitura**, sem mudança no projeto.

### B4 — Família Tseitin como benchmark: dependências não auditadas

Só li o cabeçalho de `codificacao_sat.py` (Tseitin + divisores). Não
testei a codificação (glucose ausente aqui), não verifiquei se
"divisores próprios" exclui sub-períodos corretamente (a armadilha
clássica: período N satisfatível por órbita de período divisor d|N).
**Resposta:** aceito — classificada como **(C) condicionada**: antes de
virar benchmark, exigir (i) reimplementação sem glucose de caminho
fixo, (ii) teste de fronteira `N` primo vs composto, (iii) validação
brute-force para `n≤4` (mesmo protocolo M2 deles, 6/6).

### B5 — Segurança: varredura de credenciais foi rasa?

Varredura feita por padrão (`ghp_`, `github_pat_`, `sk-`, `AKIA`,
chaves PEM) nos 3 clones + árvore `formal-certification/`. Não varri
histórico git (clones `--depth 1`) nem `.github/`.
**Resposta:** aceito com registro: **histórico NÃO auditado**
(`--depth 1`); se algum dia os repos forem usados como fonte primária
de citacão, clonar completo e revarrer. Diferente de
`motor_fractal_rea/` (PAT real encontrado e removido), **aqui nada foi
encontrado noWorking tree**.

## C. Veredito do referee (r1)

| Item | Status |
|---|---|
| Migração documental (RESULTADOS, MATH_CODE_MAP, RELATÓRIO, 2 JSONs) | **APROVADA** com as condições B1/B2 |
| Claims dos repos-fonte (corr grau, S²₂, "S2 compila") | **REJEITADAS** — flags 1–4 obrigatórias |
| Uso futuro: benchmark Tseitin | **(C) condicionada** (B4) |
| Mudanças em `FERRAMENTAS.md`/`INDICE` | só após B2 (redação) e B3 (sobreposição) |
| Eixo B (`Órbitas`) | **descartado como fonte** (A5) |

**Nenhuma claim de complexidade de provas dos repos é promovida como
evidência do projeto** — só contexto (A)-nc com caveat, e os lemas
`(P)` deles claramente rotulados como da vertente irmã.

## D. Pendências

1. Corrigir no repo-fonte (sugestão ao autor): import `Verifier`→
   `Verificador`; incluir `S2`/`Complementar` no `lakefile`; universal
   `∀x≤m` no axioma; ou **remover** as claims §S²₂/§ECCR do RELATÓRIO;
2. Se o autor corrigir o `proof_compiler.py` para medir a prova **do
   certificado** (não a da glucose), reavaliar `corr(grau)` — aí sim
   seria evidência nova p/ nosso doc 34;
3. Próxima rodada só se houver mudança nos repos-fonte ou uso efetivo
   de algum artefato (ex.: benchmark Tseitin).
