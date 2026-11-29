# Paper para Overleaf — `paper_overleaf/main.tex`

**Título:** *Disjunção viável para resolução em tempo linear: o algoritmo de
projeção e a eliminação do enfraquecimento*
**Idioma:** português · **Compilador:** pdfLaTeX (padrão do Overleaf) ·
**Arquivo único:** não requer `.bib` nem figuras externas.

## Como subir no Overleaf (2 formas)

**Forma A — arquivo único (mais simples):**
1. Overleaf → **New Project → Blank Project**;
2. apague o `main.tex` de exemplo e cole o conteúdo do nosso
   `paper_overleaf/main.tex`;
3. deixe o compilador em **pdfLaTeX** (Menu → Compiler) e **Recompile**.

**Forma B — zip:**
1. selecione `main.tex` (só ele) e zippe;
2. Overleaf → **New Project → Upload Project** → escolha o zip.

> O `babel` com opção `portuguese` e os acentos UTF-8 compilam direto no
> pdfLaTeX do Overleaf; nenhum pacote exótico é usado
> (`amsmath`, `amssymb`, `amsthm`, `geometry`, `hyperref`, `babel`).

## O que o paper contém (e o que ele NÃO é)

- **Resultados (P):** Lema 4.1 (recorte/enfraquecimento, com função
  representante `r(·)`), Lema 4.2 (pureza), **Teorema 4.3
  (`DD_Res ∈ P`, custo `O(‖Π‖+‖Λ‖)` sem fator `m`, sub-prova ≤ `|Π|`)**,
  Corolário 4.4 (`D_Res ∈ P`), FDP com `p(t)=t`.
- **Verificação computacional:** 3.000/3.000 instâncias do algoritmo de
  projeção + fuzz independente 26.300 provas / 0 falhas
  (seed 20261128, SHA-256 `3dacd76d…`).
- **Escopo honesto (§7):** não é peer review; não há lower bound; não se
  afirma `P ≠ NP`; `DD_P` geral segue aberto; `Res(k)` não está provado;
  auditoria externa 2ª via pendente.
- **Referências:** só fontes verificadas no dossiê
  (`C_disjuncao_viavel.md` §9): Kra25, K19, K97, Gar24, Pap26, Pud03,
  Rud97, AM20.

## Rastreabilidade

Cada resultado do paper aponta para o fonte no repositório:
`krajicek_ddp/C_disjuncao_viavel.md` (§2.2 recorte, §2.3 pureza +
teorema, §7 experimentos) · `fuzz_independente_lema41_teorema43_results.json`
· `krajicek_ddp/AUDITORIA_EXTERNA_DDRES_G-N.md` (auditoria 1ª via) ·
`INDICE.md` (índice canônico).
