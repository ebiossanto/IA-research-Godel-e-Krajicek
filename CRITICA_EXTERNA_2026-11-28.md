# Crítica externa de 28/11/2026 — "Auditoria crítica do trabalho" (3ª onda) + resposta

> **Documento próprio (P)**, 28 Nov 2026. Recebemos uma **avaliação externa
> independente** (3ª onda; anteriores: `CRITICA_EXTERNA_2026-10-11.md` e
> `CRITICA_EXTERNA_2026-10-12.md`). A avaliação **não conseguiu acessar** a
> release em draft que tínhamos preparado (URL `untagged-…` é visível só ao
> proprietário) e **auditou a branch pública**. Este documento registra a
> resposta **ponto-a-ponto**, com verificação de cada alegação verificável
> contra o estado atual (prova via histórico git incluída).
>
> **Escopo declarado da auditoria:** Eixo 1 (materials de set/2026) + README
> + `05_verificacao_lean4.md`. **Ela NÃO cobre a campanha DD_P** (frentes
> F–N, C2, Q2, `DD_Res ∈ P`) — nenhuma menção a nenhum desses itens; o
> dossiê correto para essa campanha é
> `krajicek_ddp/AUDITORIA_EXTERNA_DDRES_G-N.md`.

---

## §0. Veredito sumário — 26 alegações verificadas

| # | Alegação da auditoria | Verificação | Veredito |
|---|---|---|---|
| A1 | Release `untagged` inacessível | Draft é visível só ao dono | ✅ **CORRETO — falha nossa** (ação: publicar com tag) |
| A2 | README apresenta "os dois papers como completos" | README atual L3/L41: "notas exploratórias… **RETRAÍDOS**"; "completo" só no commit `84638da` (20/09) | ❌ **DESATUALIZADO** — corrigido em `b26aedb` (21/09) |
| A3 | README apresenta "a escala exponencial como resultado" | README atual L41–44: "a escala exponencial … **RETRAÍDOS** … Não usar" | ❌ **DESATUALIZADO** |
| A4 | README apresenta "formalização Lean como esqueleto funcional" | Frase **não existe** em nenhum commit do repo (`git log -S` vazio) | ❌ **NÃO LOCALIZADO** |
| A5 | README apresenta "tightness como 80% provado" | Só em `84638da` (20/09/2026); corrigido para "**ABERTO**" em `b26aedb` (21/09) e reescrito em `2b67578` (11/10) | ❌ **DESATUALIZADO** (verdade por 1 dia, em set/2026) |
| A6 | Teoremas 4–6 não provados; "independência ≠ dureza" | `02_` L3–6 banner (22/09/2026) = **exatamente a retração D4** | ✅ **CORRETO — já internalizado** |
| A7 | `\|T_α\|` ambíguo | Banner do `02_`: "`\|T_α\|` ambíguo. NÃO USAR" | ✅ **CORRETO — já internalizado** |
| A8 | Enumeração não dá lower bound | Motivo formal da retração D4: "contagem ≠ lower bound" (`INDICE` DESCARTADOS) | ✅ **CORRETO — já internalizado** |
| A9 | Troca indevida `n` vs `2^n` | Parte do mesmo argumento retraído (T4) | ✅ **CORRETO — já internalizado** |
| A10 | Decidir `Con_T(N)` finito ≠ prova de consistência | Parte do Passo 3 do T4 retraído | ✅ **CORRETO — já internalizado** |
| A11 | "Extrair `g_α(x)` de uma prova" não definido | Confirmado: nunca foi definido/formalizado | ✅ **CORRETO** |
| A12 | Monotonicidade "teorias fortes ⇒ geradores duros" invertida | Nossos T10/PR6 são sobre **δ (déficit de cobertura)**, não dureza; **PR6 está ABERTO** no `INDICE` | ✅ **CORRETO como advertência** — nenhuma claim viva contradiz |
| A13 | `T_* = ⋃{teorias consistentes}` não é consistente/r.e. | **D6 RETRAÍDO** ("gerador universal T\*" está inclusive no R1 do `gk_claims_lint` como padrão proibido) | ✅ **CORRETO — já internalizado** |
| A14 | Código Lean citado (`ProofSystem := Nat→…`, `Nat.find`, `Set.card`) é pseudocódigo | Vive em `05_verificacao_lean4.md` **§2.3 rotulado "PSEUDOCÓDIGO / PLANO (NÃO formalização)"**; os `.lean` **reais** (DDP/Core/FoundationBridge) **não contêm** `Nat.find`/`Set.card` (grep vazio) | ✅ **CORRETO — e já rotulado como ela pede** |
| A15 | Critério §5.2 ("nenhum sorry", CI, `#print axioms`, toolchain…) | toolchain ✓ · lakefile ✓ · **CI ✓** (`.github/workflows/ci.yml`) · **`#print axioms` ✓** (`gk_lean_verification.json`: 10 proved/2 sorry/0 not_found) · log ✓ · **"nenhum sorry" ✗** (2 permanentes, documentados) | ⚠️ **5/6 atendidos; 1 falha declarada** |
| A16 | "Formalização verificável 1/10" | O Lean **não** formaliza os teoremas principais — **nosso próprio escopo declarado** no README ("O que NÃO está formalizado: … o Teorema 4.3") | ⚠️ **Injusto p/ DDP.lean (compila); justo p/ escopo** |
| A17 | Alegação "ninguém faz essa conexão" forte demais | `05_` §1.4: "**PROVISORIA**"; `INDICE`: "candidatos a novidade (**busca inicial**; profundização pendente)" | ⚠️ **Qualificado, mas P4.5 pendente → adotar** |
| A18 | "Krajicek (2004)" vs 2024/2025 — identificar fonte exata | Ref. `[7]` Krajíček (2004) *Diagonalization in proof complexity*, FM 182:181–192 **existe**; a auditoria **não prova** que a atribuição está errada | ⚠️ **Verificar em qual fonte a conjectura foi formulada (P4.5)** |
| A19 | README contradiz `02_teoremas` | README L41–44 **concorda** com o banner (ambos retraem) | ❌ **DESATUALIZADO** |
| A20 | Status precisa ser granular (tabela §7.2) | **JÁ EXISTE:** taxonomia (A)/(P)/(C) em todo `INDICE`/`CONTRIBUICOES` + tabela DESCARTADOS D1–D8 + banners | ✅ **JÁ ATENDIDO** |
| A21 | Criar `ERRATA.md` | **Não existia** | ✅ **ADOPTADO — criado nesta rodada** |
| A22 | Publicar release **com tag** + indicar commit auditado | Release estava em draft (`untagged-…`) | ✅ **ADOPTADO — publicada nesta rodada** |
| A23 | Dicionário formal (§Etapa 2) | `CONTEXTO_COMUM.md` cobre convenções; não há glossário único | ⚠️ **Parcial → pendência** |
| A24 | Caso finito `T₀=S¹₂, T₁=T₀+RFN` (§Etapa 4) | Alinhado com nossa linha (Q2.4, aritmética limitada, fonte Σ₁) | ✅ **Sugestão boa → registrada** |
| A25 | Pergunta focal para revisores (§Etapa 6) | **Excelente** — adotada como texto-alvo p/ P4.5/auditoria | ✅ **ADOPTADA** |
| A26 | Auditoria não acessou a release draft | Confirmado | ✅ **CORRETO — ação imediata: publicar** |

**Resumo: 13 CORRETOS (dos quais 8 = retrações que **nós** já fizemos) ·
5 parciais · 4 desatualizados/falsos p/ o estado atual · 4 ações adotadas.**

---

## §1. O que a auditoria ACERTA e reforça (agradecimento)

1. **A matemática das §3–§4 está correta** — e é **exatamente** o que o
   projeto rejeitou em 22/09/2026 (D1–D6). A auditoria re-deriva
   independentemente: independência≠dureza (D4), enumeração≠lower bound
   (D4), `|T_α|` ambíguo (banner do `02_`), `T_*` inconsistente (D6).
   **Isso valida a retração:** um olhar externo chegou ao mesmo veredito.
2. **A1/A22 (release inacessível) é falha real nossa** — eu preparei um
   *draft* e passei a URL; drafts são visíveis só ao proprietário.
   **Corrigido nesta rodada:** release publicada com tag
   `auditoria-ddres-gn-2026-11-28` + commit indicado.
3. **A21 (`ERRATA.md`)** — sugestão concreta e barata; **criada**.
4. **A25 (pergunta focal)** — adotamos literalmente:
   > *"Existe na literatura um teorema que transfira lower bounds de
   > princípios finitos de reflexão para as τ-fórmulas dos geradores `g_T`,
   > uniformemente em progressões de reflexão?"*
   Essa é a formulação que enviaremos com P4.5 (busca bibliográfica) e à
   próxima via de auditoria.

## §2. O que está DESATUALIZADO (prova)

As alegações A2/A3/A5/A19 descrevem o **README do commit inicial**
(`84638da`, 20/09/2026):

```
$ git show 84638da:README.md | grep -E "80%|Completo"
| Paper 1 (Barreira) | Completo |
| Paper 2 (Hierarquia) | Completo |
| Tightness (limite otimo) | 80% provado |
```

Esse estado durou **1 dia**: corrigido em `b26aedb` (21/09/2026 —
"Tightness: ABERTO") e o README foi reescrito em `2b67578` (11/10/2026,
após a 1ª crítica externa). O README **atual** (modificado 20/11/2026):

- L3: "**notas exploratórias** + campanha DD_P … **não submetido; não peer
  review**";
- L41–44: "**Resultados fortes deste eixo foram RETRAÍDOS** … a escala
  exponencial `s_P = 2^{c|T_a|n}` (Teorema 4/4.1) … **Não usar como
  resultado**";
- L47–50: formalização com "**2 `sorry`s documentados e permanentes**" +
  seção explícita "O que **NÃO** está formalizado".

**A frase "esqueleto funcional" (A4) não aparece em nenhum commit da
história** (`git log -S "esqueleto funcional"` → vazio).

> **Leitura generosa:** a auditoria provavelmente leu um snapshot antigo
> (fork/cache/primeiro commit). Mantemos a resposta factual sem
> desqualificar o trabalho dela — as §3–§5 continuam valendo como
> confirmação externa das retrações.

## §3. Limitações de escopo da auditoria (declaradas, sem cobrança)

1. **Não auditou a campanha DD_P** — nenhuma menção a `DD_Res ∈ P`,
   lacuna F1, Teorema K, L.1, M.2, N.1, G1, C2, Q2 (as frentes atuais).
   O alvo correto é `krajicek_ddp/AUDITORIA_EXTERNA_DDRES_G-N.md`
   (checklist (a)–(e));
2. **Não executou nada** (sem `lake build`, sem pytest, sem os scripts) —
   por isso "Reprodutibilidade 2/10" e "Lean 1/10" não medem o que existe;
3. A release com o **pacote completo** (103 arquivos, saídas de verificação
   frescas, manifesto SHA-256) resolve os dois pontos acima — agora
   **pública**.

## §4. Resposta às recomendações (§8–§10 da auditoria)

| Recomendação | Decisão |
|---|---|
| §8 Resultado A (família `g_α := g_{T_α}` como **definição**) | ✅ já é nosso programa (δ/𝒢, Espectro de Reflexão) — sem claim de dureza |
| §8 Resultado B (uniformidade efetiva α↦⌜T_α⌝) | 📌 registrado como pergunta técnica em P2 |
| §8 Resultado C (monotonicidade **metateórica**) | ✅ coerente com PR6 (**ABERTO**) |
| §8 Resultado D (tradução **condicional** de lower bounds) | ✅ = nossa ponte L2→L3 **declarada aberta** |
| §9 formulação "geradores ao longo de progressões" | ✅ aceita como moldura do título/prosa |
| §Etapa 1 (sanear + ERRATA + release tag + commit) | ✅ **EXECUTADO nesta rodada** |
| §Etapa 2 (dicionário formal) | 📌 pendência: glossário único (aproveitar `CONTEXTO_COMUM.md`) |
| §Etapa 3 (separar def/lema/teorema/conjectura) | ✅ já é a taxonomia (A)/(P)/(C) + referee |
| §Etapa 4 (caso finito T₀/T₁) | 📌 sugestão registrada — encaixa na linha Q2.4/fonte Σ₁ |
| §Etapa 5 (ordem de formalização Lean) | ✅ ordem compatível com nosso roadmap; **não** promete formalizar T4-6 (retraídos) |
| §Etapa 6 (pergunta focal a revisores) | ✅ **adotada literalmente** (§1.4 acima) |
| §11 checklist | 14/16 ✅ · "nenhum sorry" ✗ (2 permanentes, declarados) · "nenhuma independência vira dureza" ✅ (regra do projeto) |

## §5. Ações executadas nesta rodada (28/11/2026)

1. **`ERRATA.md` criado** (raiz) — ponto único de entrada das correções
   (D1–D6, T4–6, `T_*`, 80%, com datas e commits);
2. **Release publicada com tag** `auditoria-ddres-gn-2026-11-28` +
   `built from commit` nas notes (fecha A1/A22);
3. **README atualizado:** data (12/10 → 28/11) + ponteiro para esta 3ª onda
   + ERRATA na estrutura;
4. **Pergunta focal (A25)** incorporada ao texto de P4.5;
5. **Pendências novas registradas:** glossário (A23), caso finito T₀/T₁
   (A24), fonte exata da conjectura (A18/P4.5).

## §6. Classificação (A)/(P)/(C) desta resposta

- **(A):** referências bibliográficas citadas (Krajíček 2004/2024/2025,
  Beklemishev, Pudlák) — verificação de fonte exata = P4.5;
- **(P):** as verificações git/estado-deste-repo (A2–A26) — reproduzíveis
  com os comandos citados;
- **(C):** nenhuma nova — **nenhuma conjectura foi adicionada** (disciplina
  da avaliação de 12/10: não adicionar conjecturas sem necessidade).

---

*Resposta preparada em 28/11/2026. Padrão: mesmo formato das respostas
11/10 e 12/10 (veredito sumário → correto/desatualizado → ações). A
avaliação original do usuário está reproduzida na conversa de origem; este
doc registra a verificação e a resposta, não a transcrição integral.*
