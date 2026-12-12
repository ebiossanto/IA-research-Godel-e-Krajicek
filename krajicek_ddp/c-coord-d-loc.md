# (D-loc) — a coordenação local

**Data:** 10/12/2026
**Decisão:** Euzébio, 10/12/2026 — "faça os proximos passos abertos".
**Documentos anteriores:** `c-coord-dicotomia-rota-d.md` (§4, §6 — formulação de (D-loc));
`c-coord-q-w.md` (§6.3 — (D-loc) vacua para o `T_f` de (Q-W)).
**Classificação:** (A) = fonte/autor; (P) = próprio; (C) = conjectura.

---

## 0. Veredito em uma tabela

| Item | Veredito |
|---|---|
| (D-loc) em geral | **T_f-dependente (P)** — vale para alguns `T_f` refutantes, falha para outros |
| Instância positiva não-vacua | **SIM (P)** — `T_f^⊤` com o nome constante `N_⊤`, §2 |
| Contraexemplo local | **SIM (P)** — `T_f'` com `N_{i₀}`, §3 |
| (D-loc) como reparo do passo (2) | **Não disponível na forma necessária (P)** — os nomes que o passo (2) precisa são os ruins, §4 |
| N.2/N.3 | **(C), inalterada** |

---

## 1. Enunciado preciso

> **Definição (D-loc).** Seja `T_f ⊆ 𝒯` finito com refutação EF interna
> (`[⋀T_f] = 0`). (D-loc) para `T_f` é: para cada nome `N` que ocorre em
> `T_f`, vale (C-coord) restrita a `N` — i.e., para todo `G` universal,
> `(ν_G(δ_N) = 1 ∧ ν_G(τ_N) = 1) ⟹ ∃q ∈ M` (q codifica atribuição
> `∧ Fals(q, (α)_{code(N,q)}) = 1 ∧ code(N,q) = ν_G(N)`).

> **Teorema (critério, P).** Sob R1, (D-loc) para `T_f` ⟺ para todo nome
> `N` em `T_f`, `W_N = ∅` ou `W_N ⊇ S_N^univ`.

*Prova.* Por definição, (D-loc) é a conjunção de (C-coord) sobre os nomes
de `T_f`. Pelo lema de cobertura (`c-coord-forcing-contraexemplo.md`
§3.6), (C-coord)^tot para `N` ⟺ `W_N = ∅` ou `W_N ⊇ S_N^univ`. ∎

O critério reduz (D-loc) a cobertura dos nomes — uma pergunta por nome.
A vacuidade do `T_f` de (Q-W) é o caso `W_{N_s} = ∅`.

---

## 2. Instância positiva não-vacua: o nome constante

> **Teorema (P).** Seja `N_⊤ := ⟨⊤⟩` (um só circuito, constante 1) e
> `T_f^⊤ := {δ_{N_s} → τ_{N_s}, δ_{N_⊤} → τ_{N_⊤}}`. Então `T_f^⊤` é
> refutante e (D-loc) vale para `T_f^⊤` — e vale não-vacuamente.

*Prova.* Em quatro passos.

1. `code(N_⊤, v) = 1` para todo `v`. Logo `δ_{N_⊤} ≡ 1` (`[δ] = 1`, pois
   `1 < m` por M.0) e `S^univ_{N_⊤} = {1}` (`ν_G(⊤) = 1` para todo `G`).
2. `W_{N_⊤} = {1}`: o código é sempre 1, e por (S4) existe `q ∈ M_0`
   com `Fals(q, (α)_1) = 1`; nenhum outro índice é testemunhado. Logo
   `W ⊇ S^univ` (igualdade), e (C-coord)^tot vale para `N_⊤` pelo
   critério.
3. `T_f^⊤` é refutante: `[δ_{N_s} → τ_{N_s}] = 0` (Q-W), logo
   `[⋀T_f^⊤] = 0`. (D-loc) vale: `N_s` é vacuo (`ν_G(τ_{N_s}) = 0`
   para todo `G`, M.2) e `N_⊤` pelo passo 2.
4. Não-vacuidade: o antecedente dispara para `N_⊤`. Como
   `[τ_{N_⊤}] = 1` (`W ≠ ∅`), o filtro gerado por `{τ_{N_⊤}}` é
   próprio e estende-se a `G` universal com `ν_G(τ_{N_⊤}) = 1` — o
   mesmo padrão de E-flex §8.3 (semente padrão-finita consistente,
   Claims 1–2 de [Kra98, §4]); e `ν_G(δ_{N_⊤}) = 1` sempre. ∎

*Observação (P).* Sob a alternativa-total com leitura L, (C-coord)
também vale para `N_⊤`: `ν_G(τ_{N_⊤}) = 1` significa que algum disjunto
dispara sob `ν_G`, e o `q` desse disjunto tem `code(N_⊤, q) = 1 =
ν_G(N_⊤)` automaticamente.

---

## 3. Contraexemplo local

> **Teorema (P).** Seja `T_f' := {δ_{N_s} → τ_{N_s},
> δ_{N_{i₀}} → τ_{N_{i₀}}}` (no modelo de rota-e). Então `T_f'` é
> refutante e (D-loc) **falha** para `T_f'`.

*Prova.* Refutante pelo mesmo motivo do §2 (a condição de `N_s`).
(D-loc) exigiria (C-coord) para `N_{i₀}`, que falha: Teorema E1 (sob
R1) e E1-alt (sob a alternativa-total). ∎

---

## 4. O que isso significa

- **(D-loc) não é uma pergunta sim/não** — é parametrizada por `T_f`,
  com critério exato (cobertura dos nomes). Os dois lados têm
  testemunhas (P): `T_f^⊤` vale não-vacuamente, `T_f'` falha.
- **O reparo do passo (2) continua indisponível na forma necessária
  (P).** O passo (2) precisa de coordenação para os nomes canônicos
  que realizam `i = ν_G(N)` arbitrário — e esses são os nomes ruins
  (`N_{i₀}`) ou abertos: para `T_f ∋ N_id`, (D-loc) ⟺ cobertura de
  `N_id`, **(C) aberta** — a questão Φ para `N_id`, mesma obstrução de
  sobreposição do B-std.
- **A instância positiva é degenerada (P).** `N_⊤` realiza só o índice
  1. Mostra que (D-loc) pode valer não-vacuamente, mas não carrega o
  passo (2): fechar (D-loc) para `T_f^⊤` não diz nada sobre os nomes
  canônicos.
- **N.2/N.3 (C), inalterada.** Próximos passos: R-β; Ambiguidades 9 e
  11; decisão (K1)/(K3), de Euzébio.

---

## 5. Referee hostil curto

| # | Objeção | Resposta |
|---|---|---|
| H-D1 | "`N_⊤` é um nome degenerado — constantes não deveriam contar como nomes." | Nomes são tuplas de circuitos; nada no dossiê exclui constantes (P). E a degenerescência é o ponto: ela isola exatamente o que faz (D-loc) valer — cobertura trivial por suporte vazio. |
| H-D2 | "Se (D-loc) vale para `T_f^⊤`, o passo (2) não fecha para esse `T_f`?" | O passo (2) é sobre nomes canônicos com `ν_G(N) = i` arbitrário (P). `T_f^⊤` não contém tais nomes; fechar (D-loc) para `T_f^⊤` não diz nada sobre eles. |
| H-D3 | "O antecedente disparar para `N_⊤` depende da extensão por filtro — e se `G` não for universal?" | O padrão é o de E-flex §8.3 (P): semente padrão-finita consistente estende-se a `G` universal por Claims 1–2 de [Kra98, §4]. `{τ_{N_⊤}}` é um singleton. |
| H-D4 | "A cobertura de `N_⊤` usa (S4) — e se (S4) não der falsificador em `M_0`?" | (S4) é axioma de S em `M_0` (P): cada disjunto é falsificável por atribuição em `M_0`. O lema da transferência só estende isso a `M[G]`. |

---

## 6. Fontes

`c-coord-dicotomia-rota-d.md` §4 (formulação de (D-loc));
`c-coord-q-w.md` §6.3 ((D-loc) vacua para o `T_f` de (Q-W));
`c-coord-forcing-contraexemplo.md` §3.6 (lema de cobertura);
`c-coord-rota-e.md` §2, §8 (`N_{i₀}`, E-W, E-flex, E1);
`c-coord-b-std-alt.md` (E1-alt); `c-coord-q-reach.md` (`N_id`,
`S^univ = {i < m}`); `c-coord-abertos.md` §2 (redução B-std, caso
disjunto).
