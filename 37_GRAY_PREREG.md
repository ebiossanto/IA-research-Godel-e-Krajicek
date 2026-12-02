# 37 — Série em b sob índice de GRAY (teste de sensibilidade à indexação)

**Data:** 01/12/2026 · **Classificação:** **(P)** experimento próprio +
**(C)** hipótese pré-registrada · **Nível Ten-Proofs:** N1 + N2 ·
**Não** é claim de EF · **não** é lower bound.

> **PROTOCOLO DE PRIORIDADE TEMPORAL (C1):** população, ordem Gray,
> hipótese, portões e seeds fixados neste documento e em `gk_gray_t2.py`
> **commitados ANTES de qualquer execução** (o hash do commit prova a
> ordem). As medições são as MESMAS da T1 (`gk_series_b_series.csv`,
> somente leitura, R6) — 0 instâncias novas; o que muda é só a
> **adjacência**.

**Linha:** extensão direta do doc **`35_SERIES_EM_B.md`** §6.2 item 2
("**indexação alternativa:** série em código de Gray de `b` (vizinhos
diferem 1 bit) — se a anti-persistência é do lex ou de `b` em si").

**Reproduzir:**
```powershell
python -u gk_gray_t2.py --selftest-only   # bateria mínima
python -u gk_gray_t2.py                    # análise (~minutos)
```
→ `gk_gray_t2_series.csv` + `gk_gray_t2.json` (R6 protege o par).

---

## 1. Pré-registro (fixado antes do run)

### 1.1 População (FIXADA — sem seleção nova)

Os **16 σ's utilizáveis da T1** (doc 35 §3.1): `6000, 6001, 6002, 6008,
6010, 6011, 6014, 6015, 6019, 6022, 6024, 6025, 6026, 6027, 6029,
6031`. O script **recomputa a regra mecânica** (0 censuras ∧ minref
não-constante) e **aborta (exit3)** se o conjunto obtido divergir do
fixado.

### 1.2 Ordem Gray (definição exata)

`b_i = inv_gray(i)` para `i = 0..31` (código binário **refletido** de 5
bits; `gray(b) = b ⊕ (b>>1)`), mantendo só os `b_out` presentes no σ.
**Caveat pré-declarado:** os b's na imagem (T_σ ∉ 32 ⇒ 2..4 faltantes)
criam **lacunas** onde vizinhos consecutivos diferem > 1 bit — a
contagem de lacunas é gravada por σ no CSV (diagnóstico, não gate).

### 1.3 Hipótese

| # | Status | Enunciado | dirn |
|---|---|---|---|
| **H_g1 (PRIMÁRIA, (C))** | confirmatória, α=0,05 **unica** | **a anti-persistência do minref sobrevive à reindexação Gray:** `Δ_g = média_σ D_g(minref) < 0` — se positivo/nulo (INCONCLUSIVO), a anti-persistência era **artefato do índice lex** | **−1** |
| **H_g2 (descritiva, (C))** | **sem veredito** (sem verbo confirmatório) | polaridade sob Gray: `média(D_g(drat) − D_g(minref))`; e pareamento `D_g(minref) − D_lex(minref)` (recomputado com rng dedicado) | — |

### 1.4 Métricas, portões e selftests (idênticos à T1)

- `acf₁` + `D = acf₁(real) − média` de `B_SHUF=1000` permutações;
  contraste bootstrap σ (`N_BOOT=1000`, **percentil 95% primário +
  BCa**), regra de 2 níveis r5/r6 — mesma `classify_dirn`;
- **seeds dedicados declarados:** `SEED_BOOT_G = 20261202` (Gray),
  `SEED_BOOT_GLEX = 20261203` (relex descritivo);
- **portão:** `≥ 8` σ's com `D_g` definida (esperado: os 16 — `acf₁` só
  depende de variância/n, invariantes por permutação);
- **selftest (aborta antes do run):** bijeção `inv_gray∘gray = id` em
  5 bits · traverso completo unitário (1 bit entre vizinhos) ·
  `acf_D` detecta alternância (<0) e devolve `None` em constante ·
  `gray_order` preserva cardinalidade.

### 1.5 Caveats pré-declarados

1. **Não é replicação de dados:** as 904 medições são da T1 — é um
   **teste de sensibilidade à indexação**, não amostra nova.
2. **Lacunas Gray** (b's na imagem) enfraquecem a unitariedade local —
   contadas por σ, reportadas.
3. **H_g2 é pós-hoc declarada** (descritiva, sem claim).
4. N1+N2; sem N4; **não é EF; não é lower bound**.

---

## 2. Método (execução)

Leitura do CSV da T1 (somente leitura) → por σ: reordenação Gray →
`acf_D` nas séries Gray e lex (rngs dedicados) → contraste sobre σ
(`classify_dirn`, dirn=−1) → tabela por σ com `lacunas_gray` →
`gk_gray_t2_series.csv` + `gk_gray_t2.json`. **Nenhum arquivo da T1 é
modificado.**

## 3. Resultados *(pós-execução — será preenchido após o run)*

_Pendente: execução de `gk_gray_t2.py`, seguida de rodada
`37_GRAY_PREREG_referee.md` (hostile) antes de qualquer promoção no
`INDICE.md`._

---

**Referências:** `35_SERIES_EM_B.md` (§3.1 população, §6.2 item 2) ·
`35_SERIES_EM_B_referee.md` (A7) · `gk_series_b.py` (máquina T1,
commit `7f45d12`) · `gk_gray_t2.py` (pré-registro executável) · r5/r6
(regra 2 níveis) · Efron (1993) BCa.
