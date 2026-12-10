# Dicotomia N.2/N.3 via rota D — (C-coord) como hipótese explícita

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — atacar a dicotomia N.2/N.3 via rota D.
**Documentos anteriores:** `c-coord-abertos.md` (§§3.5–3.6, §4.1);
`c-coord-forcing-contraexemplo.md` (§3.6); `H1_colecao_refutacao.md` (§§1–3);
`N1_refutacao_interna_CN_s.md` (§§0, 3–4).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura.

---
## 0. Veredito em uma tabela

| Item | Veredito |
|---|---|
| Thm 1.1 (no-G) sob rota D | **Reparado (P, condicional)** — passo (2) fecha com (C-coord) |
| (C1′) sob rota D | **NÃO decidida (P)** — nem condicionalmente; os dois chifres seguem vivos |
| N.2/N.3 | **(C), inalterados** |
| R-α, R-β | **(C), inalterados** |
| Antecedente da rota D | **Falso em geral (P)** — (C-coord) falha nos quatro quadrantes |

---
## 1. A dicotomia e (C1′) — enunciados exatos

Trabalha-se em `M_0 ⊨ T_S` (`T_PV` + (S1)–(S4)), escopo R1/`q`-total
(N1 §0.1, §5.1). `Taut(α) := ⋀_v (eval(v,α)=1)` é a sentença **fechada**
(big-and interno sobre as `2^{at(α)}` atribuições).

> **Teorema N.1 (P, N1 §3).** `M_0 ⊨ EF ⊢ σ_s ⟺ M_0 ⊨ EF ⊢ Taut(α)`,
> onde `σ_s := δ_{N_s} ∧ ¬τ_{N_s}`.

> **Dicotomia N.2 (P, N1 §4).** Em todo `M_0 ⊨ T_S`, um dos dois:
> **(α)** `M_0 ⊨ EF ⊢ Taut(α)` — `{C_{N_s}}` **tem** refutação EF interna;
> **(β)** `M_0 ⊨ EF ⊬ Taut(α)` — **hipótese (C1′) (C)** — `{C_{N_s}}` **não
> tem** refutação interna (2ª instância genuína de não-compactude).

> **N.3 (C, N1 §4).** Ambos os chifres consistentes com `T_S` ao que tudo
> indica; nenhum decidido. Residuais: **R-α** — construir `M_0 ⊨ T_S` com
> (C1′) (omitting types; ultrapoderes excluídos, I1 A.7/B.2); **R-β** —
> comprimir `π : P ⊢ α` (aberta) para EF, relação com `EF ⊢ Taut(α)`
> **indeterminada** (sem estritude em nenhuma direção).

Decidir a dicotomia = decidir (C1′) — uma pergunta de **provabilidade
interna** de `Taut(α)` por EF em `M_0`. É sobre derivações em `M_0`, não
sobre extensões genéricas `M[G]`.

---
## 2. O que o argumento de H1 precisaria de (C-coord)

O argumento de H1 tem três peças, e só a primeira usa (C-coord):

**Peça 1 — Thm 1.1 (no-G) (H1 §1.2).** Nenhum ultrafiltro `G` em `B(p)`
fechado sob EF, com constantes-1, `ν_G(¬φ)=1` e `ν_G(δ_N → τ_N)=1` para
todo nome `N`. Prova em três passos: (1) `σ := ν_G(p↾r)` falsifica `φ` em
`M[G]`; **(2)** para `i <^{M[G]} m`, `i = ν_G(N)` para nome canônico,
`δ_N` vale ⟹ `ν_G(τ_N)=1` ⟹ `M[G] ⊨ (¬(α)_i) ∈ SAT`; (3) (1)+(2) com
`M[G] ⊨ PV` contradizem G2 Thm 2.1(a′). **O passo (2) é exatamente a
direção ⟹ do "Sentido", i.e., (C-coord)**: de `ν_G(τ_N)=1` extrair um
falsificador **em `M`** com o índice certo (`code(N,q) = ν_G(N)`).
Sem (C-coord), o passo (2) é a lacuna genuína (abertos §3.5, P).

**Peça 2 — Thm 2.1 (H1 §2.2, condicional).** *Se* existe `T_f ⊆ 𝒯`
**finito** com refutação EF interna em `M`, com condições de coleção
`δ_{N_j} → τ_{N_j}` (`j ≤ k`) e **todos** os `N_j` cobertos, então
`EF ⊢ φ` em `M` — contradizendo o item (1). Logo todo `T_f` refutante usa
algum candidato **não-coberto**, e o Cor. 2.2 produz uma autologia real
em índice novo (`i ∉ M`). **A hipótese "existe `T_f` refutante" é a
Q-compactness (H1 §1.3), aberta (C)** — o Thm 1.1 dá só "nenhuma `G`
universal", não "algum `T_f` finito refutado" (non-compactude interna,
referee S1). (C-coord) não diz nada sobre ela.

**Peça 3 — Prop. 3.1 (H1 §3.3, redução).** Fechar a reductio do Teorema 4
corrigido sob `NP=coNP` ⟺ **(A)** provar Q-compactness afirmativa **e** a
extração de contradição do Cor. 2.2 sob p-boundedness/completude (a
refutação é `P`-bounded, `≤ poly(|α|)`, tornando-a objeto de busca do
estudante — **(C)**); **ou (B)** aceitar a alternativa de Q-compactness
(só refutações globais, não-padrões). A extração é independente de
(C-coord): é sobre transformar a autologia em índice novo numa
contradição via estudante `P`-bounded.

---
## 3. Rota D: o que fecha e o que não fecha

> **Teorema D-1 (P, condicional a (C-coord)).** Sob (C-coord) como hipótese
> explícita, o passo (2) do no-G fecha e o **Thm 1.1 vale**: nenhuma `G`
> universal realiza `𝒯`.

*Prova.* É o passo (2) de H1 §1.2 com a inferência
`ν_G(τ_N)=1 ⟹ M[G] ⊨ (¬(α)_{ν_G(N)}) ∈ SAT` suprida pela hipótese; os
passos (1) e (3) não usam (C-coord). ∎

> **Teorema D-2 (P).** Mesmo sob (C-coord), **(C1′) não é decidida**: os
> dois chifres de N.2 permanecem compatíveis com o no-G reparado.

*Prova.* (α) `EF ⊢ Taut(α)` em `M_0` dá, por N.1, `EF ⊢ σ_s` — uma
derivação interna em `M_0`, sem contradição com "nenhuma `G` universal
realiza `𝒯`" (o no-G é sobre extensões genéricas, não sobre derivações
internas). (β) (C1′) — `EF ⊬ Taut(α)` — também não contradiz o no-G:
a ausência de refutação interna de `{C_{N_s}}` não produz nenhuma `G`
realizando `𝒯`. Logo o no-G, mesmo reparado, **não distingue os chifres**.
∎

> **Teorema D-3 (P).** Sob (C-coord), a decisão de (C1′) continua
> dependendo de **dois ingredientes independentes**, ambos abertos:
> (i) **Q-compactness afirmativa** — existe `T_f ⊆ 𝒯` finito com
> refutação EF interna em `M`; (ii) **extração** — da autologia em índice
> novo do Cor. 2.2, uma contradição sob p-boundedness/completude
> (H1 §3.3, ramo (A)). Nenhum dos dois segue de (C-coord): (i) é sobre
> refutabilidade finita interna, (ii) sobre o estudante `P`-bounded —
> objetos de natureza distinta da coordenação de testemunhas.

**Corolário (P).** A rota D **não decide a dicotomia nem
condicionalmente**: ela repara uma de três lacunas (o passo (2)) e deixa
as outras duas intactas. O que ela entrega é o isolamento exato do que
falta: o no-G **não é** o gargalo — Q-compactness e extração são.

---

## 4. O antecedente da rota D é falso em geral — e o que isso deixa

> **Fato (P).** (C-coord) global é **falsa**: falha no não-padrão sob R1
> (Teorema E1), no padrão sob R1 (B-std refutado via (Q-α_k)), no
> não-padrão sob a alternativa-total (E1-alt) e no padrão sob a
> alternativa-total (B-std-alt refutado). Quatro quadrantes, quatro
> refutações.

Consequência honesta: o Teorema D-1 tem **antecedente falso** em sua
forma global — como implicação continua válido, mas não dá informação
incondicional. O valor da rota D não está na forma global, e sim na
forma **local**:

> **Questão (D-loc) (C, nova).** Seja `T_f ⊆ 𝒯` finito com refutação EF
> interna (hipótese de Q-compactness). Vale (C-coord) **restrita aos
> nomes `N_j` que ocorrem em `T_f`** — i.e., para cada um dos finitos
> nomes, o passo (2) fecha? Uma (C-coord) local, para finitos nomes
> fixos, é compatível com todas as refutações conhecidas (que usam nomes
> construídos para evadir, `N_{i₀}` e `N = ⟨a_c⟩`, não nomes arbitrários
> de uma refutação dada).

(D-loc) é a versão utilizável da rota D: se um dia `T_f` for exibido,
basta coordenação nos seus nomes — não no universo. Nenhuma evidência
atual a decide num sentido ou noutro.

---

## 5. R-α e R-β — inalterados

**R-α (C, inalterado).** Construir `M_0 ⊨ T_S` com (C1′) segue a rota N3
(compacidade + Henkin `τ̂` + separação de tamanhos, com o canto χ≡⊤).
A rota D não constrói modelo: o no-G reparado é sobre extensões
genéricas de um `M_0` dado, não sobre a existência de `M_0` com (C1′).
Se D-2 tivesse decidido (C1′) negativamente (i.e., provado
`EF ⊢ Taut(α)`), R-α morreria — não decidiu, logo R-α segue vivo.
N2.3′ (P, condicional a (∗′)): chifre (β) realizável + `ZFC ⊭ G_eff`
no escopo efetivo.

**R-β (C, inalterado).** Comprimir `π` (aberta) para EF, com relação
indeterminada a `EF ⊢ Taut(α)`. (C-coord) não tem bearing (P, por
inspeção): o enunciado de R-β envolve `π`, EF e `Taut(α)` — nenhum
`ν_G`, nenhum `τ_N`, nenhuma coordenação. O mesmo argumento de abertos
§4.3 para E-flex vale aqui.

---

## 6. O que removeria a hipótese (C-coord)

Três coisas, em ordem de proximidade:

1. **(D-loc) para os nomes de um `T_f` dado** — a versão local (§4). É
   a única forma da hipótese que ainda pode ser verdadeira; decidí-la
   exige primeiro exibir (ou assumir) `T_f`.
2. **Q-compactness afirmativa** — exibir `T_f ⊆ 𝒯` finito com refutação
   EF interna. Sem ela, nem D-1 nem D-loc tocam (C1′).
3. **Extração** — do Cor. 2.2 (autologia em índice novo) à contradição
   sob p-boundedness/completude (H1 §3.3, ramo (A)).

Alternativa estrutural: **reestruturar H1 para evitar o passo (2)** —
outra semente, ou outro argumento para `(¬(α)_i) ∈ SAT` em `M[G]` que
não precise de testemunha em `M` com o índice certo. Nenhuma rota
visível hoje (C).

---

## 7. Referee curto

| Objeção | Resposta |
|---|---|
| "Se o no-G vale sob rota D, (C1′) não segue por N.1 + Cor. 1.2?" | Não (P): Cor. 1.2 diz que alguma condição de `𝒯` falha por `G` — não dá refutação interna de `{C_{N_s}}` nem prova de `Taut(α)`. A ponte é o Thm 2.1, condicional a `T_f`. |
| "D-1 com antecedente falso é vazio — por que registrar?" | A implicação isola o gargalo (P): mostra que o passo (2) não é o bloqueio — Q-compactness e extração são. E (D-loc) preserva o conteúdo utilizável. |
| "A extração do Cor. 2.2 não é o próprio (C1′)?" | Não (P): o Cor. 2.2 dá autologia de `(α)_i` em índice **novo**; (C1′) é sobre `Taut(α)` (a tautologia fechada de `α`). Objetos distintos. |

---

## 8. Fontes

`c-coord-abertos.md` §§3.5–3.6, §4.1; `c-coord-forcing-contraexemplo.md`
§3.6; `H1_colecao_refutacao.md` §§1–3 (Thm 1.1, Thm 2.1, Cor. 2.2,
Prop. 3.1); `N1_refutacao_interna_CN_s.md` §§0, 3–4 (N.1, N.2, N.3,
R-α, R-β); `c-coord-rota-e.md` §8 (E-flex, E1); `c-coord-q-alfa-k.md`
(B-std refutado); `c-coord-b-std-alt.md` (B-std-alt refutado).
