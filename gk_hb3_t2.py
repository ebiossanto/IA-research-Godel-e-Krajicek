#!/usr/bin/env python3
"""T2 — H_b3 confirmatória + replicação H_b2 em grade nova (σ 6032..6071).

Pré-registro: doc `36_HB3_T2_PREREG.md` — hipóteses, grade, portões, seeds e
orçamento fixados NESTE código e no doc ANTES de qualquer execução dos σ
6032..6071 (C1; o hash do commit prova a ordem).

Reusa 100% da máquina validada da T1 (`gk_series_b`): gerador
`gen_tau_at_b`, coleta com checkpoint atômico, selftests (S1/S3/S4/S5/S6 +
DISJ), `acf_D`, `contrast_over_sigma` e `classify_dirn`. Nenhum arquivo da
T1 é modificado (R6 protege o par `gk_series_b_series.csv` /
`gk_series_b.json`); esta T2 grava em `gk_hb3_t2_series.csv` +
`gk_hb3_t2.json`.

Uso:
    python -u gk_hb3_t2.py --selftest-only   # bateria (~3min)
    python -u gk_hb3_t2.py                    # coleta + análise (~15h)
    python -u gk_hb3_t2.py --resume           # após interrupção (checkpoint)
    python -u gk_hb3_t2.py --analyze-only     # reanálise do CSV da T2

BUG (exit3) se o ASSERT `minref_exato >= d(vazia)` violar.
"""

import argparse
import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import gk_series_b as gsb

# ---------------- constantes do pré-registro (doc 36) ----------------

SIGMA0, SIGMA1 = 6032, 6072          # grade T2: S=40 (stop exclusivo)
SEED_BOOT_T2 = 20261201              # rng DEDICADO do bloco H_b3 (declarado)
GATE_USAVEIS = 12                    # n_usaveis mínimos (>=12/40)
GATE_PARES = 8                       # pares utilizáveis mínimos p/ veredito

OUT_SERIES = Path("gk_hb3_t2_series.csv")
OUT_JSON = Path("gk_hb3_t2.json")


def setup_grid():
    """Aponta a grade da T1 (gk_series_b) para a grade nova da T2.

    Só atributos de módulo lidos em tempo de execução por collect() /
    write_series() / analyze(); o arquivo `gk_series_b.py` NÃO muda.
    """
    gsb.STRUCT_SEEDS = range(SIGMA0, SIGMA1)
    gsb.GRID = [(s, r) for s in gsb.STRUCT_SEEDS for r in range(64)]
    gsb.OUT_SERIES = OUT_SERIES
    gsb.OUT_JSON = OUT_JSON


# ---------------- selftests (reusados da T1) ----------------

def run_selftests():
    s1 = gsb.selftest_bca_scipy()
    s3 = gsb.selftest_s3()
    s4 = gsb.selftest_s4()
    s6 = gsb.selftest_s6()
    smk = gsb.smoke_analyze()
    disj = gsb.check_disjoint()
    print(f"[S1] BCa vs scipy: {s1['status']} (diff={s1.get('max_diff')})")
    print(f"[S3] maquina completa: tipo-I={s3['S3a_tipo1']['exclusoes']}"
          f"/{s3['S3a_tipo1']['n']}={s3['S3a_tipo1']['taxa']:.3f} "
          f"(gate<=0.15) poder={s3['S3b_poder']['detectou']}/"
          f"{s3['S3b_poder']['n']} (gate>=7) {s3['status']}")
    print(f"[S4] metricas T=28: {s4['status']}")
    print(f"[S6] drat deterministico: {s6['status']} "
          f"({s6['run1']} vs {s6['run2']})")
    print(f"[S5] smoke analyze: {smk['status']}")
    print(f"[DISJ] grade T2 x (v2..v6 + tau_kup): {disj['status']} "
          f"interseccao={disj.get('interseccao')}")
    ok = (s1["status"] in ("OK", "scipy ausente — pulado")
          and s3["status"] == "OK" and s4["status"] == "OK"
          and s6["status"] == "OK" and smk["status"] == "OK"
          and disj["status"] in ("OK",
                                 "AVISO: CSVs anteriores ausentes — pulado"))
    return ok, {"S1_bca_scipy": s1, "S3_maquina": s3, "S4_metricas": s4,
                "S6_drat": s6, "S5_smoke": smk, "DISJ": disj}


# ---------------- bloco confirmatório H_b3 ----------------

def hb3_confirmatorio(results):
    """Δ = média_σ (D_drat − D_minref) sobre os pares da grade T2.

    dirn=+1 (drat persistente > minref anti-persistente). Gate: >=8 pares
    (abaixo: SEM_DADOS, sem veredito). rng dedicado SEED_BOOT_T2 — o
    bloco é reprodutível independente da ordem de chamadas do T1.
    """
    tab = results["tabelas"]
    pares = sorted((s for s in tab
                    if tab[s]["D_minref"] is not None
                    and tab[s]["D_drat"] is not None), key=int)
    rng = random.Random(SEED_BOOT_T2)
    if len(pares) >= GATE_PARES:
        vals = [tab[s]["D_drat"] - tab[s]["D_minref"] for s in pares]
        c = gsb.contrast_over_sigma(vals, rng)
        verdict = gsb.classify_dirn(c, +1)
    else:
        c, verdict = None, "SEM_DADOS"
    return {"enunciado": ("polaridade oposta em σ's NOVOS (6032-6071): "
                          "Δ = media(D_drat - D_minref) > 0; acf1 + D = "
                          "acf1(real) - media_1000 acf1(permutacoes); "
                          "bootstrap sobre σ (N_BOOT=1000, percentil 95% "
                          "primario + BCa); regra 2 niveis r5/r6; "
                          "dirn=+1; alpha=0,05 UNICA confirmatoria; "
                          "seed_boot_T2=20261201"),
            "gate_pares": f">={GATE_PARES}", "n_pares": len(pares),
            "pares": pares, "dado": c, "veredito": verdict,
            "D_drat_menos_D_minref": ({s: round(tab[s]["D_drat"]
                                                - tab[s]["D_minref"], 4)
                                       for s in pares} if pares else {})}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest-only", action="store_true")
    ap.add_argument("--analyze-only", action="store_true")
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    setup_grid()
    t0 = time.time()
    print("=" * 70)
    print("T2 — H_b3 CONFIRMATORIA + replicacao H_b2 "
          "(grade nova σ 6032..6071, doc 36)")
    print("=" * 70)

    ok, selftests = run_selftests()
    if not ok:
        print("[ABORTA] selftests da T2 reusados da T1: algum falhou")
        return 2
    if args.selftest_only:
        print("\n(--selftest-only: abortando antes do run)")
        return 0

    if args.analyze_only:
        if not OUT_SERIES.exists():
            print("[ERRO] --analyze-only sem CSV da T2")
            return 2
        rows = gsb.load_series_from_csv()
        print(f"\nre-usando {OUT_SERIES.name}: {len(rows)} linhas")
        mode = "analyze_only"
        viol_from_collect = 0
    else:
        existing = []
        if args.resume and OUT_SERIES.exists():
            existing = gsb.load_series_from_csv()
            grid_keys = {(gsb.FAM, str(s), str(r))
                         for s in gsb.STRUCT_SEEDS for r in range(64)}
            foreign = [(r["family"], r["param"], r["seed"])
                       for r in existing
                       if (r["family"], r["param"], r["seed"])
                       not in grid_keys]
            if foreign:
                print(f"[ERRO] checkpoint com {len(foreign)} linhas fora "
                      f"da grade T2: {foreign[:5]} — abortando")
                return 2
            print(f"--resume: {len(existing)} instancias do checkpoint",
                  flush=True)
        rows, viol_from_collect = gsb.collect(existing)
        gsb.write_series(rows)
        mode = ("resume+collect+analyze" if existing
                else "collect+analyze")

    results = gsb.analyze(rows)      # H_b1/H_b2/tabelas/ASSERT (máquina T1)
    h3 = hb3_confirmatorio(results)
    n_us = results["H_b1_viabilidade"]["n_usaveis"]
    verdict_b1 = ("CONFIRMADA" if n_us >= GATE_USAVEIS else
                   "SEM_DADOS" if n_us < 8 else "REFUTADA")
    h2r = results["H_b2_estrutura"]  # dirn=-1 já embutido (replicação)
    if viol_from_collect:
        print(f"[BUG] {viol_from_collect} violacoes do ASSERT na coleta")
        return 3

    print("\n--- T2 (pré-registro doc 36) ---")
    print(f"  H_b1T2 (viabilidade >= {GATE_USAVEIS}/40): {verdict_b1} "
          f"(n_usaveis={n_us})")
    print(f"  H_b2R (replicacao dirn=-1): {h2r['veredito']} "
          f"(n={h2r['n_sigma']})")
    print(f"  H_b3 (PRIMARIA, dirn=+1): {h3['veredito']} "
          f"(pares={h3['n_pares']}/{GATE_PARES} gate)")

    meta = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat()
                         .replace("+00:00", "Z"),
        "mode": mode,
        "seed": gsb.SEED, "seed_boot_T1": gsb.SEED_BOOT,
        "seed_boot_T2": SEED_BOOT_T2,
        "n_boot": gsb.N_BOOT, "b_shuf": gsb.B_SHUF,
        "config": f"k={gsb.K} w={gsb.W} depth={gsb.DEPTH} (nvars=7)",
        "max_aux": gsb.MAX_AUX,
        "grade": (f"family={gsb.FAM}, σ={SIGMA0}..{SIGMA1 - 1} "
                  f"(S=40, NOVOS), b_rank=0..T_σ-1 (lex), DISJ sondas "
                  f"5000-5004, grade T1 6000-6031 e r2..τk↑"),
        "runtime_s": round(time.time() - t0, 1),
        "caveats": [
            ("Pré-registro: hipóteses/portões/grade/seeds fixados neste "
             "código e no doc 36_ ANTES do run (C1)."),
            ("Seletividade de σ's 'sujos' (referee A1 do doc 35) se "
             "reproduz: mesma regra pré-declarada de exclusão por "
             "censura — denunciada aqui."),
            ("Blocos H_b1/H_b2 de results['...'] saem com wording da T1 "
             "(string '/32'); os gates reais da T2 são os do "
             "pre_registro_T2 abaixo."),
            ("Orçamento: ~46 s/inst (T1) x ~1160 inst ≈ 15h; "
             "wall-clock teto 20h — estourou, INTERROMPER e registrar "
             "(não aumentar MAX_AUX)."),
            ("H_b2R = replicação em σ's novos (rótulo 'replicação', não "
             "descoberta; α=0,05 separado, sem correção — declarado)."),
            ("σ's do piloto (6000-6031) FORA da T primária (já "
             "inspecionados); pooling T1+T2 só descritivo."),
            ("N1+N2; sem N4; não é EF; não é lower bound."),
        ],
    }
    payload = {
        "metadata": {**meta,
                     "data_source": ("gk_hb3_t2.py (T2 — H_b3 "
                                     "confirmatória em grade nova)"),
                     "instances": {"rows": len(rows),
                                   "censuras": results["_diag"]
                                   ["censuras_total"],
                                   "n_sigma": results["_diag"]["n_sigma"],
                                   "n_usaveis": n_us},
                     "selftests": selftests,
                     "csv": OUT_SERIES.name,
                     "csv_sha256": gsb._sha(OUT_SERIES),
                     "sha_note": "sha256 bytes normalizados CRLF->LF"},
        "pre_registro_T2": {
            "H_b3_PRIMARIA": (">=8 pares (σ novos 6032-6071): "
                              "media(D_drat - D_minref) > 0, dirn=+1, "
                              "percentil primario + BCa, alpha=0,05"),
            "H_b2R": ("replicação dirn=-1 em σ's novos (mesma máquina "
                      "da T1; rótulo replicação)"),
            "H_b1T2": f">={GATE_USAVEIS}/40 σ's utilizáveis",
            "ASSERT": "minref_exato >= d(vazia) por instancia",
            "doc": "36_HB3_T2_PREREG.md (commit anterior ao run)",
        },
        "H_b3_confirmatoria": h3,
        "H_b1T2": {"n_usaveis": n_us, "veredito": verdict_b1,
                   "gate": f">={GATE_USAVEIS}/40"},
        "H_b2R_replicacao": {"veredito": h2r["veredito"],
                             "n_sigma": h2r["n_sigma"],
                             "dirn": -1, "dado": h2r["dado"]},
        "results_gsb_T1_machine": results,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2,
                                   ensure_ascii=False), encoding="utf-8")
    print(f"\n[OK] {OUT_SERIES.name} (sha {gsb._sha(OUT_SERIES)[:16]}…)")
    print(f"[OK] {OUT_JSON.name}")
    print(f"runtime: {meta['runtime_s']}s")
    print("=" * 70)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
