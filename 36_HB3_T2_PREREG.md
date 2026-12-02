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

## 3. Resultados *(pós-execução — run em curso; será preenchido ao concluir)*

_Pendente: coleta da grade 6032..6071 (~15h). Este seção só será
preenchida APÓS o run, seguida de rodada `36_HB3_T2_PREREG.md` →
`36_HB3_T2_PREREG_referee.md` (hostile) antes de qualquer promoção no
`INDICE.md`._

---

**Referências:** `35_SERIES_EM_B.md` (§6.1–6.2, §3.3) ·
`35_SERIES_EM_B_referee.md` (A7: "apenas **candidata (C)** — proibido
verbo confirmatório") · `gk_series_b.py` (máquina validada T1, commit
`7f45d12`) · `gk_hb3_t2.py` (pré-registro executável) · r5/r6 (regra 2
níveis) · Efron (1993) BCa.
