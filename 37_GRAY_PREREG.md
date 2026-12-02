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

**ERRATUM PRÉ-RUN (02/12/2026):** a definição inicial deste parágrafo
(`b_i = inv_gray(i)`) foi **corrigida para `b_i = gray(i) = i ⊕ (i>>1)`**
pelo próprio selftest de unitariedade **antes de qualquer leitura de
dados** (o inverso `inv_gray` não tem adjacência unitária; commit do
erratum anterior à execução — C1 preservado, como o S3 do doc 35).

Definição corrigida: `b_i = gray(i) = i ⊕ (i>>1)` para `i = 0..31`
(código binário **refletido** de 5 bits), mantendo só os `b_out`
presentes no σ — vizinhos consecutivos do traverso completo diferem
exatamente 1 bit. `inv_gray` permanece só como checagem de bijeção no
selftest. **Caveat pré-declarado:** os b's na imagem (T_σ ∉ 32 ⇒ 2..4
faltantes) criam **lacunas** onde vizinhos consecutivos diferem > 1 bit
— a contagem de lacunas é gravada por σ no CSV (diagnóstico, não gate).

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

## 3. Resultados *(pós-execução — run 02/12/2026, exit 0, 1,0 s)*

**Selftests:** bijeção/unitariedade/cardinalidade **OK** · população
recomputada = **fixada (16/16 — exit3 não disparou)** · `gray` é
permutação de `lex` em **todos** os σ's (exit3 se não) · **0 arquivos
da T1 tocados**.

> **Registro de erratum (C1):** a **1ª execução abortou no selftest de
> unitariedade ANTES de `load_t1()`** (0 dados lidos, 0 escritos) com a
> definição inicial `b_i = inv_gray(i)`; correção para `b_i = gray(i)` —
> commit imediato, diff restrito à função de ordem + §1.2 do doc,
> **sem tocar hipóteses, portões, população ou seeds** (idêntico ao
> padrão "S3 pegou pré-commit" do doc 35).

### 3.1 H_g1 (primária): **CONFIRMADA (OK)** — anti-persistência SOBREVIVE ao Gray

| Estatística | Valor |
|---|---|
| **ponto** | **−0,1746** |
| percentil 95% (PRIMÁRIO) | **[−0,2387; −0,1144]** — exclui 0 |
| BCa (parceiro) | **[−0,2396; −0,1193]** — exclui 0, mesmo sinal → **concordante** |
| veredito interno | `SEPARA` (ponto dentro do IC) → classificação dirn=−1 → **OK** |
| SE / MDE80 | 0,0308 / **0,0862** (|efeito| 0,175 > MDE ✓) |
| z0 / n_boot / n_jack | −0,0201 (saudável) / 1000 / 16 |

**Consistência por σ:** **15/16** `D_gray` negativos (T1 lex: 14/16);
único positivo: σ=6029 **+0,065**. Casos notáveis: σ=6027 (outlier lex
**+0,450**) **inverte para −0,135** sob Gray; σ=6000 (lex ≈0,010) →
**−0,348**. Extremos negativos: σ=6014 −0,448 · σ=6026 −0,294.

**Leitura (C):** a anti-persistência do minref **não é artefato do
índice lex** — a estrutura serial é **inerente a `b`** (vizinhos em 1
bit). Efeito **atenuado** (−0,175 vs −0,243 lex), consistente com as
**lacunas** Gray (2–4/σ; exatamente `32 − T`): os b's na imagem quebram
a unitariedade local — atenuação é conservadora, não vira o sinal.

### 3.2 H_g2 (descritiva — sem veredito, sem verbo confirmatório)

- **polaridade sob Gray:** `média(D_drat − D_minref) = **+0,981**`
  (lex T1: +1,021) sobre os **10 pares** — mesma polaridade oposta
  (drat persistente, minref anti-persistente) sob nova adjacência;
- **pareado `D_gray − D_lex`** (recomputo com rng dedicado
  `20261203`): média **+0,067** — Gray menos negativo; distribuição
  completa no CSV;
- **lacunas por σ:** **2–4** (= `32 − T`, exato) — diagnóstico no CSV.

**Artefatos:** `gk_gray_t2_series.csv` (**16 linhas**, sha
`7a7d196e…`) + `gk_gray_t2.json` (R6 protege o par).

## 3.3 Referee

`37_GRAY_PREREG_referee.md` — rodada hostil pós-run (ver §B).

---

**Referências:** `35_SERIES_EM_B.md` (§3.1 população, §6.2 item 2) ·
`35_SERIES_EM_B_referee.md` (A7) · `gk_series_b.py` (máquina T1,
commit `7f45d12`) · `gk_gray_t2.py` (pré-registro executável) · r5/r6
(regra 2 níveis) · Efron (1993) BCa.
