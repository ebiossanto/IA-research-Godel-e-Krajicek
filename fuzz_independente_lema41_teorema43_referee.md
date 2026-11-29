# Referee Hostile — `fuzz_independente_lema41_teorema43.py` (r1)

**Rodada:** r1 (29/11/2026) · **Alvo:** script `fuzz_independente_lema41_teorema43.py`
+ saída `fuzz_independente_lema41_teorema43_results.json` (run completo
26.300 provas) · **Postura:** atacar o fuzz antes de promovê-lo como
evidência do Teorema 4.3. Nada promovido sem resposta.

## A. Achados sobre o PRÓPRIO script (auto-crítica, antes do run final)

### A1 (GRAVE, corrigido) — `_taut_mask` com máscara fixa de 32 bits
A versão inicial usava `0x55555555`, que só cobre variáveis **≤15** — para
instancias maiores, cláusulas tautológicas com var>15 passariam
despercebidas e corromperiam o fecho. **No run atual inócuo** (instâncias
têm ≤9 vars), mas latente.
**Resposta:** CORRIGIDO — máscara agora é gerada até `2*maxvar`
(`((1 << (2*maxvar+2)) - 1) // 3`), com comentário apontando a correção.

### A2 (GRAVE, corrigido) — hash do envelope frágil (CRLF)
O `write_text` do Windows gravava CRLF; o sha256 do arquivo não batia com
o re-serializado LF (verificado: `DIFFER` no LF, `MATCH` no CRLF) — convenção
não documentada e não reprodutível em outra plataforma.
**Resposta:** CORRIGIDO — gravação `write_bytes` UTF-8/**LF explícitos**;
sha256 = hash do JSON **antes** de inserir o campo `sha256` (sem
auto-referência), com receita de verificação comentada no próprio script.

### A3 — determinismo
**Testado:** duas execuções com `--seed 20261128 --rounds 30,15,5` →
todas as rodadas **IDÊNTICAS** campo a campo (exceto `tempo_s`). ✅

### A4 — otimização de CPU não pode alterar semântica
Migrei o fecho de `frozenset` para **bitmask** e adicionei `budget=150` na
recusa de candidatos SAT (gargalo: fecho completo ~2k cláusulas).
**Risco:** (i) o bitmask é só uma representação — `v0` (validade original)
reconfere cada resolvente em representação canônica (`frozenset`) na
verificação; (ii) `budget=150` **rejeita** UNSAT cujo ⊥ apareça após
150 passos — mudança de DISTRIBUIÇÃO, não de correção (o fuzz só fica
menos exaustivo em provas longas). Registrado como limite (B3).

## B. Limites do fuzz (declarados, não escondidos)

### B1 — não prova o teorema
26.300 provas sem falha = evidência **(P) N2**, não demonstração. O
Teorema 4.3 continua prova escrita. ✅ já declarado no docstring.

### B2 — gerador ≠ distribuição real de provas
As provas vêm do meu gerador (saturação livre + replante com injeções).
Uma falha seria descoberta; **a ausência de falha cobre só o espaço
gerado**. Contra-exemplos com estruturas fora do gerador (ex.: enfraquecimento
encadeado em cascata, DAGs profundos) não são alcançados — mas a prova
escrita (§2.2) é por casos exaustivos, então o fuzz é **complemento**, não
base.

### B3 — provas são pequenas
`sub-prova máx = 18 linhas`, |π| da ordem de dezenas (o `budget=150` +
instâncias ≤9 vars limitam). A auditoria externa rodou provas maiores.
**Não cobre:** provas com centenas/milhares de linhas (escalabilidade do
custo é por argumento assintótico, não por medição aqui).

### B4 — i* único por construção
Todo teste tem lado insatisfatível **único** (planted) — o caso "múltiplos
lados insat" (onde o algoritmo devolve *um* dos válidos) não é exercitado;
a verificação `i* ∈ unsat` cobre só o singleton.

### B5 — `lados_de` vem do mesmo `var_lado` do gerador
A checagem de pureza usa o mapa de lados do gerador — se o **gerador**
etiquetasse lado errado, verificador e gerador errariam juntos. Mitigação:
a construção planted + blocos disjuntos por indexação seqüencial são
triviais de auditar; e `folha ∈ Λ_{i*}` é checado por igualdade de
cláusula contra `inst["cls"]`, não só por etiqueta.

## C. Resultados do run (29/11/2026, seed 20261128)

| Métrica | Valor | Leitura |
|---|---|---|
| **Provas / falhas** | **26.300 / 0** | invariantes (a),(b),(c),(e) + v0 em todas |
| `naive_falhou` | **773** (`reuse_terminal`) | **fix do passo (3) exercitado 773×** — reproduz o achado (i) da auditoria (~2%) |
| `copia_final` | 448 | cópias terminais presentes em 1,7% das provas |
| `custo/literais` | **máx 1,75 · médio ~1,2** | confirma (ii): **≤2,5 da auditoria**, muito abaixo de `O(\|π\|²)` |
| linhas mistas | 21.563/26.300 (82%) | enfraquecimento com literais cruzados amplamente coberto |
| `i* errado` | 0 | lado único insatisfatível sempre devolvido correto |
| sub-prova ≤\|π\| | 0 violações (máx 18 linhas) | dedup preserva o limite |
| determinismo | ✅ seed fixa reproduz | 2 runs idênticos |

## D. Veredito

| Item | Status |
|---|---|
| A1/A2 (defeitos do próprio fuzz) | **CORRIGIDOS antes do run final** |
| Run 26.300/0 com código corrigido | **EXECUTADO** (resultados pertencem ao código versionado) |
| Uso como evidência N2 do Teorema 4.3 | **APROVADO com as limitações B1–B5 declaradas** |
| Substituir a prova escrita / auditoria N4 | **NÃO** — complemento |

## E. Pendências

1. ~~**B2/B3:** se a auditoria externa (N4) ou o autor do repo rodarem
   variantes com provas maiores (|π| > 100) e enfraquecimento em cascata,
   incorporar ao gerador;~~ — **parcialmente endereçado**: a auditoria
   externa (29/11) rodou provas próprias maiores sem falha; nossos
   geradores seguem com |π| ≤ ~30 (B3 mantido);
2. **B4:** rodada futura com múltiplos lados insatisfatíveis;
3. ~~Se `C_disjuncao_viavel.md` mudar (ex.: custo declarado `O(|Π|)` após
   a arbitragem da auditoria), atualizar o docstring deste script.~~
   **E3 RESOLVIDO (29/11/2026):** a revisão pós-auditoria adotou
   `r(·)` (fix do passo 3 — equivalente ao `encanatar` deste fuzz) e a
   cota **`O(‖Π‖+‖Λ‖)` ≤ `2‖Π‖`**; docstring atualizado e **asserção
   `custo ≤ 2‖Π‖` adicionada** (`d:cota_2pi_violada`); smoke: razão máx
   ~0,50 (<1 = dentro da cota), 0 violações; run completo reexecutado.

### Resultado da reexecução (29/11, pós-E3)

O run completo com a asserção `≤ 2‖Π‖` está em
`fuzz_independente_lema41_teorema43_results.json` (campo
`custo_max_sobre_2pi` por rodada; `falhas = 0` inclui a nova asserção).
