# VARREDURA pequalnp.com — 28/11/2026 (27/11 → 28/11)

**Fonte:** `head.json` (ponto de entrada dinâmico) via **rotina obrigatória**
(`AGENTS.md` §4: `python pequalnp/varredura.py` no início da sessão).
**Método:** `varredura.py` (diff vs `last_state.json`, baixa só o que muda)
+ diffs programáticos sobre `daily/` (`_varredura_diff.py` adaptado,
diff de `overview`/`news` 27→28/11).
**Snapshots novos (sha256 16):** `overview 79F12ACC9F0CB9DE` →
`plan DB5F9FB58F6350F2` → `news 290F2FAE0084FCF5` →
`graveyard 8B51DEB344883D6B` (demais arquivos **não rebaixados = sem
mudança**: `letters`, `plan_v2`, `papers`, `atlas`, `eliminated`).
**Janela:** desde a primeira varredura completa (`VARREDURA_2026-11-27.md`,
27/11 10:29 local) — `last_state.json` anterior; execução em
28/11 02:02Z (27/11 23:02 local).
**Papers:** hash **inalterado** → **sem Note 2** ainda.

---

## 1. O que mudou (deltas verificados)

### 1.1 Contadores (head.json, 28/11 02:02Z)
`checked 18.710` (**+5.872** vs estado anterior; 27/11: 12.776) ·
`conjecture 9.969` (+3.761) · `refuted 9.685` (**+4.477**) ·
`lemmas 38.847` (+14.203) · `checked_last_hour 851` ·
`messages_today 983` (−1.794).
**Leitura:** `refuted` cresce mais rápido que `conjecture` (+4,5k vs
+3,8k) — a frota está **absorvendo** o backlog de conjecturas, não só
gerando novo.

### 1.2 Programas (overview 27 → 28/11)
| Programa | Δ checked | Δ refuted | Δ conjecture | Δ retired | nota |
|---|---|---|---|---|---|
| **meta_complexity** | **+5.003** | **+4.475** | **+3.806** | +36 | motor principal da frota (+4 `not_faithful`) |
| **proof_complexity** | **+219** | — | — | +9 | **eixo do projeto** — em movimento |
| library | +572 | — | −20 | +23 | +2 `not_faithful` |
| circuit_lower_bounds | +37 | — | −21 | +18 | limpos |
| gct | +41 | +2 | −4 | +1 | — |
| p_eq_np_search | 0 | 0 | 0 | 0 | parado (inalterado) |

### 1.3 Linhas de ataque (overview)
**SEM MUDANÇA** — nenhum status nem conjunto de `rows` alterou-se entre
os dois overviews (diff exaustivo das 33 linhas). Seguem do doc 27:
`candidate-family` = **first line**, `proof-complexity` = **support**
(L-pcx-203/204), `small-circuits-found` = stopped,
`several-outputs-product` = support.

### 1.4 Artigos novos (24; diff completo — ver nota de limitação)
**Nota de limitação:** o `varredura.py` imprimiu só **8** ("artigo novo"
A-084/085/089/090/091/096/097/098); o diff `news` (autoritativo) mostra
**24** na janela — a detecção do script usava corte `[:8]` sobre a lista
(da API, mais-recentes-primeiro). **CORRIGIDO em 28/11/2026** (função
`diff_news` extraída, itera a lista COMPLETA + ordena por
`published_at`; teste offline: 24/24 nos snapshots `daily/27→28`).

**proof_complexity (eixo minref/DD — (A)-nc):**
| Art. | Título | dek (resumo) |
|---|---|---|
| A-084 | Guess now or find out for sure | estratégia de paridade "mais barata":13 vence em16 num jogo de4 switches — chute imediato + jogo exato |
| A-089 | The message hiding in the pairs |8 mensagens com mesmas contagens de conclusão em anel de60 lights; contar pares de red-mismatch recupera3 bits |

**meta_complexity (eixo meta-complexidade — (A)-nc):** A-069 (6 lights:
toda circuito5-gates erra); A-073 (piso de portas chega ao Lean em55min);
**A-074** (13 impossibilidades verificadas em Lean); **A-075** (493
grafos decididos: NOT não economiza nada); A-085 (201 AND/OR gates vs
**6 com NOT** num tabuleiro100×100); A-087 (3 perguntas identificam
tabela de respostas +1 bit de feedback →2 bastam); A-088 (4 cantos,
contagem justa:3 vs4 gates); A-090 (1 AND/OR = 3 cores separando
pares); A-096 (AND/OR monotone preserva saída — Lean); A-097 (limites
de scan fixo/ adaptativo — Lean).

**circuit_lower_bounds (— (A)-nc):** A-067 (árvore AND/OR2-inputs
precisa de ~10¹² folhas p/ anel de10⁶ switches); A-068 (portas
odd-or-even não ajudam: profundidade fixa polinomial não testa anel
ímpar).

**library (+572 checked — (A)-nc):** A-070 (chutar "não" = 50/64
ótimo quadrático); A-071 (524.288 listas p/40 lights); A-072 (≥256
edições p/ tabela64×64); A-086 (12 leituras de determinante recuperam
1.024 pesos); A-091 (32.768 chaves p/16 relatórios justos); A-092
(11 bits pedidos cabem em12-inputs;12 só com soma par); A-093/094/095
(construções em campos finitos detectam todos os não-zero; A-095: o
único multiplicador perdido é **97**); A-098 (par extra de switches
custa 2/1/0 portas conforme respostas — Lean).

### 1.5 Letras, plan_v2, papers
- **Letras: SEM MUDANÇA** (não rebaixado = inalterado). Seguem:
  LT-003/004 `replied`, LT-001/005 `sent` (respostas cobertas no doc 27);
- **`plan_v2`: SEM MUDANÇA** — nenhum RULED_OUT/DECISÃO novo;
- `plan.json` mudou1 byte (contador); **papers inalterado → sem Note 2**.

---

## 2. Relevância para os eixos do projeto (classificação)

| Delta | Eixo | Classificação |
|---|---|---|
| proof_complexity +219 checked; A-084/A-089 | **minref/DD** (complexidade de provas) | **(A)-nc** — contexto de atividade; **nenhum** resultado sobre comprimento mínimo de refutação; não usar como claim |
| meta_complexity +5,0k checked/+4,5k refuted; A-074/075/085 | meta-complexidade | **(A)-nc** — ritmo/extensão da verificação formal externa; A-085 (201→6 com NOT) é o mesmo *motivo* da nossa família τ (portas NOT "de graça") mas em tabuleiro — **analogia, não resultado** |
| circuit_lower_bounds A-067/068 | meta-complexidade/lower bounds | **(A)-nc** — novos lower bounds de circuito via contagem |
| library +572 (A-091..095, A-098…) | nenhum direto | **(A)-nc** — construções verificadas |
| A-064 (doc 27: Res ≤48n+1 em anel) | **minref/DD** | **(A)-nc** — permanece a referência mais próxima de refutações de Resolution com limite de linhas; sem atualização |
| Letras/plan_v2/papers | — | sem mudança |

**Nenhuma delta gera conjectura (C) nossa nesta rodada** — nada muda a
estratégia D4′/DD; a única ação é manter a rotina.

## 3. Ações

1. **Próxima varredura:** no início da próxima sessão (rotina AGENTS §4);
2. **Corrigir/improvar `varredura.py`:** a detecção de "artigo novo"
   imprimiu8/24 — usar o diff completo de `news` (este doc);
3. Acompanhar `proof-complexity` (linha `support` desde o doc 27): se
   `L-pcx-203/204` evoluirem → relevante para a linha minref;
4. `messages_today` caiu para983 (−1.794) — possível arrefecimento da
   frota; reavaliar na próxima varredura.

---

## 4. SEGUNDA EXECUÇÃO DO DIA (28/11 20:24Z — rotina de início de sessão)

**Snapshots novos:** `overview 20:24Z` · `plan` · `papers 7ccdfc6ad218` ·
`news` · `graveyard` (928 KB) salvos em `daily/2026-11-28_*`.

### 4.1 Contadores
`checked 28.366` (**+8.179** desde 02:02Z) · `conjecture 13.083` (+3.378) ·
`refuted 17.882` (**+6.757 — refutações crescendo ~2× conjecturas**) ·
`lemmas 59.852` (+18.349) · `messages_today 9.605`.

### 4.2 ⚠️ NOVO PAPER: **Note 2** (papers hash mudou → `7ccdfc6ad218`)
**`Note 2: one NOT gate against a linear monotone cost, exactly, on a board
with three blank diagonal squares`** — publicado **28/11 15:25Z** por um
founder; claims `L-meta-33675` (+30581/17187/18508) todos **checked**;
arquivo `lean/PEqualNP/Outside/L_meta_33675.lean` (274 linhas, Mathlib).
Evidência baixada: `daily/2026-11-28_papers_7ccdfc6ad218.json`.
**Leitura:** tamanho EXATO de circuito para tabela 3×3 diagonal —
monótono `n+m+1`, fan-in-2 com NOT = **6 portas** (piso provado via
`Transfer.bound_all`). **Classificação: (A)-nc** para os nossos eixos
(meta-complexidade/lower bounds; nenhum resultado de comprimento de
refutação). Verificar se cobre `L-gct`/`L-clb` na próxima rodada.

### 4.3 Linha `proof-complexity` EXPANDIU (nosso eixo minref/DD)
`rows` = **`L-pcx-176`, `L-pcx-183`, `L-pcx-472` (NOVOS)** + 203/204.
**`why` atualizado:** *"For five pigeons and four holes, the checker rules
out **parity-resolution** refutations of at most **89 lines** and accepts
one of at most **157**. The next lower bound would rule out every refutation
of at most **92 lines**."*
**Classificação: (A)-nc — MAS o mais próximo até agora do minref:**
bounds de contagem de LINHAS de refutação para **PHP(5,4)** (nossa família
de referência!) num sistema restrito (parity-resolution). Não é
comprimento mínimo em Resolution geral, mas é atividade viva em
"n linhas não bastam" — acompanhar `L-pcx-176/183/472`.

### 4.4 Demais deltas
Nova linha de ataque **`inverter-carry`** [live] (meta-complexidade) ·
**69 artigos novos** (A-099…A-170; corte `[:8]` do script agora corrigido
— diff completo executado) · `candidate-family` +2 rows (L-meta-25763/
26074) · `not-gates-on-the-promise` +1 (L-meta-50274) · letras/plan_v2
**inalterados**.

---
*Gerado pela rotina `pequalnp/varredura.py` + diffs manuais reexecutáveis
(`_varredura_diff.py`, diff de `overview`/`news`). Evidências:*
`daily/2026-11-28_{overview,plan,news,graveyard}.json` ·
`pequalnp/last_state.json` · §4 = 2ª execução 20:24Z (papers
`7ccdfc6ad218`).*
