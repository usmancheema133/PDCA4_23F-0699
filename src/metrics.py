"""Reads results/raw_timings.csv and computes all performance metrics."""
import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_CSV = os.path.join(BASE, "results", "raw_timings.csv")
OUT_CSV = os.path.join(BASE, "results", "metrics.csv")


def speedup(ts, tp):        return ts / tp
def efficiency(s, p):       return s / p
def cost(p, tp):            return p * tp
def overhead(p, tp, ts):    return p * tp - ts
def serial_fraction(s, p):
    # Amdahl: f = (1/S - 1/p) / (1 - 1/p); undefined when p = 1
    return np.nan if p == 1 else (1 / s - 1 / p) / (1 - 1 / p)


def run():
    df = pd.read_csv(RAW_CSV)
    med = df.groupby(["workload", "n", "p"])["time_sec"].median().reset_index()
    ts_map = med[med.workload == "serial"].set_index("n")["time_sec"]

    rows = []
    for _, r in med[med.workload == "parallel"].iterrows():
        n, p, tp = int(r.n), int(r.p), r.time_sec
        ts = ts_map[n]
        s = speedup(ts, tp)
        rows.append({"n": n, "p": p, "T_S": ts, "T_P": tp, "Speedup": s,
                     "Efficiency": efficiency(s, p), "Cost": cost(p, tp),
                     "Overhead": overhead(p, tp, ts),
                     "SerialFraction": serial_fraction(s, p)})
    out = pd.DataFrame(rows)
    out.to_csv(OUT_CSV, index=False)

    print("\n=== METRICS TABLE ===")
    print(out.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

    # Bonus: smallest tested n that keeps E >= 0.6 for each p
    print("\n=== BONUS: problem size needed for E >= 0.6 ===")
    for p in sorted(out.p.unique()):
        ok = out[(out.p == p) & (out.Efficiency >= 0.6)]
        if len(ok):
            print(f"p={p}: n >= {int(ok.n.min()):.0e} keeps E >= 0.6")
        else:
            print(f"p={p}: E >= 0.6 not reached for the tested n (need larger n)")
    return out


if __name__ == "__main__":
    run()
