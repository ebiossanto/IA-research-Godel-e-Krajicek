# -*- coding: utf-8 -*-
r"""
fuzz_independente_lema41_teorema43.py — Fuzz INDEPENDENTE do Lema 4.1 e do Teorema 4.3
======================================================================================

Propósito
--------
Verificação **computacional independente** (fuzzing) de dois resultados de
`krajicek_ddp/C_disjuncao_viavel.md` §2.2–§2.3:

  * **Lema 4.1 (recorte):** de uma refutação π com resolução *e*
    enfraquecimento, obter cláusulas E_i ⊆ D_i formando uma derivação
    **pura** (sem enfraquecimento) terminando em E_s = ⊥;
  * **Teorema 4.3 (projeção / `DD_Res ∈ P`):** devolver um lado i* com uma
    sub-refutação pura de Λ_{i*} com no máximo |π| linhas.

Motivação — auditoria externa de 28/11/2026 (+ revisão de 29/11)
--------------------------------------------------------------
A auditoria independente do pacote de auditoria gerou provas aleatórias com
enfraquecimento livre, reuso (DAG) e resolventes tautológicos (26.300 provas,
três rodadas) e reportou:
  (i)  o passo (3) do Teorema 4.3 pressupõe que a última linha se justifique
       por resolução, mas ela pode ser **cópia** de uma linha anterior
       (~2% das provas) — é preciso seguir a cadeia de reaproveitamento até
       uma linha real ou um axioma;
  (ii) o custo declarado no Lema 4.1(c) superestima: no modelo RAM com
       conjuntos-hash o total é linear em |Π| em literais (medido ≤ 2,5).
A **revisão de 29/11/2026** (`C_disjuncao_viavel.md` §2.2–§2.3, pós-
auditoria) adotou: função **representante r(·)** (o fix de (i), formalizado)
e cota **`O(‖Π‖+‖Λ‖)`** com `‖Π‖ := Σ(|D_i|+1)` (resolve (ii)); o enunciado
agora declara `custo ≤ 2‖Π‖` — verificado neste fuzz como
**asserção explícita** (além das medições ops/literais).
Este script **reproduz esses achados de forma independente** e verifica,
em TODA prova gerada, os invariantes (a)–(e) do contrato da auditoria.

Independência (o que NÃO reutiliza)
-----------------------------------
Escrito do zero a partir da especificação (§2.2–§2.3), deliberadamente
diferente de `krajicek_ddp/experimentos_disjuncao.py`:

  * codificação de literal: **inteiro sinalado** (+v / −v) — o experimento
    principal usa `2*var + sign`;
  * estrutura de passos **explícita** (`axiom | resolve | weaken | copy`)
    com ponteiros de pais — o experimento principal usa pares `(order, refs)`;
  * gerador de prova **próprio**: saturação livre com enfraquecimento/cópias/
    resolventes tautológicos, com **replante exato** como fallback que
    garante ⊥ (injeções que preservam a derivabilidade: enfraquecimento
    "no-op" com literal já presente, cópias de ponteiro, cópia final);
  * fecho de resolução (Davis–Putnam) próprio para a refutação-base.

Invariantes verificados em TODA prova
-------------------------------------
  (v0) a prova ORIGINAL é válida: cada resolvente reconferido, cada
       enfraquecimento com pai ⊆ filho, cada cópia igual ao pai, folhas ∈ Λ,
       última linha = ⊥, pais sempre anteriores;
  (a)  E_i ⊆ D_i para toda linha (Lema 4.1(a));
  (c)  |E_i| ≤ |D_i| (Lema 4.1(c));
  (b)  E_s = ⊥;
  (d)  cadeia do passo (3): seguida até resolução/axioma (o "fix" da
       auditoria); a variante INGÊNUA (assumir just[s] = resolução) roda ao
       lado e é CONTADA — deve falhar nas provas com cópia final;
  (e)  sub-refutação: toda linha acessível (pelo grafo das justificativas
       E) pura sobre um único X_{i*}; toda folha ∈ Λ_{i*}; nenhuma
       inferência de enfraquecimento; cada resolvente reconferido;
       nº de linhas (deduplicadas) ≤ |π|; i* ∈ lados-insatisfatíveis
       (e i* = lado único quando o insatisfatível é único);
  custo do recorte instrumentado: operações sobre literais / literais de Λ
  e / linha — para confrontar a medição ≤ 2,5 da auditoria.

Classificação: **(P)** — método de verificação; nenhum claim matemático novo.
Nível Ten-Proofs: **N2** (verificação de máquina) dos invariantes acima;
NÃO formaliza o Teorema 4.3 (que é prova escrita) e não substitui a
auditoria externa (N4).

Uso
---
    python fuzz_independente_lema41_teorema43.py                    # 26.300 provas (3 rodadas)
    python fuzz_independente_lema41_teorema43.py --rounds 300,100,20  # smoke rápido
    python fuzz_independente_lema41_teorema43.py --seed 1 --rounds 2000,500,50

Saída: `fuzz_independente_lema41_teorema43_results.json` (envelope padrão
do projeto, com SHA-256) na mesma pasta. Exit 0 = zero falhas; 1 = há
falha (até 5 provas desserializadas em `falhas` para depuração);
2 = falha na sanidade inicial.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

VERSAO = "1.0.0"
SEED_PADRAO = 20261128
ROUNDS_PADRAO = [20000, 6000, 300]          # espelha as 26.300 provas da auditoria
CAP_LINHA = 16                               # teto de tamanho de cláusula no gerador
MAX_DUMP_FALHAS = 5


# ----------------------------------------------------------------------
# Literais e lados (codificação própria: inteiro sinalado)
# ----------------------------------------------------------------------
def flip(l: int) -> int:
    return -l


def eh_taut(cl) -> bool:
    return any(-l in cl for l in cl)


def lados_de(cl, var_lado, _cache=None):
    if _cache is not None:
        got = _cache.get(cl)
        if got is not None:
            return got
    res = {var_lado[abs(l)] for l in cl}
    if _cache is not None:
        _cache[cl] = res
    return res


# ----------------------------------------------------------------------
# Fecho de resolução próprio (Davis–Putnam) — refutação-base
# Representação interna em BITMASK (1 palavra por cláusula; ≤ 2*maxvar+1
# bits): and/or nativos substituem frozenset+eh_taut no laço quente —
# mesma semântica, ~20× mais rápido (instâncias ≤ 7 vars).
# ----------------------------------------------------------------------
def _c2m(cl):
    m = 0
    for l in cl:
        m |= 1 << (2 * abs(l) + (1 if l < 0 else 0))
    return m


def _m2c(mask, maxvar):
    s = set()
    for v in range(1, maxvar + 1):
        b = 2 * v
        if (mask >> b) & 1:
            s.add(v)
        if (mask >> (b + 1)) & 1:
            s.add(-v)
    return frozenset(s)


def _taut_mask(mask, maxvar):
    # bit 2v de (mask & mask>>1) = m[2v] & m[2v+1] (par positivo+negado).
    # Máscara de bits pares gerada ATÉ 2*maxvar (a constante 0x55555555 só
    # cobriria vars ≤ 15 — correção do referee r1).
    pares = ((1 << (2 * maxvar + 2)) - 1) // 3   # bits pares 0..2*maxvar
    return (mask & (mask >> 1) & pares) != 0


def dp_refutation(clauses, min_resolve=6, budget=40000):
    """Fecha resolução pura sobre `clauses` (sem tautológicos, sem
    enfraquecimento). Devolve (passos, n_resolucoes) ou (None, 0).
    Cada passo: {'k': 'axiom'|'resolve', 'c': frozenset, 'p': tuple|None,
    'l': literal|None}. Para na primeira cláusula vazia."""
    if not clauses:
        return None, 0
    maxvar = max((abs(l) for cl in clauses for l in cl), default=0)
    steps = []                       # tuplas (kind, mask, parents, lit_bit)
    seen = set()
    by_bit = {}

    def push(kind, cm, p=None, lb=None):
        steps.append((kind, cm, p, lb))
        seen.add(cm)
        if cm:                       # índice por bit (⊥ não precisa)
            b = cm
            while b:
                low = b & -b
                by_bit.setdefault(low.bit_length() - 1, []).append(
                    len(steps) - 1)
                b ^= low

    for cl in clauses:
        cm = _c2m(cl)
        if cm in seen or _taut_mask(cm, maxvar):
            continue
        push("axiom", cm)

    nres = 0
    qi = 0
    while qi < len(steps) and len(steps) < budget:
        i = qi
        qi += 1
        kind, ci, _, _ = steps[i]
        # varre bits de ci; para cada bit b, parceiros têm bit b^1
        b = ci
        while b:
            low = b & -b
            bit = low.bit_length() - 1
            for j in by_bit.get(bit ^ 1, []):
                if j == i:
                    continue
                cj = steps[j][1]
                # (ci \ {l}) ∪ (cj \ {¬l}): remove low de ci e o bit
                # complementar (bit^1) de cj
                res = (ci & ~low) | (cj & ~(1 << (bit ^ 1)))
                if res in seen or _taut_mask(res, maxvar):
                    continue
                nres += 1
                push("resolve", res, p=(i, j), lb=bit)
                if res == 0:
                    steps_out = []
                    for (k, cm, p, lb) in steps:
                        if lb is None:
                            lval = None
                        else:
                            lval = (lb // 2 if lb % 2 == 0
                                    else -(lb // 2))
                        steps_out.append({"k": k, "c": _m2c(cm, maxvar),
                                           "p": p, "l": lval})
                    return steps_out, nres
            b ^= low
    return None, nres


# ----------------------------------------------------------------------
# Instância: lado 0 insatisfatível (com refutação "longa o bastante"),
# demais lados satisfatíveis POR CONSTRUÇÃO (planted assignment) — a
# verificação de satisfatibilidade é O(#cláusulas) via atribuição, sem
# fecho de resolução (evita closure SAT ~2k cláusulas = o gargalo de CPU).
# ----------------------------------------------------------------------
def gerar_instancia(rng, min_resolve=6, tentativas=600):
    for tent in range(tentativas):
        m = rng.choice([2, 3])
        v0 = rng.randint(4, 5)
        sizes = [v0] + [rng.randint(3, 4) for _ in range(m - 1)]
        blocos, off = [], 1
        for sz in sizes:
            blocos.append(list(range(off, off + sz)))
            off += sz
        var_lado = {}
        for s, bloco in enumerate(blocos):
            for v in bloco:
                var_lado[v] = s

        # lado 0: aleatório; precisa ser insatisfatível com prova "longa"
        # (nres ≥ min_resolve). budget=150: instâncias SAT (ou UNSAT com
        # fecho enorme) são rejeitadas BARATO — não precisa fechar o fecho
        # completo só para descartar.
        cls0 = []
        for _ in range(v0 + rng.randint(2, 5)):
            w = rng.randint(1, 3)
            vs = rng.sample(blocos[0], min(w, len(blocos[0])))
            cl = frozenset(v if rng.random() < 0.5 else -v for v in vs)
            if not eh_taut(cl):
                cls0.append(cl)
        dp, nres = dp_refutation(cls0, min_resolve=min_resolve, budget=150)
        if dp is None or nres < min_resolve:
            if tent > 400:
                min_resolve = max(3, min_resolve - 1)
            continue

        # demais lados: planted assignment -> satisfatível por construção;
        # verificação inline (uma passada pelas cláusulas) — sem DP
        cls_todos = [cls0] + [[] for _ in range(m - 1)]
        ok_lados = True
        for s in range(1, m):
            apos = {v: rng.random() < 0.5 for v in blocos[s]}
            for _ in range(rng.randint(3, 6)):
                w = rng.randint(1, 3)
                vs = rng.sample(blocos[s], min(w, len(blocos[s])))
                lits = []
                for v in vs:
                    pol = apos[v] if rng.random() < 0.7 else (not apos[v])
                    lits.append(v if pol else -v)
                if not any((apos[abs(x)] == (x > 0)) for x in lits):
                    v = vs[0]
                    lits[0] = v if apos[v] else -v
                cl = frozenset(lits)
                if eh_taut(cl):
                    continue
                # checagem de sanidade da própria construção (deve valer)
                if not all((apos[abs(x)] == (x > 0)) for x in cl):
                    ok_lados = False
                    break
                cls_todos[s].append(cl)
            if not ok_lados:
                break
        if not ok_lados:
            continue

        # lado 0 insatisfatível (dp acima) + lados ≥1 satisfatíveis (planted)
        # => lado único insatisfatível = 0 (cruz forte no teste e(i*))
        unsat = [0]

        pools = [[v if sgn > 0 else -v for v in blocos[s] for sgn in (1, -1)]
                 for s in range(m)]
        todos_lits = [l for pool in pools for l in pool]
        return {
            "m": m, "blocos": blocos, "var_lado": var_lado,
            "cls": cls_todos, "unsat": unsat, "dp_base": dp,
            "pools": pools, "todos_lits": todos_lits,
        }
    raise RuntimeError("nao foi possivel gerar instancia (ver min_resolve)")


# ----------------------------------------------------------------------
# Gerador A: saturação livre (enfraquecimento + cópias + tautológicos)
# — pode encontrar ⊥ por caminho misto; senão, fallback B
# ----------------------------------------------------------------------
def prova_junk(rng, inst, budget=600, p_res=0.60, p_weak=0.15, p_copy=0.10):
    steps, seen, by_lit = [], set(), {}

    def push(st):
        steps.append(st)
        seen.add(st["c"])
        for l in st["c"]:
            lst = by_lit.setdefault(l, [])
            if len(lst) < 32:
                lst.append(len(steps) - 1)

    for s, cls in enumerate(inst["cls"]):
        for cl in cls:
            if cl not in seen:
                push({"k": "axiom", "c": cl, "p": None, "l": None, "side": s})

    var_lado = inst["var_lado"]
    cache_ld = {}                      # cache local de lados por cláusula

    def lados(cl):
        return lados_de(cl, var_lado, cache_ld)

    for _ in range(budget):
        if len(steps) > 1200:
            break
        r = rng.random()
        if r < p_res:
            i = rng.randrange(len(steps))
            ci = steps[i]["c"]
            if not ci:
                continue
            l = rng.choice(sorted(ci))
            cands = by_lit.get(flip(l), [])
            if not cands:
                continue
            inter = [j for j in cands
                     if steps[j]["k"] in ("weaken", "copy")
                     or len(lados(steps[j]["c"])) > 1]
            j = (rng.choice(inter) if (inter and rng.random() < 0.5)
                 else rng.choice(cands))
            if j == i or flip(l) not in steps[j]["c"]:
                continue
            res = (ci - {l}) | (steps[j]["c"] - {flip(l)})
            if res in seen:
                continue
            if eh_taut(res):
                if rng.random() < 0.35 and len(res) <= CAP_LINHA:
                    push({"k": "resolve", "c": res, "p": (i, j), "l": l,
                          "side": None})
                continue
            if res and len(res) > CAP_LINHA:
                continue
            push({"k": "resolve", "c": res, "p": (i, j), "l": l, "side": None})
            if not res:
                return steps, "junk"
        elif r < p_res + p_weak:
            i = rng.randrange(len(steps))
            ci = steps[i]["c"]
            if not ci or len(ci) >= CAP_LINHA:
                continue
            p = rng.choice(inst["todos_lits"])
            nc = ci | {p}
            if len(nc) > CAP_LINHA or nc in seen:
                continue
            push({"k": "weaken", "c": nc, "p": (i,), "l": None, "side": None})
        elif r < p_res + p_weak + p_copy:
            i = rng.randrange(len(steps))
            push({"k": "copy", "c": steps[i]["c"], "p": (i,), "l": None,
                  "side": None})
        else:
            # resolvente tautológico explícito (como na auditoria)
            i = rng.randrange(len(steps))
            ci = steps[i]["c"]
            if not ci:
                continue
            l = rng.choice(sorted(ci))
            cands = by_lit.get(flip(l), [])
            if not cands:
                continue
            j = rng.choice(cands)
            if j == i or flip(l) not in steps[j]["c"]:
                continue
            res = (ci - {l}) | (steps[j]["c"] - {flip(l)})
            if res and not eh_taut(res):
                continue
            if res in seen:
                continue
            push({"k": "resolve", "c": res, "p": (i, j), "l": l, "side": None})
    return None, None


# ----------------------------------------------------------------------
# Gerador B: replante exato sobre a refutação-base do lado 0
# (injeções preservam a derivabilidade de ⊥ — ver docstring)
# ----------------------------------------------------------------------
def prova_replay(rng, inst, p_weak=0.30, p_copy=0.20, p_final=0.03,
                 p_mixdead=0.25, p_tautdead=0.15):
    dp = inst["dp_base"]
    out = []
    by_lit = {}
    old_new = {}
    var_lado = inst["var_lado"]

    def emit(st):
        out.append(st)
        idx = len(out) - 1
        for l in st["c"]:
            lst = by_lit.setdefault(l, [])
            if len(lst) < 32:
                lst.append(idx)
        return idx

    def dead_mixed():
        cand = [i for i, st in enumerate(out) if st["c"]]
        if not cand:
            return
        i = rng.choice(cand)
        cl = out[i]["c"]
        lado_cl = sorted(lados_de(cl, var_lado))
        outro = [s for s in range(inst["m"]) if s not in lado_cl] or \
                [s for s in range(inst["m"])]
        v = rng.choice(inst["pools"][rng.choice(outro)])
        nc = cl | {v}
        if nc == cl or len(nc) > CAP_LINHA:
            return
        emit({"k": "weaken", "c": nc, "p": (i,), "l": None, "side": None})

    def dead_taut():
        for _ in range(15):
            i = rng.randrange(len(out))
            ci = out[i]["c"]
            if not ci:
                continue
            l = rng.choice(sorted(ci))
            cands = [j for j in by_lit.get(flip(l), []) if j != i
                     and flip(l) in out[j]["c"]]
            if not cands:
                continue
            j = rng.choice(cands)
            res = (ci - {l}) | (out[j]["c"] - {flip(l)})
            if eh_taut(res) and res not in {st["c"] for st in out}:
                emit({"k": "resolve", "c": res, "p": (i, j), "l": l,
                      "side": None})
                return

    for oi, st in enumerate(dp):
        if st["k"] == "axiom":
            old_new[oi] = emit({"k": "axiom", "c": st["c"], "p": None,
                                "l": None, "side": _lado_axioma(st, inst)})
            continue
        a, b = st["p"]
        na, nb = old_new[a], old_new[b]
        # enfraquecimento "no-op" on-path: adiciona literal JÁ presente =>
        # cláusula idêntica => cadeia downstream exatamente igual (⊥ preservado)
        for ref in ("na", "nb"):
            cur = na if ref == "na" else nb
            cl = out[cur]["c"]
            if rng.random() < p_weak and cl:
                p = rng.choice(sorted(cl))          # p ∈ cl => no-op exato
                cur = emit({"k": "weaken", "c": cl | {p}, "p": (cur,),
                            "l": None, "side": None})
            if rng.random() < p_copy:
                cur = emit({"k": "copy", "c": out[cur]["c"], "p": (cur,),
                            "l": None, "side": None})
            if ref == "na":
                na = cur
            else:
                nb = cur
        # dead-ends ANTES do passo final (⊥ deve ser a última linha real)
        if rng.random() < p_mixdead:
            dead_mixed()
        if rng.random() < p_tautdead:
            dead_taut()
        old_new[oi] = emit({"k": "resolve", "c": st["c"], "p": (na, nb),
                            "l": st["l"], "side": None})
    # cópia final: reproduz o achado (i) da auditoria (~2%)
    if rng.random() < p_final:
        emit({"k": "copy", "c": out[-1]["c"], "p": (len(out) - 1,),
              "l": None, "side": None})
    return out


def _lado_axioma(st, inst):
    if not st["c"]:
        return None
    return inst["var_lado"][abs(next(iter(st["c"])))]


# ----------------------------------------------------------------------
# Lema 4.1 — recorte (implementado direto de §2.2)
# ----------------------------------------------------------------------
def recorte(steps):
    """Devolve (E, just, custo, falhas). just[i] ∈
    ('axiom',) | ('resolve', a, b, l) | ('reuse', src).
    custo = operações sobre literais (uniões/remoções/contagens)."""
    E, just, custo, falhas = [], [], 0, []
    for i, st in enumerate(steps):
        cl = st["c"]
        if st["k"] == "axiom":
            e, j = cl, ("axiom",)
            custo += len(e)
        elif st["k"] in ("weaken", "copy"):
            p = st["p"][0]
            e, j = E[p], ("reuse", p)
            custo += len(e)
        else:
            a, b, l = st["p"][0], st["p"][1], st["l"]
            Ea, Eb = E[a], E[b]
            if l in Ea and flip(l) in Eb:
                e = (Ea - {l}) | (Eb - {flip(l)})
                j = ("resolve", a, b, l)
                custo += len(Ea) + len(Eb)
            elif l not in Ea:
                e, j = Ea, ("reuse", a)
                custo += len(Ea)
            else:
                e, j = Eb, ("reuse", b)
                custo += len(Eb)
        # invariantes (a) e (c)
        if not e <= cl:
            falhas.append({"linha": i, "tipo": "E_nao_subsete_de_D"})
        if len(e) > len(cl):
            falhas.append({"linha": i, "tipo": "|E|_maior_que_|D|"})
        E.append(e)
        just.append(j)
    return E, just, custo, falhas


# ----------------------------------------------------------------------
# Teorema 4.3 — cadeia do passo (3) + acessibilidade + verificação
# ----------------------------------------------------------------------
def encanatar(just, i, limite=None):
    """Segue 'reuse' até chegar a axioma ou resolução (o fix da auditoria)."""
    visto = set()
    while just[i][0] == "reuse":
        if i in visto:
            return None                      # ciclo (não deveria ocorrer)
        visto.add(i)
        i = just[i][1]
        if limite is not None and len(visto) > limite:
            return None
    return i


def acessiveis(just, s):
    pilha, acc, visto = [s], [], set()
    while pilha:
        i = pilha.pop()
        if i in visto:
            continue
        visto.add(i)
        acc.append(i)
        j = just[i]
        if j[0] == "resolve":
            pilha.extend([j[1], j[2]])
        elif j[0] == "reuse":
            pilha.append(j[1])
    return acc


def verificar(inst, steps, E, just, custo):
    """Roda v0 + (b) + (d) + (e). Devolve (ok, stats, motivo_falha)."""
    st_out = {}
    var_lado = inst["var_lado"]
    m = inst["m"]

    # ---- (v0) validade da prova ORIGINAL ----
    for i, st in enumerate(steps):
        for p in st["p"] or ():
            if p >= i:
                return False, st_out, f"v0:pai_posterior_na_linha_{i}"
        if st["k"] == "axiom":
            if st["c"] not in set(inst["cls"][st["side"]]):
                return False, st_out, f"v0:folha_fora_de_Lambda_{i}"
        elif st["k"] == "weaken":
            if not steps[st["p"][0]]["c"] <= st["c"]:
                return False, st_out, f"v0:enfraquecimento_invalido_{i}"
        elif st["k"] == "copy":
            if steps[st["p"][0]]["c"] != st["c"]:
                return False, st_out, f"v0:copia_invalida_{i}"
        else:
            a, b, l = st["p"][0], st["p"][1], st["l"]
            if l not in steps[a]["c"] or flip(l) not in steps[b]["c"]:
                return False, st_out, f"v0:resolucao_sem_literal_{i}"
            if (steps[a]["c"] - {l}) | (steps[b]["c"] - {flip(l)}) != st["c"]:
                return False, st_out, f"v0:resolucao_errada_{i}"
    if steps[-1]["c"]:
        return False, st_out, "v0:ultima_linha_nao_e_vazia"

    s = len(steps) - 1

    # ---- (b) E_s = ⊥ ----
    if E[s]:
        return False, st_out, "b:E_s_nao_e_vazio"

    # ---- (d) variante ingênua vs fix ----
    naive = {"falhou": False, "motivo": None}
    js = just[s]
    if js[0] == "reuse":
        naive = {"falhou": True, "motivo": "reuse_terminal"}
    elif js[0] == "resolve":
        if not E[js[1]] or not E[js[2]]:
            naive = {"falhou": True, "motivo": "pai_vazio"}
        else:
            sa, sb = lados_de(E[js[1]], var_lado), lados_de(E[js[2]], var_lado)
            if len(sa) != 1 or len(sb) != 1 or sa != sb:
                naive = {"falhou": True, "motivo": "pais_de_lados_diferentes"}
    # ('axiom',) => passo (2), ok

    cur = encanatar(just, s, limite=len(just) + 5)
    if cur is None:
        return False, st_out, "d:cadeia_ciclica_ou_longa_demais"

    # ---- determinação de i* ----
    jc = just[cur]
    if jc[0] == "axiom":
        i_star = steps[cur]["side"]
        if i_star is None:
            return False, st_out, "d:axioma_sem_lado"
    elif jc[0] == "resolve":
        a, b = jc[1], jc[2]
        sa, sb = lados_de(E[a], var_lado), lados_de(E[b], var_lado)
        if len(sa) != 1 or len(sb) != 1 or sa != sb:
            return False, st_out, "e:pais_finais_nao_puros_ou_lados_diferentes"
        i_star = next(iter(sa))
    else:
        return False, st_out, "d:cadeia_nao_terminou_em_resolucao_ou_axioma"

    # ---- (e) sub-refutação acessível ----
    acc = acessiveis(just, s)
    raizes = set()
    for i in acc:
        r = encanatar(just, i, limite=len(just) + 5)
        if r is None:
            return False, st_out, "e:reuse_ciclico"
        raizes.add(r)
        j = just[r]
        if j[0] == "resolve":
            a, b, l = j[1], j[2], j[3]
            if (E[a] - {l}) | (E[b] - {flip(l)}) != E[r]:
                return False, st_out, f"e:resolvente_E_invalido_{r}"
            if l not in E[a] or flip(l) not in E[b]:
                return False, st_out, f"e:literal_invalido_{r}"
        elif j[0] != "axiom":
            return False, st_out, f"e:justificativa_inesperada_{r}"
        # pureza sobre i*
        if E[r]:
            sr = lados_de(E[r], var_lado)
            if len(sr) != 1 or next(iter(sr)) != i_star:
                return False, st_out, f"e:linha_impura_{r}"
        else:
            if r != cur and just[r][0] != "resolve":
                return False, st_out, f"e:intermediario_vazio_estranho_{r}"
    # folhas ∈ Λ_{i*}
    cls_ist = set(inst["cls"][i_star])
    for i in acc:
        if just[i][0] == "axiom" and steps[i]["c"] not in cls_ist:
            return False, st_out, f"e:folha_fora_do_lado_{i}"
    # nº de linhas deduplicadas ≤ |π|
    if len(raizes) > len(steps):
        return False, st_out, "e:mais_linhas_que_pi"
    # nenhum enfraquecimento nas justificativas canônicas
    for r in raizes:
        if just[r][0] not in ("axiom", "resolve"):
            return False, st_out, f"e:enfraquecimento_na_subprova_{r}"

    # ---- cruz forte: i* ∈ lados insatisfatíveis (e único == 0) ----
    if i_star not in inst["unsat"]:
        return False, st_out, "e:i_star_satisfativel"
    if inst["unsat"] == [0] and i_star != 0:
        return False, st_out, "e:i_star_diferente_do_lado_unico_insat"

    # ---- estatísticas ----
    orig_acc = []
    pilha, visto = [s], set()
    while pilha:
        i = pilha.pop()
        if i in visto:
            continue
        visto.add(i)
        orig_acc.append(i)
        pilha.extend(steps[i]["p"] or ())
    st_out = {
        "naive_falhou": naive["falhou"],
        "naive_motivo": naive["motivo"],
        "fix_usado": just[s][0] == "reuse" or jc[0] == "resolve",
        "copia_final": steps[s]["k"] == "copy",
        "weaken_on_path": any(steps[i]["k"] == "weaken" for i in orig_acc),
        "copy_on_path": any(steps[i]["k"] == "copy" for i in orig_acc),
        "linha_mista": any(len(lados_de(steps[i]["c"], var_lado)) > 1
                          for i in range(len(steps))),
        "linha_mista_on_path": any(len(lados_de(steps[i]["c"], var_lado)) > 1
                                   for i in orig_acc),
        "i_star": i_star,
        "n_linhas_sub": len(raizes),
        "n_linhas_pi": len(steps),
        "custo": custo,
        "literais_pi": sum(len(st["c"]) for st in steps),
    }
    return True, st_out, None


# ----------------------------------------------------------------------
# Sanidade (casos à mão) + rodadas
# ----------------------------------------------------------------------
def sanidade():
    """Dois casos construídos à mão cobrindo: enfraquecimento on-path
    (noop), enfraquecimento misto dead-end, cópia final (fix), sem cópia."""
    var_lado = {1: 0, 2: 0, 3: 1, 4: 1}
    cls = [[frozenset({1}), frozenset({-1, 2}), frozenset({-2})],
           [frozenset({3, 4}), frozenset({-3})]]
    inst = {"m": 2, "var_lado": var_lado, "cls": cls, "unsat": [0],
            "blocos": [[1, 2], [3, 4]],
            "pools": [[1, -1, 2, -2], [3, -3, 4, -4]],
            "todos_lits": [1, -1, 2, -2, 3, -3, 4, -4]}

    def checa(steps, rotulo):
        E, just, custo, rf = recorte(steps)
        assert not rf, f"sanidade {rotulo}: recorte falhou: {rf}"
        ok, stats, motivo = verificar(inst, steps, E, just, custo)
        assert ok, f"sanidade {rotulo} falhou: {motivo}"
        return stats

    steps_A = [
        {"k": "axiom", "c": frozenset({1}), "p": None, "l": None, "side": 0},
        {"k": "axiom", "c": frozenset({-1, 2}), "p": None, "l": None, "side": 0},
        {"k": "axiom", "c": frozenset({-2}), "p": None, "l": None, "side": 0},
        {"k": "axiom", "c": frozenset({3, 4}), "p": None, "l": None, "side": 1},
        {"k": "axiom", "c": frozenset({-3}), "p": None, "l": None, "side": 1},
        {"k": "weaken", "c": frozenset({3, 4, 1}), "p": (3,), "l": None,
         "side": None},                                # dead-end MISTO
        {"k": "resolve", "c": frozenset({2}), "p": (0, 1), "l": 1, "side": None},
        {"k": "weaken", "c": frozenset({2}), "p": (6,), "l": None,
         "side": None},                                # noop on-path
        {"k": "resolve", "c": frozenset(), "p": (7, 2), "l": 2, "side": None},
        {"k": "copy", "c": frozenset(), "p": (8,), "l": None,
         "side": None},                                # cópia final => fix
    ]
    st = checa(steps_A, "A")
    assert st["naive_falhou"] and st["naive_motivo"] == "reuse_terminal", st
    assert st["linha_mista"] and not st["linha_mista_on_path"], st
    assert st["weaken_on_path"] and st["copia_final"], st
    assert st["i_star"] == 0, st

    steps_B = [
        {"k": "axiom", "c": frozenset({1}), "p": None, "l": None, "side": 0},
        {"k": "axiom", "c": frozenset({-1, 2}), "p": None, "l": None, "side": 0},
        {"k": "axiom", "c": frozenset({-2}), "p": None, "l": None, "side": 0},
        {"k": "resolve", "c": frozenset({2}), "p": (0, 1), "l": 1, "side": None},
        {"k": "resolve", "c": frozenset(), "p": (3, 2), "l": 2, "side": None},
    ]
    st = checa(steps_B, "B")
    assert not st["naive_falhou"], st
    assert st["i_star"] == 0, st
    return True


def rodada(rng, n, perfil, etiqueta):
    cont = {
        "etiqueta": etiqueta, "alvo": n, "provas": 0, "falhas": 0,
        "caminho_junk": 0, "caminho_replay": 0,
        "com_linha_mista": 0, "com_linha_mista_on_path": 0,
        "com_weaken_on_path": 0, "com_copy_on_path": 0,
        "copia_final": 0, "naive_falhou": 0, "naive_motivos": {},
        "fix_cadeia": 0, "i_star_errado": 0,
        "custo_max_ratio": 0.0, "custo_soma_ratio": 0.0,
        "custo_max_por_linha": 0, "sub_max": 0,
        "falhas_dump": [],
    }
    t0 = time.time()
    while cont["provas"] < n:
        inst = gerar_instancia(rng)
        steps, caminho = prova_junk(rng, inst)
        if steps is None:
            steps = prova_replay(rng, inst, **perfil["replay"])
            caminho = "replay"
        cont["provas"] += 1
        cont["caminho_" + caminho] += 1

        E, just, custo, rf = recorte(steps)
        motivo = None
        if rf:
            motivo = rf[0]["tipo"]
        else:
            ok, stats, motivo = verificar(inst, steps, E, just, custo)
            # asserção da cota revista (29/11): custo ≤ 2‖Π‖,
            # ‖Π‖ = Σ(|D_i|+1) = literais + nº de linhas
            if ok:
                pi_norm = stats["literais_pi"] + stats["n_linhas_pi"]
                if stats["custo"] > 2 * pi_norm:
                    ok = False
                    motivo = "d:cota_2pi_violada"
                    cont["cota_2pi_violacoes"] = \
                        cont.get("cota_2pi_violacoes", 0) + 1
            if ok:
                cont["com_linha_mista"] += int(stats["linha_mista"])
                cont["com_linha_mista_on_path"] += int(stats["linha_mista_on_path"])
                cont["com_weaken_on_path"] += int(stats["weaken_on_path"])
                cont["com_copy_on_path"] += int(stats["copy_on_path"])
                cont["copia_final"] += int(stats["copia_final"])
                cont["naive_falhou"] += int(stats["naive_falhou"])
                if stats["naive_motivo"]:
                    k = stats["naive_motivo"]
                    cont["naive_motivos"][k] = cont["naive_motivos"].get(k, 0) + 1
                cont["fix_cadeia"] += int(stats["naive_falhou"])
                cont["sub_max"] = max(cont["sub_max"], stats["n_linhas_sub"])
                lit = max(1, stats["literais_pi"])
                ratio = stats["custo"] / lit
                cont["custo_max_ratio"] = max(cont["custo_max_ratio"], ratio)
                cont["custo_soma_ratio"] += ratio
                cont["custo_max_por_linha"] = max(
                    cont["custo_max_por_linha"],
                    stats["custo"] // max(1, stats["n_linhas_pi"]))
                pi_norm = stats["literais_pi"] + stats["n_linhas_pi"]
                cont["custo_max_sobre_2pi"] = max(
                    cont.get("custo_max_sobre_2pi", 0.0),
                    stats["custo"] / (2 * pi_norm))
        if motivo is not None:
            cont["falhas"] += 1
            if motivo.startswith("e:i_star"):
                cont["i_star_errado"] += 1
            if len(cont["falhas_dump"]) < MAX_DUMP_FALHAS:
                cont["falhas_dump"].append({
                    "motivo": motivo,
                    "passos": [{"k": st["k"], "c": sorted(st["c"]),
                                "p": st["p"], "l": st.get("l")}
                               for st in steps],
                })
    cont["tempo_s"] = round(time.time() - t0, 2)
    cont["custo_ratio_medio"] = round(
        cont["custo_soma_ratio"] / max(1, cont["provas"]), 3)
    del cont["custo_soma_ratio"]
    return cont


PERFIS = [
    {"etiqueta": "R1_padrao", "n": ROUNDS_PADRAO[0],
     "replay": {"p_weak": 0.30, "p_copy": 0.20, "p_final": 0.03,
                "p_mixdead": 0.25, "p_tautdead": 0.15}},
    {"etiqueta": "R2_mistura_pesada", "n": ROUNDS_PADRAO[1],
     "replay": {"p_weak": 0.45, "p_copy": 0.25, "p_final": 0.03,
                "p_mixdead": 0.60, "p_tautdead": 0.25}},
    {"etiqueta": "R3_copias_pesadas", "n": ROUNDS_PADRAO[2],
     "replay": {"p_weak": 0.35, "p_copy": 0.55, "p_final": 0.30,
                "p_mixdead": 0.35, "p_tautdead": 0.20}},
]


def main():
    ap = argparse.ArgumentParser(
        description="Fuzz independente do Lema 4.1 e do Teorema 4.3")
    ap.add_argument("--seed", type=int, default=SEED_PADRAO)
    ap.add_argument("--rounds", type=str, default=None,
                    help="n por rodada, ex: 300,100,20")
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    print("=" * 74)
    print("FUZZ INDEPENDENTE — Lema 4.1 (recorte) + Teorema 4.3 (projeção)")
    print("=" * 74)

    try:
        sanidade()
    except AssertionError as e:
        print(f"[SANIDADE FALHOU] {e}")
        return 2
    print("[OK] sanidade: 2 casos à mão (fix da cópia final + sem cópia)")

    if args.rounds:
        ns = [int(x) for x in args.rounds.split(",")]
        perfis = []
        for i, p in enumerate(PERFIS[:len(ns)]):
            q = dict(p)
            q["n"] = ns[i]
            perfis.append(q)
        if len(ns) > len(PERFIS):
            for i, nv in enumerate(ns[len(PERFIS):]):
                q = dict(PERFIS[0])
                q["etiqueta"] = f"R{len(PERFIS) + 1 + i}_extra"
                q["n"] = nv
                perfis.append(q)
    else:
        perfis = PERFIS

    rng = random.Random(args.seed)
    rodadas, total_falhas = [], 0
    for p in perfis:
        print(f"\n--- {p['etiqueta']}: {p['n']} provas ---")
        c = rodada(rng, p["n"], p, p["etiqueta"])
        rodadas.append(c)
        total_falhas += c["falhas"]
        print(f"  falhas............. {c['falhas']}")
        print(f"  caminho junk/replay {c['caminho_junk']}/{c['caminho_replay']}")
        print(f"  linhas mistas....... {c['com_linha_mista']}"
              f" (on-path {c['com_linha_mista_on_path']})")
        print(f"  weaken/copy on-path {c['com_weaken_on_path']}"
              f"/{c['com_copy_on_path']}  cópia final {c['copia_final']}")
        print(f"  naive falhou....... {c['naive_falhou']}"
              f" {c['naive_motivos']}  => fix usado {c['fix_cadeia']}")
        print(f"  custo/literais...... max {c['custo_max_ratio']:.3f}"
              f"  médio {c['custo_ratio_medio']:.3f}"
              f"  max ops/linha {c['custo_max_por_linha']}")
        print(f"  cota ≤ 2‖Π‖ ........ razão máx {c.get('custo_max_sobre_2pi', 0):.3f}"
              f"  (<1 = OK)  violações: {c.get('cota_2pi_violacoes', 0)}")
        print(f"  sub-prova máx...... {c['sub_max']} linhas"
              f"  (|π| ≥ isso; i* errado: {c['i_star_errado']})")
        print(f"  tempo............... {c['tempo_s']}s")

    tot = {
        "provas": sum(c["provas"] for c in rodadas),
        "falhas": total_falhas,
        "copia_final": sum(c["copia_final"] for c in rodadas),
        "naive_falhou": sum(c["naive_falhou"] for c in rodadas),
        "com_linha_mista": sum(c["com_linha_mista"] for c in rodadas),
        "custo_max_ratio": max(c["custo_max_ratio"] for c in rodadas),
        "i_star_errado": sum(c["i_star_errado"] for c in rodadas),
    }
    envelope = {
        "experimento": "FUZZ_INDEPENDENTE_LEMA41_TEOREMA43",
        "versao": VERSAO,
        "seed": args.seed,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": sys.version.split()[0],
        "resultados": {
            "sanidade": "OK (2 casos)",
            "rodadas": rodadas,
            "totais": tot,
            "leitura": (
                "Verificação independente (P) dos invariantes (a)-(e) do "
                "Teorema 4.3 sobre provas geradas com enfraquecimento, cópias "
                "DAG e resolventes tautológicos. 'naive_falhou' reproduz o "
                "achado (i) da auditoria 28/11 (cadeia do passo 3 — função "
                "representante r(·) da revisão 29/11); 'custo_max_sobre_2pi' "
                "verifica a COTA REVISTA custo ≤ 2‖Π‖ (‖Π‖=Σ(|D_i|+1)) — "
                "razão < 1 em todas as provas; 'custo_max_ratio' confronta o "
                "achado (ii) (≤2,5). 'falhas' = 0 exige: prova original "
                "válida, E_i ⊆ D_i, E_s = ⊥, sub-refutação pura ≤ |π| com "
                "folhas ∈ Λ_{i*}, i* ∈ lados-insat. N2 — não substitui "
                "auditoria N4."),
        },
    }
    out = Path(args.out) if args.out else Path(__file__).with_name(
        "fuzz_independente_lema41_teorema43_results.json")
    # Convenção de integridade: o envelope é gravado em UTF-8/LF explícitos;
    # `sha256` é o hash do arquivo ANTES de inserir o próprio campo sha256
    # (auto-referência impossível) — verificável com:
    #   j = json.load(...); h = j['resultados'].pop('sha256');
    #   blob = json.dumps(j, ensure_ascii=False, indent=2, sort_keys=True)
    #   sha256(blob.encode('utf-8')) == h
    envelope["resultados"].pop("sha256", None)
    blob = json.dumps(envelope, ensure_ascii=False, indent=2, sort_keys=True)
    sha = hashlib.sha256(blob.encode("utf-8")).hexdigest()
    envelope["resultados"]["sha256"] = sha
    final = json.dumps(envelope, ensure_ascii=False, indent=2, sort_keys=True)
    out.write_bytes(final.encode("utf-8"))
    print("\n" + "=" * 74)
    print(f"TOTAL: {tot['provas']} provas | falhas = {tot['falhas']}")
    print(f"naive falhou = {tot['naive_falhou']} (fix exercitado)"
          f" | mistas = {tot['com_linha_mista']}"
          f" | custo/lit máx = {tot['custo_max_ratio']:.3f}")
    print(f"SHA-256: {sha}")
    print(f"salvo: {out}")
    return 0 if total_falhas == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
