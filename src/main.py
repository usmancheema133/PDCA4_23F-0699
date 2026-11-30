"""Runs everything: timing -> metrics -> plots.   Usage: python src/main.py [--quick]
Workload: Option 3 - Monte-Carlo estimation of pi."""
import os, sys, csv, time
import numpy as np
from multiprocessing import Pool

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_CSV = os.path.join(BASE, "results", "raw_timings.csv")

SIZES = [10**6, 10**7, 10**8]
PROCS = [1, 2, 4, 8]
RUNS = 5
CHUNK = 10**6   # generate samples in blocks to keep memory small


def count_hits(n, seed):
    """Count random points (x, y) that fall inside the unit quarter-circle."""
    rng = np.random.default_rng(seed)
    hits, left = 0, n
    while left > 0:
        m = min(CHUNK, left)
        x = rng.random(m)
        y = rng.random(m)
        hits += int(np.count_nonzero(x * x + y * y <= 1.0))
        left -= m
    return hits


def serial_pi(n):
    return 4.0 * count_hits(n, 0) / n


def parallel_pi(n, p):
    # Split the n samples among p workers (each gets its own seed)
    parts = [n // p + (1 if i < n % p else 0) for i in range(p)]
    with Pool(p) as pool:
        hits = pool.starmap(count_hits, [(parts[i], i + 1) for i in range(p)])
    return 4.0 * sum(hits) / n


def timed(func, *args):
    t0 = time.perf_counter()
    func(*args)
    return time.perf_counter() - t0


def main():
    global SIZES, RUNS
    if "--quick" in sys.argv:          # small test mode
        SIZES, RUNS = [10**5, 10**6, 10**7], 2

    os.makedirs(os.path.dirname(RAW_CSV), exist_ok=True)
    with open(RAW_CSV, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["workload", "n", "p", "run", "time_sec"])
        for n in SIZES:
            # Serial version (this is T_S)
            for r in range(1, RUNS + 1):
                t = timed(serial_pi, n)
                w.writerow(["serial", n, 1, r, t])
            print(f"n={n:.0e} serial done")
            # Parallel version for each p
            for p in PROCS:
                for r in range(1, RUNS + 1):
                    t = timed(parallel_pi, n, p)
                    w.writerow(["parallel", n, p, r, t])
                print(f"n={n:.0e} p={p} done")
    print("Saved", RAW_CSV)

    import metrics, plot
    metrics.run()
    plot.run()


if __name__ == "__main__":
    main()
