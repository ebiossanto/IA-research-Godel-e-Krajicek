#!/usr/bin/env python3
"""T2b — série em b sob índice de GRAY (reindexação do CSV da T1).

Pré-registro: doc `37_GRAY_PREREG.md` — população fixada (os 16 σ's
utilizáveis da T1), ordem Gray, hipóteses, portões e seeds fixados ANTES
de qualquer execução (C1).

Não há nova coleta: as MESMAS 904 medições do `gk_series_b_series.csv`
(R6-protected, somente leitura) são reordenadas — vizinhos em Gray differ
1 bit (traverso do código binário refletido de 5 bits restrito aos b's
presentes). Custo: análise apenas (~minutos).

H_g1 (primária, (C), confirmatória): anti-persistência do minref
persiste sob Gray → Δ_g = média_σ D_g(minref) < 0 (dirn=−1). Se
INCONCLUSIVO (~0): a anti-persistência é artefato do índice lex.

Uso: python -u gk_gray_t2.py
"""

import argparse
import csv
import hashlib
import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import gk_series_b as gsb

# ---------------- constantes do pré-registro (doc 37) ----------------

W = 5                                   # bits de b (k=2, w=5 → 32 b's)
SRC_CSV = Path("gk_series_b_series.csv")   # T1 (somente leitura)
OUT_SERIES = Path("gk_gray_t2_series.csv")
OUT_JSON = Path("gk_gray_t2.json")
SEED_BOOT_G = 20261202                   # rng Gray (declarado)
SEED_BOOT_GLEX = 20261203                # rng relex descritivo (declarado)
GATE_SIGMA = 8                           # pares mínimos p/ veredito H_g1

# População FIXADA no pré-registro = doc 35 §3.1 (os 16 utilizáveis)
POPU_16 = [6000, 6001, 6002, 6008, 6010, 6011, 6014, 6015,
           6019, 6022, 6024, 6025, 6026, 6027, 6029, 6031]


def _sha(p):
    return hashlib.sha256(
        p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def inv_gray(g):
    """Desfaz o código binário refletido: b tal que gray(b) = g."""
    b = 0
    while g:
        b ^= g
        g >>= 1
    return b


def gray_order(bits_presentes):
    """Traverso Gray de 5 bits restrito aos b's presentes (ordem fixa).

    ERRATUM PRÉ-RUN (02/12, pego pelo selftest de unitariedade ANTES de
    qualquer leitura de dados): a ordem unitária é b_i = gray(i) =
    i ⊕ (i>>1) — o código binário refletido em si. A definição inicial
    inv_gray(i) (inversa) NÃO tem adjacência unitária e foi corrigida
    antes do run (commit do erratum anterior à execução).
    """
    seq = [f"{i ^ (i >> 1):0{W}b}" for i in range(1 << W)]
    return [b for b in seq if b in bits_presentes]


def selftest():
    """Bateria mínima (S5-like) antes do run — doc 37 §1.4."""
    # 1. bijecão gray/inv_gray em 5 bits
    for i in range(1 << W):
        if inv_gray(i ^ (i >> 1)) != i:
            return "FAIL: inv_gray nao e bijeccao"
    # 2. vizinhos do traverso completo diferem 1 bit (sem lacunas)
    full = [f"{i ^ (i >> 1):0{W}b}" for i in range(1 << W)]
    for a, b in zip(full, full[1:]):
        if bin(int(a, 2) ^ int(b, 2)).count("1") != 1:
            return "FAIL: traverso Gray nao unitario"
    # 3. acf_D: alternância → negativo; constante → None
    rng = random.Random(SEED_BOOT_G)
    alt = [5, 7, 5, 7, 5, 7, 5, 7, 5, 7, 5, 7, 5, 7, 5, 7,
           5, 7, 5, 7, 5, 7, 5, 7, 5, 7, 5, 7]
    if not (gsb.acf_D(alt, rng) is not None and gsb.acf_D(alt, rng) < 0):
        return "FAIL: acf_D nao detectou alternancia"
    if gsb.acf_D([5] * 28, rng) is not None:
        return "FAIL: acf_D serie constante devia ser None"
    # 4. gray_order preserva cardinalidade
    ex = {"00000", "00010", "11111"}
    if sorted(gray_order(ex)) != sorted(ex):
        return "FAIL: gray_order nao preserva conjuntos"
    return "OK"


def load_t1():
    """CSV da T1 (somente leitura) agrupado por σ → lista de rows."""
    with SRC_CSV.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    by = {}
    for r in rows:
        by.setdefault(int(r["param"]), []).append(r)
    for s in by:
        by[s].sort(key=lambda r: int(r["seed"]))
    return by


def D_of(serie, rng):
    return gsb.acf_D(serie, rng)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest-only", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    print("=" * 70)
    print("T2b — SÉRIE EM b SOB ÍNDICE GRAY (reindexação da T1, doc 37)")
    print("=" * 70)

    st = selftest()
    print(f"[SELF] bijeção/unitariedade/acf_D/cardinalidade: {st}")
    if st != "OK":
        return 2
    if args.selftest_only:
        return 0

    by = load_t1()
    # populacao = doc 35 §3.1 (fixada); recomputa a regra e EXIGE match
    recomputed = sorted(s for s, rs in by.items()
                        if not any(str(r["minref_censored"]) == "True"
                                   for r in rs)
                        and len({r["minref"] for r in rs}) >= 2)
    if recomputed != sorted(POPU_16):
        print(f"[ABORTA] populacao nao bate com a fixada no doc 37:\n"
              f"  fixada  = {sorted(POPU_16)}\n"
              f"  obtida  = {recomputed}")
        return 3

    rng_g = random.Random(SEED_BOOT_G)
    rng_lex = random.Random(SEED_BOOT_GLEX)
    tab = {}
    for s in POPU_16:
        rs = by[s]
        T = len(rs)
        bits_lex = [r["tag"].split("=")[1] for r in rs]
        gray_seq = gray_order(set(bits_lex))
        if len(gray_seq) != T or sorted(gray_seq) != sorted(bits_lex):
            print(f"[ABORTA] σ={s}: gray nao e permutacao de lex "
                  f"({len(gray_seq)} vs {T})")
            return 3
        pos = {r["tag"].split("=")[1]: r for r in rs}
        mr_g = [int(pos[b]["minref"]) for b in gray_seq]
        dr_g_all = [pos[b]["proof_drat"] for b in gray_seq]
        mr_l = [int(r["minref"]) for r in rs]
        dr_l_all = [r["proof_drat"] for r in rs]
        drat_full = (all(v not in ("", "None") for v in dr_g_all)
                     and len(dr_g_all) == T)
        Dg = D_of(mr_g, rng_g)
        Dl = D_of(mr_l, rng_lex)
        Ddg = D_of([float(v) for v in dr_g_all], rng_g) if drat_full else None
        Ddl = (D_of([float(v) for v in dr_l_all], rng_lex)
               if drat_full else None)
        tab[str(s)] = {"T": T, "drat_utilizavel": drat_full,
                       "lacunas_gray": sum(
                           1 for a, b in zip(gray_seq, gray_seq[1:])
                           if bin(int(a, 2) ^ int(b, 2)).count("1") != 1),
                       "D_minref_gray": Dg, "D_minref_lex": Dl,
                       "D_drat_gray": Ddg, "D_drat_lex": Ddl}

    # ---- H_g1 (primária): anti-persistência sob Gray, dirn=−1 ----
    sigs = sorted((s for s in tab if tab[s]["D_minref_gray"] is not None),
                  key=int)
    if len(sigs) >= GATE_SIGMA:
        vals = [tab[s]["D_minref_gray"] for s in sigs]
        c_g = gsb.contrast_over_sigma(vals, rng_g)
        verdict_g1 = gsb.classify_dirn(c_g, -1)
    else:
        c_g, verdict_g1 = None, "SEM_DADOS"

    # ---- H_g2 (descritiva, sem veredito): polaridade + pareamento ----
    pares = [s for s in sigs if tab[s]["D_drat_gray"] is not None]
    h2 = {"nota": "descritiva (C) — sem verbo confirmatório",
          "n_pares": len(pares),
          "media_D_drat_gray_menos_D_minref_gray": (
              sum(tab[s]["D_drat_gray"] - tab[s]["D_minref_gray"]
                  for s in pares) / len(pares)) if pares else None,
          "pareamento_gray_menos_lex_minref": (
              [round(tab[s]["D_minref_gray"] - tab[s]["D_minref_lex"], 4)
               for s in sigs]),
          "media_pareada": (
              sum(tab[s]["D_minref_gray"] - tab[s]["D_minref_lex"]
                  for s in sigs) / len(sigs)) if sigs else None}

    print("\n--- hipóteses (pré-registro doc 37) ---")
    d = c_g or {}
    print(f"  H_g1 (primária, dirn=-1): {verdict_g1} (n={len(sigs)}) "
          + (f"point={d['point']:+.4f} pct=[{d['pct_lo']:+.4f},"
             f"{d['pct_hi']:+.4f}] bca=[{d['bca_lo']:+.4f},"
             f"{d['bca_hi']:+.4f}]" if d else "(SEM_DADOS)"))
    print(f"  H_g2 (descritiva): pares={h2['n_pares']} "
          f"Δpolaridade={h2['media_D_drat_gray_menos_D_minref_gray']} "
          f"Δpareado(gray-lex)={h2['media_pareada']}")

    # ---- escrita (CSV antes do JSON p/ R6) ----
    with OUT_SERIES.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["sigma", "T", "drat_utilizavel", "lacunas_gray",
                    "D_minref_gray", "D_minref_lex",
                    "D_drat_gray", "D_drat_lex"])
        for s in sorted(tab, key=int):
            t = tab[s]
            w.writerow([s, t["T"], t["drat_utilizavel"],
                         t["lacunas_gray"], t["D_minref_gray"],
                         t["D_minref_lex"], t["D_drat_gray"],
                         t["D_drat_lex"]])

    payload = {
        "metadata": {
            "timestamp_utc": datetime.now(timezone.utc).isoformat()
                             .replace("+00:00", "Z"),
            "mode": "reindex_gray_only",
            "seed_boot_G": SEED_BOOT_G,
            "seed_boot_GLEX": SEED_BOOT_GLEX,
            "n_boot": gsb.N_BOOT, "b_shuf": gsb.B_SHUF,
            "grade": ("reindexação Gray dos 16 σ's utilizáveis da T1 "
                      "(6000-6031, doc 35 §3.1 — fixada); 0 instâncias "
                      "novas; vizinhos differ 1 bit salvo lacuna (b na "
                      "imagem)"),
            "runtime_s": round(time.time() - t0, 1),
            "selftest": st,
            "csv": OUT_SERIES.name,
            "csv_sha256": _sha(OUT_SERIES),
            "sha_note": "sha256 bytes normalizados CRLF->LF",
            "caveats": [
                ("Pré-registro: doc 37_GRAY_PREREG.md commitado ANTES "
                 "desta execução (C1)."),
                ("Leitura: INCONCLUSIVO (~0) → anti-persistência é "
                 "artefato do índice lex; SEPARA dirn=-1 → estrutura "
                 "inerente a b (candidata (C))."),
                ("H_g2 descritiva (pós-hoc declarada): sem verbo "
                 "confirmatório."),
                ("Mesmas medições da T1 — nenhuma amostra nova; não é "
                 "replicação independente de dados, é teste de "
                 "sensibilidade à indexação."),
                ("N1+N2; não é EF; não é lower bound."),
            ],
        },
        "pre_registro": {
            "H_g1": ("anti-persistência sob Gray: Δ_g = média_σ "
                     "D_g(minref) < 0, dirn=-1, percentil primario + "
                     "BCa, gate >=8 σ's, alpha=0,05 unica confirmatoria"),
            "H_g2": "descritiva (sem veredito)",
        },
        "H_g1_anti_persistencia_gray": {"n_sigma": len(sigs),
                                        "dado": c_g,
                                        "veredito": verdict_g1,
                                        "D_por_sigma": {
                                            s: tab[s]["D_minref_gray"]
                                            for s in sigs}},
        "H_g2_descritiva": h2,
        "tabelas": tab,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2,
                                   ensure_ascii=False), encoding="utf-8")
    print(f"\n[OK] {OUT_SERIES.name} (sha {_sha(OUT_SERIES)[:16]}…)")
    print(f"[OK] {OUT_JSON.name}")
    print(f"runtime: {round(time.time() - t0, 1)}s")
    print("=" * 70)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
