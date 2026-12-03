# 36_HB3_T2 — Relatório de referee hostile (pós-run)

**Rodada:** R1 · **Data:** 03/12/2026 · **Alvo:** `36_HB3_T2_PREREG.md`
§3 (preenchido após exit 0) + `gk_hb3_t2_series.csv` (1.128 linhas,
sha `978775a90d7d4959…`) + `gk_hb3_t2.json` + evidência dos 3 launches
(shell `.out` ×3, log `t2_resume_attempts.log`).
**Postura:** hostil — o resultado é **SEM_DADOS** no primário; o
referee procura se a leitura "nada foi testado" está correta, se
algum α vazou, se a censura contamina até o descritivo, e se os
rótulos da máquina não serão promovidos como ciência.

## A. Achados

### A1 — Rótulo "REFUTADA" de H_b1T2: tradução obrigatória (MAJOR-leve)

A máquina classifica `n_usaveis=8` (gate ≥12, faixa 8..11) como
**REFUTADA**. Isto **não é refutação de hipótese científica** — é o
**gate de viabilidade do desenho** que não atingiu. A claim no INDICE
e no doc 36 deve SEMPRE traduzir: *"gate de viabilidade NÃO ATINGIDO
(8/40 utilizáveis; censura 31/40)"*, nunca "H_b1 refutada" sozinho.
(O código declara a convenção em `classify`/`verdict_b1`; o rótulo cru
é artefato reusado da T1 — caveat 4 do pré-registro já avisa.)

### A2 — H_b3 primária: SEM_DADOS é o veredito correto (sem achado)

`n_pares=5 < GATE_PARES=8` → `dado=null` **confirmado no JSON**: nenhum
bootstrap executado, **α=0,05 único intacto**, seed `20261201` não foi
gasto. O **caveat 3 do pré-registro** previa literalmente este caso
("se `n_pares < 8` → SEM_DADOS, **não** 'refutar por falta de dado'").
O veredito obedece ao pré-registro à risca. **H_b3 permanece (C) sem
veredito.**

### A3 — Olhares intermediários: nenhum (sem achado)

Durante os ~32 h ativos de run, **só contagens de progresso** foram
lidas (linhas/σ's — nada de `D`/contraste); o snapshot do AMENDMENT 1
(203 linhas) declara "**0 resultados analisados**". A primeira leitura
de qualquer `D` ocorreu neste §3, pós-exit-0. Nenhuma interima
analysis, nenhum stopping baseado em dado.

### A4 — Censura 31/40: seleção severa, denunciada (MAJOR)

**78% dos σ's foram censurados** (118 instâncias com `minref` no cap).
Os 8 utilizáveis são o subconjunto **não-censurado** — e censura
provavelmente correlaciona-se com dificuldade da instância (σ's
"suos": `mr=7` a 3–5 min). Consequências:
1. qualquer leitura (mesmo descritiva) dos 5 pares é **sobre a cauda
   leve da distribuição** — enviesada por construção;
2. a **lição de desenho** (§3.4: cap maior / instâncias mais leves /
   S≥60 numa futura T3) é obrigatória, não opcional;
3. caveat 1 do pré-registro (reprodução do A1 do doc 35) **cumpre seu
   papel de denúncia prévia** — mas a gravidade aqui é maior que na T1
   (censura T1 foi ~não relatada como 78%). Exigido: essa percentagem
   constar de qualquer claim.

### A5 — pares = 5/8 (62,5%): mecanismo batido com o caveat 3 (sem achado)

6034/6037/6061 usáveis mas sem `D_drat` (série drat incompleta,
`len != T`). 62,5% ≈ taxa T1 (62%) que o caveat 3 citava — **o risco
previsto materializou-se na proporção prevista**. Documentado no §3.3.

### A6 — Integridade pós-crash (sem achado)

3 launches, 2 exit-1 transientes (kill externo, sem traceback mesmo
com `2>&1`; sem sleep/reboot/eventos 2004) — **0 linhas perdidas**
(checkpoint por `(σ, b_rank)`; 6050 r=1 e 6067 r=26 completados na
retomada). Selftests completos na 3ª tentativa (S1/S3/S4/S5/S6/DISJ
todos OK) · **ASSERT 0/1.128** · `mode=resume+collect+analyze` · sha
CSV pareado no JSON (**R6 do claims-lint confere**). Determinismo: S6
drat OK; grade skip por σ completo.

### A7 — AMENDMENT 1 (teto) e os exit-1: registro obrigatório (sem achado, com condição)

Teto 20 h wall → **60 h tempo ativo** alterado **antes de qualquer
resultado** (commit `8b4fbd5`, snapshot 203 linhas, hipóteses/portões/
seeds intocados) — válida. Tempo ativo final ≈32 h < 60 h. Os 2 exit-1
**não** são o teto (sem mensagem; sem enforcement em runtime — o
"código em memória" só tem o texto-caveat). Condição: manter no §3.1 a
tabela dos 3 launches (opacidade operacional documentada, não
escondida).

### A8 — Wording "/32" dos blocos reusados (cosmético, já declarado)

`H_b1` no JSON diz ">=12/32 σ's" (string da T1) — caveat 4 previsto.
Gates válidos são os do `pre_registro_T2` (≥12/40). Nenhuma correção de
dado; só não citar "32" fora do JSON.

### A9 — H_b2R: 7/8 negativos NÃO vira evidência (MAJOR-leve)

`D_por_sigma`: 6034 −0,735 · 6037 −0,451 · 6044 −0,003 · 6053 −0,523 ·
6054 −0,137 · 6060 −0,131 · 6061 −0,130 · 6065 −0,683 → **7/8 no sinal
dirn=−1**, mas `n=8` insuficiente → SEM_DADOS. Proibido qualquer
"replicação parcial confirmada": é **descritivo**, e ainda por cima
sobre a subamostra não-censurada (A4).

### A10 — 5/5 Δ>0: proibido verbo confirmatório (MAJOR)

Os valores (+0,942…+1,588) estão no §3.4 **rotulados como descritivos
sem inferência** — condição de redação permanente (A7 do doc 35: H_b3 é
candidata (C); "SEM_DADOS" ≠ "quase confirmada"). O fato de 5/5 estar
no sinal **não muda nada**: com gate 8 e seleção enviesada, seria
p-hacking promover isso.

## B. Veredito

**R1: APROVADO PARA PROMOÇÃO NO INDICE COM CONDIÇÕES DE REDAÇÃO (5).**

1. **(C1)** Claim de H_b3 sempre como **"SEM_DADOS (5/8 pares) — teste
   confirmatório NÃO rodou; H_b3 segue (C) sem veredito"**.
2. **(C2)** H_b1T2 sempre traduzido como **"gate de viabilidade não
   atingido (8/40; censura 31/40 = 78%)"** — nunca "refutada" cru.
3. **(C3)** 5/5 Δ>0 e 7/8 D<0 **só descritivos**, com o caveat da
   seleção não-censurada junto.
4. **(C4)** Lição de desenho para T3 (cap/leveza/S≥60) presente em
   qualquer promoção — é o resultado útil desta rodada.
5. **(C5)** Tabela dos 3 launches + AMENDMENT 1 + os 2 exit-1
   permanecem no §3.1 (histórico operacional não pode ser limpo).

**Classificação:** H_b1T2 gate = **(P) executado** · H_b3 = **(C) sem
veredito** · lição de desenho = **(P)** · N1+N2; **não é EF; não é
lower bound**; H_C2 (EF) segue deferido. Próxima ação: se houver T3,
pré-registro **novo** (nada retroativo).
