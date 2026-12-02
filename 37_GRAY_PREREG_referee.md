# Referee Hostile — 37_GRAY_PREREG (reindexação Gray das séries em b)

**Rodada:** R1 · **Data:** 02/12/2026 · **Alvo:** `37_GRAY_PREREG.md` +
`gk_gray_t2.py` + artefatos `gk_gray_t2_series.csv` /
`gk_gray_t2.json` · **Papel:** ataque máximo à própria entrega
(AGENTS.md §3, Passo 4). Revisão interna — **não é peer review**.

## A. Achados

### A1 (temático) — "mesma amostra" não é replicação: o que foi testado exatamente?

As 904 medições são da T1; **nenhuma amostra nova**. O experimento é um
**teste de sensibilidade à indexação**, não confirmação independente.
H_g1 "CONFIRMADA" só no sentido do **veredito pré-registrado** sobre a
estatística Gray (adjacência nova, mesmo dado).
**Status:** mitigado — caveat pré-declarada (§1.5.1 e `caveats` do
JSON). **Condição C1 de redação** obrigatória: qualquer claim deve dizer
"sob reindexação Gray (mesma amostra)" — proibido "replicação".

### A2 — Lacunas Gray (2–4/σ): unitariedade local violada em ~10% das bordas

Os b's na imagem (T ∈ {28,29,30} de 32) criam exatamente `32 − T`
saltos com >1 bit. Efeito: **atenuação** do D (−0,175 vs −0,243 lex) —
e a atenuação pode **mascarar** degraus de estrutura real. Contra: as
lacunas são **determinísticas** (não amostradas), afetam igualmente
sinal e ruído, e o resultado separa **apesar** delas (conservador).
**Status:** aceito com caveat obrigatória (C2) + lacunas no CSV ✓.

### A3 — Herança do A1 da T1 (seleção por censura)

Os 16 σ's são "limpos" pela regra da T1 — a seletividade denunciada no
referee do doc 35 **persiste aqui** (invariância da população). Não é
novo viés do Gray, mas **não desapareceu**. **Status:** denunciado
(C3): claims devem lembrar "σ's sem minref≥8, regra da T1".

### A4 — Recomputo lex com rng próprio difere do oficial da T1

O pareado `D_gray − D_lex` (H_g2) usa lex **recomputado** com seed
`20261203` (stream ≠ `20261130` da T1) → MC noise ~1/√1000 por D. O
**primário H_g1 não usa lex** (só Gray, seed `20261202`) — sem impacto
no veredito. **Status:** aceito; H_g2 é descritiva (C4).

### A5 — `drat_utilizavel=True` para séries drat CONSTANTES

Coluna do CSV diz `True` para os 6 σ's com D_drat=None (constante →
`acf_D` → None; valores presentes mas degenerados). Cosmético — os
**pares=10 batem exatamente** com o T1, e o campo D_drat vazio denuncia.
**Status:** cosmético; anotar para runs futuros (`drat_completo`), sem
reexecutar (não alterar pós-run o que R6 protege).

### A6 — Multiplicidade e α

Uma única confirmatória (H_g1, α=0,05) declarada **antes** do run;
H_g2 explicitamente descritiva. Sem multiplicitade escondida.
**Status:** conforme.

### A7 — Temporalidade do erratum (C1) auditada

A 1ª execução **abortou no selftest ANTES de `load_t1()`** — caminho do
código garante: `selftest()` → `return 2` precede `load_t1()`; 0
leituras, 0 escritas (os artefatos só existem a partir do run OK).
Correção `inv_gray(i)` → `gray(i)` é de **ordem de traverso** — hipóteses,
portões, população, seeds e orçamento **inalterados** (diff restrito).
**Status:** preservado — commit do erratum é distinto e posterior ao
pré-registro `c1ddb8b`, documentado no §3.

### A8 — Conformidades verificadas (sem achado)

exit3 não disparou (população 16/16 = fixada) · gray = permutação de
lex em 16/16 · selftests OK · `z0=−0,0201` saudável · ponto dentro do
IC percentil (não flag) · percentil e BCa **concordantes** · |efeito|
0,175 > MDE80 0,086 · 15/16 no sinal · lacunas = `32 − T` exato ·
`gk_series_b*` intocado · R6 pareia o par novo · `acf₁` invariante por
permutação (garante portão) · seeds declarados e distintos.

## B. Veredito

**R1: APROVADO COM CONDIÇÕES DE REDAÇÃO (5).**

1. **(C1)** Claim sempre com "sob reindexação Gray (mesma amostra da
   T1 — teste de sensibilidade, **não** replicação independente)".
2. **(C2)** Caveat das **lacunas (2–4/σ = 32−T)** e leitura de
   atenuação conservadora acompanham a claim de H_g1.
3. **(C3)** Herança da **regra da T1** ("σ's sem minref≥8") declarada
   na claim (A1 do doc 35).
4. **(C4)** H_g2 e o pareado gray−lex ficam **descritivos** — sem verbo
   confirmatório; Δpareado não foi testado.
5. **(C5)** Registro do **erratum pré-run** (§3) deve ser mantido em
   qualquer promoção (não apagar a linha do selftest que pegou o bug).

**H_g1 permanece (C) candidata confirmada internamente** — promoção no
`INDICE.md` vale só com as 5 condições acima. Nível N1+N2; **não é EF,
não é lower bound**; H_C2 (EF) segue deferido.
