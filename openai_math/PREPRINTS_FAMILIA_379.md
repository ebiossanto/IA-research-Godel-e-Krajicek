# PREPRINTS FAMÍLIA 379 (openai/math) — Análise de pertinência e parecer de fidelidade

**Data:** 09/12/2026 · **Solicitante:** análise do `preprints/Euclidean-geometry-in-the-
asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf` (github.com/openai/math).
**Classificação geral:** **(A)-nc** — preprints OpenAI **sem peer review**, verificados aqui
por leitura adversarial de PDFs, READMEs, escopo formal (`lean/docs/379.md`) e arquivos Lean de
entrada. **Nada é adotado como resultado estabelecido.**

---

## 0. Proveniência e evidências (tudo baixado, nada de segunda mão)

| Arquivo local (`openai_math/preprints/`) | Origem | sha256 (16) |
|---|---|---|
| `euc_paper.pdf` (86 pp, 24/11/2026) | raw.githubusercontent `…/preprints/Euclidean-geometry…/paper.pdf` | `7800F8D812FEFB03…` |
| `perm_paper.pdf` (80 pp) + `perm_README.md` | `…/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent…` | `A7BAB8A78DFE73C3…` |
| `valiant_paper.pdf` (21 pp) + README | `…/Paths-trees-and-grids-separate-Valiants-hierarchy…` | `5FB87FE08ABA63AF…` |
| `vpvnp_paper.pdf` + README | `…/VP-and-VNP-are-different-November-23-2026` | `A5C07D8591D5D5CD…` |
| `doc379.md` (escopo formal), `ClassSeparation.lean`, `Separation.lean`, `Hierarchy_Strict.lean`, `SpectralFlatLaw.lean` | `github.com/openai/math` `lean/` | ver saída de hash |

Textos extraídos: `euc_*.txt` (in-place), `perm_paper.txt`, `valiant_paper.txt`.

## 1. Veredito de pertinência (resposta direta)

**SIM, pertinente — com escopo preciso.** O PDF pedido não toca em proof complexity, Gödel ou
Krajíček (varredura: `Frege` 0x, `Kraj` 0x, `bounded arithmetic` 0x), **mas é o paper-base de uma
família de 7 manuscripts cujos dois principais resultados estão exatamente no nosso eixo
GCT/circuitos aritméticos** (`L-gct-*`):

| Artefato | Pertinência p/ o projeto | Por quê |
|---|---|---|
| **euc** (o PDF pedido) | **MÉDIA-ALTA** (motor teórico) | Framework (espectro assintótico de Strassen + preços geométricos) que **gera** os lower bounds dos irmãos; sem ele os irmãos não existem |
| **valiant** (`Paths, trees and grids…`) | **ALTA** | Claim de **VP≠VNP** + hierarquia VF⊊VBP⊊VP⊊VNP — o objeto central da complexidade algébrica (mesma família de alvos `L-gct-*` do pequalnp) |
| **perm** (`Circuit lower bounds for Hamiltonian cycle and the permanent`) | **ALTA** | Lower bounds de **circuito para o permanente** (e p/ HCN) — prior art e contexto direto do `L-gct-026` (nossa fonte `openai/math` #108 confirmada) |
| **vpvnp** (23/11) | BAIXA (subsumida) | O próprio README declara: *"The November 24 preprints in family 379 … subsume the results of this preprint"* |
| **doc379.md** (escopo formal) | **ALTA** (metodologia) | Delimita **formalizado × não formalizado** = modelo do nosso §A.3 de auditoria `DD_Res` |

**Efeito nas nossas claims: NENHUM.** VP≠VNP **não** implica P≠NP, **não** fecha a ponte
L2→L3, **não** toca `DD_P`/`DD_Res`, **não** resolve `L-clb-036`. Registrado para nunca ser
lido como tal.

## 2. O que o paper pedido (euc) demonstra

- **Theorem 1.1 (Euclidean prices):** para qualquer corpo k e espaço de Hilbert real K, existe
  atribuição compatível H(T;x) de custos a tensores com índices em K: (1) fio binário entre u,v
  custa ‖u−v‖; H(∆_S(q)) = largura média do casco convexo de S × log₂q; (2) para cada S existe
  ponto espectral F_S com H = W(S)·log₂F_S(T); (3) o custo depende só das distâncias ‖xᵢ−xⱼ‖ e
  é homogêneo de grau 1.
- Aplicações (via papers irmãos): lower bound de multiplicação de matrizes e **limite
  exponencial para famílias sunflower-free** (petala fixa).
- Seções III "Descent and contradiction" (port graphs, identidades de fio fixo, compressão de
  rede de fios, argumento diagonal) = técnica de lower bound.
- Formalização parcial: `lean/OAI/LinearAlgebra/SpectralBooks/SpectralFlatLaw.lean#L98-L104`
  (mean width em chart Euclidiano convexo em espaço CAT(0)); **extensão a Hilbert
  infinito-dimensional não formalizada** (doc379 §Scope).

## 3. Claims dos irmãos (verbatim, atribuídos — não adotados)

**valiant (24/11):** "We prove that VP≠VNP over every field. Our witness is the state sum on an
n×n square grid… requires arithmetic circuits of size n^Ω((log n)^{1/12})… All three lower
bounds hold in degree-component border complexity." + VF⊊VBP⊊VP⊊VNP.

**perm (24/11):** Theorem 1.1: "There is an absolute constant c>0 such that, for each
characteristic χ (including zero), … the degree-component border size L^[N]_F(HC_N) ≥
exp(c(log N)²/(log log N)²). The same bound holds for Per_N if χ≠2." Justificativa da exclusão
(verbatim): *"The exception for the permanent is necessary. In characteristic two all
permutation signs equal one, so the permanent coincides with the determinant."*
→ **explicação char-2 = perm≡det: (A)** (elementar e auto-atribuída pelo paper).

**Posicionamento GCT (verbatim do related work de perm):** Mignon–Ressayre (limite quadrático,
char 0), Cai–Chen–Li, Mulmuley–Sohoni GCT I — **cadeia de prior art da complexidade
determinantal do permanente** que contextualiza o #108/`L-gct-026` (cúbico).

## 4. Parecer de fidelidade — **resolve o item O4** da varredura 27/11

O `fidelity-table.csv` (MathVet) **não cobre a família 379** (fora da revisão = "upstream
drift"). Parecer próprio, por leitura de `lean/docs/379.md` + arquivos de entrada:

| Claim (family 379) | Formalizado no Lean? | Evidência |
|---|---|---|
| VP≠VNP (classes exatas, todo corpo) | **SIM** | `VPVNP/ClassSeparation.lean` → `Standalone.vp_ne_vnp` (wrapper sem `sorry`/`axiom`; delega a `vp_ne_vnp_of_uniform_P`); config `ComparatorChallenges/VPVNP.json` |
| VF⊊VBP⊊VP⊊VNP (exatas) | **SIM** | `Hierarchy/Strict.lean` `strict_inclusions` |
| Lower bound uniforme exato ∀C∃N: n^C < size(P n) + Cor. 1.2 (HC todo corpo; Per se χ≠2) | **SIM** | `VPVNP/Separation.lean` `separation_lower_bound`/`corollary12` |
| Bound **quantitativo** exp(c(log N)²/(loglog N)²) (borda, coeficientes aproximados) | **NÃO** | doc379: *"remains unformalized"* |
| Grid n^Ω((log n)^{1/12}) explícito | **NÃO** | doc379: *"remains unformalized"* |
| Mean width em Hilbert infinito; ω=9/4 piso n^{9/4}/2; sunflower B_r^k; divisão/raiz; lower bound DFT Ω(Jn√log n) | **NÃO** | doc379 §Scope |

**Veredito O4: fidelidade = PARCIAL** — qualitativa (separação + hierarquia + limites
superpolinomiais uniformes exatos) formalizada e conferida; **quantitativa dos papers = não
formalizada**. Limitações do parecer: **não compilamos** o repo deles (`lake build` próprio);
conferimos existência/estatementos dos arquivos de entrada, ausência de `sorry`/`axiom` neles e
consistência com o escopo declarado. Reavaliar quando o MathVet cobrir (ação A3).

## 5. Cruzamentos que evoluem o trabalho

1. **`L-gct-026` ganha prior art datado** (A)-nc: #108 (cubic perm-det, 24/09/2026) →
   cadeia Mignon–Ressayre 2004 (quadrático, exato, char 0) → Cai–Chen–Li → GCT (Mulmuley–Sohoni).
   O paper `perm` agora fornece **também** lower bound de circuito aritmético do permanente
   (borda, fora de car. 2) — medidor diferente do #108 (complexidade determinantal), **não
   substitui nem confirma** o `L-gct-026`; é contexto da mesma família.
2. **Char-2 = perm≡det** explica por que qualquer claim de lower bound do permanente via
   determinantes **precisa** excluir car. 2 — leitura útil p/ nosso `L-gct-026` (sobre ℂ: ok).
3. **O4 da varredura 27/11 → RESPONDIDO** (acima) — cross-ref adicionado naquela linha.
4. **Metodologia**: family 379 usa exatamente nosso padrão — *scope doc declarando o que NÃO
   está formalizado* + Comparator challenge. Reforça o modelo do dossiê §A.3 (auditoria
   `DD_Res`) — sem alteração no dossiê (sob auditoria externa).
5. **Família 380** (24/11, mesma leva): *Strongly polynomial LP* (não-decisão de Smale) +
   *Superpolynomial graph diameter of simple polytopes* (refuta Hirsch polinomial) — contexto
   (A) p/ a linha **polytopes ↔ extension complexity ↔ cutting planes** (ponte conhecida com
   proof complexity; só contexto, nenhum claim nosso).
6. **#378 ETH falso** (26/10, grupo Impagliazzo–Paturi–Williams examinando, `history.md`
   26/10) segue como monitoramento — não resolve `L-clb-036` (já registrado).

## 6. Auto-auditoria (referee hostile)

| # | Objeção | Resposta/veredito |
|---|---|---|
| R1 | "Pertinência é stretch — o PDF não fala de proof complexity" | Veredito acima é **explícito e limitado**: euc = motor; pertinência real está nos irmãos; §1 tabela com escopo por artefato |
| R2 | "Você provou que o Lean deles compila?" | **Não.** Nunca afirmado; §4 declara não-compilação e o que foi de fato conferido (arquivos, ausência de sorry/axiom, escopo) |
| R3 | Classificar como (A)? | **(A)-nc** — preprint sem peer review, autor anônimo ("OpenAI"), checker próprio deles; mesma regra do MAPA §1 |
| R4 | Citar "We prove VP≠VNP" = adotar? | Todas as claims ficam **atribuídas** ("claim de", "diz o paper"); §1 reforça que não fecha nada nosso |
| R5 | O parecer de fidelidade pode divergir do MathVet? | Sim — marcado como **parecer próprio, reavaliável** (A3); §4 tabela separa formalizado/não-formalizado com fonte doc379 |
| R6 | Dossiê/`DDP.lean`/`C_disjuncao` tocados? | **Nenhum** — só docs novos + cross-ref no O4 da varredura; `lean4/` intocado |
| R7 | Evidências suficientes? | 15 arquivos com sha256 (§0), textos extraídos, URLs raw citadas |

## 7. Ações

| # | Ação | Class. | Prior. |
|---|---|---|---|
| A1 | Indexar este documento no `INDICE.md` | — | FEITO |
| A2 | Marcar O4 (varredura 27/11) como respondido com cross-ref | (P) | FEITO |
| A3 | Reavaliar fidelidade quando o MathVet cobrir a family 379 | — | MÉDIA |
| A4 | Monitorar desfecho: peer review / contestação pública de VP≠VNP (é claim de 50 anos) | — | **ALTA** |
| A5 | Opcional: ler `An exponential bound for sunflowers` + `matrix multiplication 9/4` (irmãos da família) | (A)-nc | BAIXA |
| A6 | Manter afastamento P vs NP em toda citação desta família | — | PERMANENTE |

*Fontes: github.com/openai/math `preprints/` (4 READMEs + 4 PDFs) · `lean/docs/379.md` ·
`lean/OAI/…` (3 arquivos de entrada) · `history.md` · `fidelity-table.csv` ·
`lean_formalization.yaml` (config `VPVNP.json`). Consultado em 09/12/2026.*
