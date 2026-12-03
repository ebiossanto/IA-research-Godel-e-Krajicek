# 36 — T2: H_b3 confirmatória + replicação H_b2 (grade nova de σ's)

**Data:** 01/12/2026 · **Classificação:** **(P)** experimento próprio +
**(C)** hipóteses pré-registradas · **Nível Ten-Proofs:** N1 + N2 ·
**Não** é claim de EF · **não** é lower bound.

> **PROTOCOLO DE PRIORIDADE TEMPORAL (C1):** hipóteses, direção, grade,
> portões, seeds e orçamento deste documento e do script `gk_hb3_t2.py`
> foram fixados e **commitados ANTES de qualquer execução dos σ
> 6032..6071** (namespace `tau_b`, nunca executado — DISJ das sondas
> 5000–5004, da grade T1 6000..6031 e de r2..τk↑). O hash do commit de
> pré-registro prova a ordem.

> **AMENDMENT 1 (02/12/2026 16:15 local — orçamento, aprovado pelo
> autor; hipóteses/portões/seeds/população NÃO alterados):**
> o **teto de 20 h wall-clock** passa a ser **teto de TEMPO ATIVO**,
> medido como wall-clock **menos as suspensões do Windows** (eventos
> Kernel-Power 42/107 + Power-Troubleshooter; sem contar sleep como
> computação), **teto de 60 h ativas** (projeção na emenda: ~9 h
> ativas decorridas para 203 linhas/8 σ's = 17,6% → ~41 h ativas
> restantes, + margem). **Motivo:** (i) a máquina suspendeu
> **08:58→16:00 (~7 h)** no dia 02/12 — suspensão não é orçamento de
> CPU; (ii) o mix de instâncias desta grade é **~3,4× mais lento** que
> a média da T1 (`mr=7` a 3–4 min/inst — custo, não anomalia de dados);
> (iii) o relógio do sistema foi ajustado no resume (16:00:44) — os
> tempos por σ do log em torno do salto (ex.: `σ=6036 21477s`,
> `σ=6037 1s`) são **inválidos**; tempo ativo só pelas events
> Kernel-Power. **Snapshot na emenda:** 203 linhas, 7 σ's completos +
> 6039 em curso, 0 resultados analisados (nenhum D/contraste calculado
> — só contagens de progresso). **Nada mais muda:** gate ≥8 pares,
> dirn=+1, seed `20261201`, S=40 intactos. O JSON final conterá a
> caveat de teto **original** do código em memória (o script já está em
> execução); este bloco e o referee pós-run têm precedência sobre ela.

**Linha:** extensão direta do doc **`35_SERIES_EM_B.md`** §6.1 ("H_b3 com
mais pares: 10 → 16+") e §6.2 ("pré-registrável: `D_drat − D_minref > 0`"),
motivada pelo **A7** do referee do doc 35 (a SEPARA do piloto era
seleção pós-hoc, "proibido verbo confirmatório"). Aqui a hipótese vira
**primária e confirmatória** em dados **nunca inspecionados**.

**Reproduzir:**
```powershell
python -u gk_hb3_t2.py --selftest-only    # bateria reusada da T1 (~3min)
python -u gk_hb3_t2.py                     # coleta + análise (~15h; checkpoint)
python -u gk_hb3_t2.py --resume            # após interrupção
python -u gk_hb3_t2.py --analyze-only      # reanálise do CSV da T2
```
→ `gk_hb3_t2_series.csv` + `gk_hb3_t2.json` (R6 protege o par).

---

## 1. Pré-registro (fixado antes do run)

### 1.1 Grade (DISJ, nunca executada)

- **Família:** `tau_b`, gerador `gen_tau_at_b` — k=2, w=5, depth=1
  (nvars=7, T_σ ∈ 28..30 descoberto na coleta), `MAX_AUX = 6_000_000`
  (idêntico à T1; censuras `minref ≥ 8` → σ excluído pela regra
  pré-declarada — **mesma seletividade do A1, denunciada**);
- **σ ∈ 6032..6071 (S=40)** · `b_rank = 0..T_σ−1` (lex) ·
  `SEED = 20261119` · `SEED_BOOT_T2 = 20261201` (rng **dedicado** do
  bloco H_b3 — declarado, não o rng sequencial da T1);
- **Por que S=40:** com p ≈ 10/32 = 0,3125 (pares da T1) espera-se
  **E[pares] ≈ 12,5** e P(pares ≥ 8) ≈ 0,95; S=32 daria ≈ 0,83 (risco
  desnecessário de SEM_DADOS);
- **Orçamento:** ~46 s/inst (T1) × ~1.160 inst ≈ **15 h wall-clock**;
  ~~**teto 20 h**~~ → **AMENDADO 02/12 (bloco AMENDMENT 1 acima): teto
  60 h de TEMPO ATIVO** (exclui suspensões; não aumentar MAX_AUX).
  Checkpoint atômico por `(σ, b_rank)` tolera crash
  (padrão `0xC0000005` da T1).

### 1.2 Hipóteses

| # | Status | Enunciado | dirn |
|---|---|---|---|
| **H_b3 (PRIMÁRIA, (C))** | confirmatória, α=0,05 **unica** | nos **pares utilizáveis dos σ's novos**: **`Δ = média_σ (D_drat − D_minref) > 0`** (drat persistente, minref anti-persistente) | **+1** |
| **H_b2R (secundária, (C))** | **replicação** (rótulo "replicação", não descoberta; α=0,05 separado, sem correção de multiplicitade — declarado) | estrutura serial em b repete em σ's novos: `D_σ < 0` | **−1** |
| **H_b1T2 (portão, (A) método)** | viabilidade | `n_usaveis ≥ 12/40` **E** `n_pares ≥ 8` — abaixo: **SEM_DADOS** (run informativo, sem veredito) | — |

### 1.3 Métricas e regra de veredito (idênticas à T1)

- **`acf₁`** (defasada-1 de Pearson; NaN em série constante/n<8) —
  métrica primária escolhida na T1 (S3);
- **`D` = `acf₁(real) − média` de `B_SHUF=1000` permutações internas**
  (mesmo `acf_D`);
- contraste **bootstrap sobre σ** (`N_BOOT=1000`): **percentil 95%
  PRIMÁRIO** + **BCa** parceiro; **regra de 2 níveis idêntica a
  r5/r6/τk↑** (`classify_dirn`): `OK/OK_FLAG` → **CONFIRMADA**;
  `FALHA_INCONCLUSIVO*` → sem suporte; `CONTRADITA*` → **REFUTADA**;
  `INCOERENTE_DISCORDANTE` → reportado;
- ASSERT (não-hipótese): `minref_exato ≥ d(∅)` por instância →
  violação = bug → **exit3**.

### 1.4 População e portões

- **T primária:** apenas **σ's 6032..6071** (nunca vistos). **Par
  utilizável** = σ limpo (0 censuras) ∧ `acf₁(minref)` definida ∧ série
  `proof_drat` completa (`len == T`) com `acf₁` definida. **Gate ≥ 8.**
- **Os 10 σ's do piloto (6000..6031) ficam FORA** da T primária (já
  inspecionados — contaminados). Pooling T1+T2 é **só descritivo**
  (sem veredito), declarado aqui.

### 1.5 Selftests (antes do run; A8)

Bateria **reusada sem alteração** da T1 (`run_selftests`): S1 BCa vs
scipy · S3 máquina completa (tipo-I ≤ 0,15 · poder ≥ 7/10) · S4 contratos
NaN · S6 drat determinístico · S5 smoke `analyze()` · DISJ grade T2 ×
(v2..v6 + τk↑) = ∅ · foreign-check do checkpoint (linha fora da grade →
aborta). **Nenhum arquivo da T1 é modificado** (o executor da T1 mantém o
hash; R6 protege `gk_series_b_series.csv`/`.json`).

### 1.6 Caveats pré-declarados

1. **Seletividade de σ's "sujos"** (referee A1 da T1) se reproduz —
   mesma regra, denunciada; não é escolha pós-hoc.
2. **H_b2R não é descoberta independente** (replicação da T1) — α
   separado, sem correção, rótulo explícito.
3. **Poder do drat:** na T1, 6/16 σ's tinham série drat degenerada →
   pares ≈ 62% dos utilizáveis; se `n_pares < 8` → SEM_DADOS (não
   "refutar por falta de dado").
4. **Blocos H_b1/H_b2 reusados** do `analyze()` da T1 saem com string de
   wording "/32" (cosmético); os gates válidos da T2 são os do
   `pre_registro_T2` do JSON.
5. N1+N2; sem N4; **não é EF; não é lower bound**; H_C2 (EF) deferido.

---

## 2. Método (execução)

Coleta com **checkpoint atômico + `--resume`** (crash CaDiCaL possível),
mesma linha da T1: por `(σ, b_rank)` → `gen_tau_at_b` → `solve` (UNSAT
exigido) → `minref_deep(max_aux=6M, with_info)` → `solve_drat` → linha
com `lb`, `t_testados`, `pares_ultimo`. Análise: máquina T1
(`analyze`) + bloco **`hb3_confirmatorio`** (rng dedicado
`SEED_BOOT_T2=20261201`) → `gk_hb3_t2_series.csv` + `gk_hb3_t2.json`.

## 3. Resultados *(pós-execução — run concluído 03/12/2026, exit 0)*

> **Preenchido APÓS o run** (03/12/2026), antes de qualquer leitura de
> resultado, seguindo o protocolo §3 original. Referee hostil:
> `36_HB3_T2_PREREG_referee.md`.

### 3.1 Execução (3 tentativas; checkpoint absorveu tudo)

| Tentativa | Janela | Saída | Nota |
|---|---|---|---|
| 1ª (`python -u gk_hb3_t2.py`) | 02/12 00:13 → 03/12 01:07 | **exit 1** | morte silenciosa em σ=6050 (1 linha gravada); sem traceback, sem sleep/reboot/eventos de memória = kill externo transiente |
| 2ª (`--resume`) | 03/12 01:14 → 12:24 | **exit 1** | idem em σ=6067 (26/28); `2>&1` ativo e mesmo assim sem traceback |
| 3ª (loop `--resume`, até 6 tentativas, só exit 1) | 03/12 12:30 → ~15:30 | **exit 0** | grade fechada de primeira |

- **0 linhas perdidas** em qualquer morte (checkpoint atômico por
  `(σ, b_rank)`; σ=6050/6067 completados na retomada);
- **selftests completos na 3ª:** S1 BCa (diff 0,0133) · S3 tipo-I
  1/40=0,025 (gate ≤0,15) e poder 10/10 (gate ≥7) · S4 · S6 drat
  determinístico · S5 · DISJ `[]`;
- **AMENDMENT 1** (teto 20 h wall → **60 h tempo ativo**, aprovado
  antes de qualquer resultado): tempo ativo total ≈ **32 h** — dentro
  do teto; os dois exit-1 **não** foram o teto (sem mensagem, sem
  enforcement em runtime).

### 3.2 Coleta

**40/40 σ's (6032..6071) · 1.128 linhas · 118 censuras · 0 descartes ·
ASSERT = 0 violações** (`minref ≥ d(vazia)` em todas) · `mode =
resume+collect+analyze` · `runtime_s = 11.492,5` (segmento final) ·
CSV `gk_hb3_t2_series.csv` **sha `978775a90d7d4959…`** pareado no
`gk_hb3_t2.json` (R6).

### 3.3 Vereditos pré-registrados (máquina T1 + bloco `hb3_confirmatorio`, seed `20261201`)

| Hipótese | Gate pré-registrado | Resultado | Veredito |
|---|---|---|---|
| **H_b1T2** (viabilidade) | **≥12/40** utilizáveis | **8/40** (completos 9 → não-degenerados 8; **censurados 31/40**; 6035 = constante + acf_nan) | **REFUTADA** (= gate de viabilidade **não atingido**; rótulo da máquina T1, ver referee A1) |
| **H_b2R** (replicação, dirn=−1) | mesmo motor da T1, n insuficiente → SEM_DADOS | n=8; **7/8 D's negativos** (−0,735…−0,003) | **SEM_DADOS** (n=8; nada testado, `dado=null`) |
| **H_b3 — PRIMARIA** (dirn=+1, α=0,05 única) | **≥8 pares** | **pares = 5** (6044, 6053, 6054, 6060, 6065) | **SEM_DADOS** — **sem bootstrap, sem α gasto** (`dado=null`); H_b3 permanece **(C) sem veredito** (não confirmada, não refutada) |
| ASSERT | por instância | 1.128/1.128 | **OK** |

**Mecanismo dos 5 pares** (caveat 3 do pré-registro, previsto):
`D_drat` exige série drat **completa** (`len == T`) — 6034/6037/6061
(3 dos 8 usáveis) ficaram de fora → **5/8 = 62,5% dos utilizáveis**,
quase exatamente a taxa T1 (62%) que o caveat citava. Censura **31/40
σ's** (118 instâncias) = o problema de "σ's sujos" (A1 do doc 35)
reproduzido em força maior nesta grade.

### 3.4 Leitura (sem verbo confirmatório — A7 do doc 35 mantém)

- O **sistema de gates funcionou como projetado**: com 8 < 12
  utilizáveis e 5 < 8 pares, o teste confirmatório **não rodou** —
  nenhum poder para detectar qualquer coisa, portanto nenhum veredito
  sobre H_b3. **Isto não é refutação nem confirmação.**
- **Descritivo apenas:** nos 5 pares, `Δ = D_drat − D_minref > 0` em
  **5/5** (+0,942 · +1,441 · +0,974 · +1,054 · +1,588) — direção
  compatível com dirn=+1, **sem inferência** (n=5 < gate, seleção
  não-aleatória dos não-censurados).
- **Lição para uma futura T3** (pré-registro NOVO, nada muda nesta):
  censura de 78% da grade inviabilizou os dois gates — aumentar cap
  de `minref`, levezar instâncias ou ampliar S (≥60 σ's) antes de
  qualquer nova tentativa confirmatória.

---


**Referências:** `35_SERIES_EM_B.md` (§6.1–6.2, §3.3) ·
`35_SERIES_EM_B_referee.md` (A7: "apenas **candidata (C)** — proibido
verbo confirmatório") · `gk_series_b.py` (máquina validada T1, commit
`7f45d12`) · `gk_hb3_t2.py` (pré-registro executável) · r5/r6 (regra 2
níveis) · Efron (1993) BCa.
