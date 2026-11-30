# PDC-A4-<RollNo>: Parallel Performance Analyzer

**Workload chosen:** Option 3 - Monte-Carlo estimation of pi.
Serial version vs. parallel version (Python `multiprocessing`), measured for
p = 1, 2, 4, 8 and n = 10^6, 10^7, 10^8 (5 runs each, median used).

## Machine specs
- CPU model: <fill in>
- Cores / threads: <fill in>
- RAM: <fill in>
- OS: <fill in>

## How to run (one command)
```
pip install -r requirements.txt && python src/main.py
```

## Results table
<paste the terminal METRICS TABLE here>

## Figures
![Time vs p](figures/1_time_vs_p.png)
![Speedup vs p](figures/2_speedup_vs_p.png)
![Efficiency vs p](figures/3_efficiency_vs_p.png)
![Overhead vs p](figures/4_overhead_vs_p.png)
![Dashboard](figures/5_dashboard.png)

## Analysis
<write at least 250 words using PDC terms: overhead sources (process creation,
data/result communication, scheduling), efficiency trends, scalability limits,
and what the speedup curve says about the parallel fraction.>
