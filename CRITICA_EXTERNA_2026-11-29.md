# Auditoria externa do PACOTE (4ª onda) — 29/11/2026 + processamento

> **Documento próprio (P)**, 29 Nov 2026. Registra a **1ª via de auditoria
> externa do pacote** (`auditoria_externa_ddres_GN_2026-11-28`) — o passo
> N4 que estávamos buscando — e o processamento das correções recebidas.
> Ondas anteriores: `CRITICA_EXTERNA_2026-10-11.md`,
> `_2026-10-12.md`, `_2026-11-28.md`. Transcrição integral do relato:
> conversa de origem (este documento registra verificação e ação).

## 1. O que o auditor fez (escopo declarado)

- ✅ Conferiu hash do zip × release e **102 arquivos × manifesto**;
- ✅ **Leu a prova inteira** de `C_disjuncao_viavel.md` + contrato + tabela
  de frentes + LEIA-ME + carta recebida + Lean;
- ✅ Rodou os experimentos (**3000/3000 reproduzem**) e escreveu
  **implementação independente** do Lema 4.1/Teorema 4.3 —26.300 provas
  (3 rodadas) + **rodada extra de 8.000** com asserção `custo ≤ 2‖Π‖`;
- ❌ **NÃO** auditou em profundidade os24 documentos das frentes;
- ❌ **NÃO** compilou Lean;
- ❌ análise de F1 e frentes = **leitura crítica, não verificação formal**.

**Veredito: "A prova de `DD_Res ∈ P` se sustenta, com dois ajustes
pequenos."**

## 2. Os dois ajustes — RECEBIDOS e APLICADOS (29/11)

| # | Ajuste | Evidência | Verificação |
|---|---|---|---|
| 1 | **Passo (3):** `E_s` pode ser **cópia**, não resolvente → função **representante `r(·)`**; algoritmo parte de `t = r(s)`; premissas já reais dispensam atravessar cópias/dedup; passo (4) reescrito com indução (linha alcançável ≠ ∅ porque contém o pivô de quem a usa) | `C_disjuncao_viavel.md` §2.2–§2.3 (versão revista 29/11) | ✅ diff aplicado limpo e **reproduz o arquivo fornecido byte-a-byte** (739 linhas); CRLF preservado |
| 2 | **Custo:** tensão `O(\|π\|·m)` × `O(\|π\|²)` **fechada** — hash+ponteiro: enfraquecimento/recorte casos 2–3 = O(1), caso 1 ≤ `2\|D_i\|+2`, total **≤ `2‖Π‖`**, `‖Π‖=Σ(\|D_i\|+1)`; sem fator `m` (tabela `lado[v]`); **`O(‖Π‖+‖Λ‖)` RAM** (TM: polilog, não muda `DD_Res ∈ P`) | idem + `AUDITORIA_EXTERNA_DDRES_G-N.md` §A.1/A.2/A.3(d) | ✅ idem (diff 164 linhas) |

**Diffs preservados como evidência:**
`krajicek_ddp/C_disjuncao_viavel_revisao_2026-11-29.diff`,
`krajicek_ddp/AUDITORIA_EXTERNA_DDRES_G-N_revisao_2026-11-29.diff`
(+ cópias em `01_dossie/` do pacote).

## 3. Resíduos da cota antiga (6 arquivos,13 ocorrências) — processados

**Política aplicada: docs vivos = correção inline datada; logs de referee =
errata no topo, corpo PRESERVADO como registro histórico.**

| Arquivo | Tratamento |
|---|---|
| `C2_ddres_k.md` (L19/73/85) | ✅ correção datada (`→ O(‖Π‖+‖Λ‖)`) |
| `RELATORIO_CONSOLIDADO.md` (L386/476) | ✅ correção datada + "tensão RESOLVIDA" |
| `C2_K19_5_7_TEXTO_EXATO.md` (L161/209) | ✅ correção datada |
| `C2_r2_G1_contraexemplo.md` (L96/98/114) | ✅ correção datada |
| `C2_ddres_k_referee.md` | ✅ **errata no topo** (corpo L51 intacto) |
| `PROSA_VS_LEAN_piloto_referee.md` | ✅ **errata no topo** (corpo intacto) |

## 4. Demais alegações da auditoria — verificação

| Alegação | Veredito |
|---|---|
| `gk_dd_cert_test.py` exige pysat (sem ele: 2/7) — README/release dizem "stdlib" | ✅ **CONFIRMADO** (import em L36 dentro do T2) → **CORRIGIDO**: skip gracioso `[SKIP]` sem pysat + documentado no LEIA_ME (com pysat: 7/7 ✓; sem: sai 0 ✓) |
| `__pycache__/*.pyc` e `_t1/_t2_in.json` no pacote | ✅ CONFIRMADO → **LIMPOS** (junto com `_dbg*`) |
| Manifesto cita HEAD ≠ tag da release | ✅ CONFIRMADO (manifesto `a3db95e` × tag `afc2c2f`) → **corrigido na republicação** (tag recriada no commit da entrega) |
| "O README ainda lista como **completo** o Teorema 4.1" | ❌ **NÃO REPRODUZIDO**: única menção (L47) está no contexto "**RETRAÍDOS** … **Não usar como resultado**"; `git log -S "Teorema 4.1"` = string **removida** em `2b67578` (11/10). README atual não tem T4.1 como completo |
| **F1 "não parece ser lacuna"** (`i₀ ∈ Log(M′)` = prefixo-comprimento; leitura dele bate com a resposta de Krajíček) | ⚠️ **PENDENTE — item de maior consequência** (premissa das frentes G–N); auditoria reconhece ser **leitura, não verificação formal**; exige conferir no artigo: `M*,M′ ⊨ L_PV`? `m ≤ \|α\|`? → **não tocou nesta rodada (cf. nota do auditor)** |
| Lean: sorry L690 ("permanente por natureza" contestado), sorry L628 (enunciado ≠ negação de (ST)), `gk_lean_ppr_lemma.lean` fora dos roots | ⚠️ **PENDENTE** (auditor não compilou; análise nossa não concluída) |
| `CARTA_FINAL_RECEBIDA.md` §"Leitura e impacto" incoerente ("revisada INSS", "aniversário institucional"…) | ⚠️ **PENDENTE** (não enviar a auditor sem corrigir) |

## 5. Ações executadas nesta rodada (29/11/2026)

1. ✅2 arquivos revisados integrados + diffs preservados (verificação de
   aplicação limpa: reproduz byte-a-byte);
2. ✅6 resíduos processados (4 datados +2 errata no topo);
3. ✅ **9 arquivos sincronizados** no pacote Desktop + resíduos limpos;
4. ✅ LEIA_ME do pacote: item (d) = RESOLVIDO; pysat documentado;
   nota de atualização no topo;
5. ✅ `gk_dd_cert_test.py`: skip gracioso sem pysat (testado nos2 cenários);
6. ✅ **fuzz (pendência E3 do referee)**: docstring atualizado para a
   revisão + **asserção `custo ≤ 2‖Π‖`** implementada (razão máx ~0,5,
   0 violações no smoke) + run completo reexecutado;
7. ✅ manifesto SHA-256 do pacote regenerado (v5) + zip + release
   republicada com **tag no commit correto**;
8. ✅ README/INDICE/EVOLUCAO: status "**1ª via de auditoria externa
   RECEBIDA e processada (parcial)** — **auditoria externa pendente**"
   para o restante (frentes G–N em profundidade, Lean, F1).

## 6. Pendências (ordenadas)

1. **F1** (crítico): verificar a leitura do auditor contra o artigo
   (subestruturas `L_PV`, `m ≤ |α|`) — decide o status de G–N e da errata;
2. **Lean sorrys**: (a) L690 — formalizar `FeasibleDisjunction` com
   hipótese explícita vs manter sorry; (b) L628 — alinhar enunciado à
   negação de (ST); (c) `gk_lean_ppr_lemma.lean` fora dos roots (não
   compila = não indexar);
3. **Carta**: corrigir/remanejar o §"Leitura e impacto" incoerente antes
   de qualquer envio;
4. **Fretnes G–N em profundidade** = escopo da 2ª via da auditoria.

## 7. Classificação (A)/(P)/(C)

- **(A)** verificação do auditor (26.300+8.000 provas, leitura da prova);
- **(P)** nosso processamento (diffs aplicados, resíduos, skip pysat,
  asserção `2‖Π‖` no fuzz, verificação de alegações via git);
- **(C):** nenhuma nova conjectura; **F1 permanece em disputa** — não
  decidido aqui.

---

*Resposta preparada em 29/11/2026. Padrão: mesmo das ondas 11/10, 12/10 e
28/11 (veredito sumário → verificação → ações → pendências).*
