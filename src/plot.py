"""Reads results/metrics.csv and saves all plots to figures/."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, "results", "metrics.csv")
FIG = os.path.join(BASE, "figures")


def draw(ax, df, col, title, ylabel, ideal=False):
    for n, g in df.groupby("n"):
        ax.plot(g.p, g[col], marker="o", label=f"n = {n:.0e}")
    if ideal:
        ax.plot(df.p.unique(), df.p.unique(), "k--", label="Ideal linear speedup")
    ax.set_title(title)
    ax.set_xlabel("Number of processes (p)")
    ax.set_ylabel(ylabel)
    ax.set_xticks(sorted(df.p.unique()))
    ax.grid(True)
    ax.legend()


PLOTS = [
    ("T_P",        "Execution time vs p",   "Execution time (seconds)", False, "1_time_vs_p.png"),
    ("Speedup",    "Speedup vs p",          "Speedup (T_S / T_P)",      True,  "2_speedup_vs_p.png"),
    ("Efficiency", "Efficiency vs p",       "Efficiency (S / p)",       False, "3_efficiency_vs_p.png"),
    ("Overhead",   "Total overhead vs p",   "Total overhead T_o (seconds)", False, "4_overhead_vs_p.png"),
]


def run():
    df = pd.read_csv(CSV)
    os.makedirs(FIG, exist_ok=True)

    for col, title, ylabel, ideal, fname in PLOTS:
        fig, ax = plt.subplots(figsize=(6, 4))
        draw(ax, df, col, title, ylabel, ideal)
        fig.tight_layout()
        fig.savefig(os.path.join(FIG, fname), dpi=120)
        plt.close(fig)

    # Dashboard with all 4 plots
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    for ax, (col, title, ylabel, ideal, _) in zip(axes.flat, PLOTS):
        draw(ax, df, col, title, ylabel, ideal)
    fig.suptitle("Monte-Carlo Pi: Performance Dashboard")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "5_dashboard.png"), dpi=120)
    plt.close(fig)
    print("Plots saved to", FIG)


if __name__ == "__main__":
    run()
