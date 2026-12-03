"""Monte Carlo study comparing naive vs. cluster-robust 95% confidence intervals.

Simulates an LLM or agent benchmark with M = 100 tasks and m = 10 rollouts per task
(1,000 rows per evaluation) across four within-question correlation (ICC) regimes:
  rho = 0.0  (i.i.d. tasks, identical pass probability)
  rho = 0.2  (mild task difficulty spread, noisy stochastic agent)
  rho = 0.5  (moderate task difficulty spread, tool-use agent)
  rho = 0.8  (strong task difficulty spread, coding benchmark)

Task pass probabilities are drawn from Beta(p * kappa, (1 - p) * kappa) with
kappa = (1 - rho) / rho, giving exact population mean p = 0.78 and exact ICC = rho.
"""

from __future__ import annotations

import numpy as np

SEED = 42
N_EVALS = 5_000
M_TASKS = 100
M_RUNS = 10
P_TRUE = 0.78
Z_CRIT = 1.96
T_CRIT_99 = 1.984217  # two-sided 95% critical value for df = M - 1 = 99
RHOS = (0.0, 0.2, 0.5, 0.8)


def simulate_regime(rng: np.random.Generator, rho: float) -> dict[str, float]:
    """Run N_EVALS simulated 100-task x 10-run evaluations at a given ICC rho."""
    if rho == 0.0:
        p_task = np.full((N_EVALS, M_TASKS), P_TRUE)
    else:
        kappa = (1.0 - rho) / rho
        p_task = rng.beta(P_TRUE * kappa, (1.0 - P_TRUE) * kappa, size=(N_EVALS, M_TASKS))

    passes = rng.binomial(M_RUNS, p_task)
    task_means = passes / M_RUNS  # shape: (N_EVALS, M_TASKS)
    p_hat = task_means.mean(axis=1)

    total_rows = M_TASKS * M_RUNS
    naive_se = np.sqrt(p_hat * (1.0 - p_hat) / total_rows)
    naive_hw = Z_CRIT * naive_se

    cluster_se = task_means.std(axis=1, ddof=1) / np.sqrt(M_TASKS)
    cluster_hw = T_CRIT_99 * cluster_se

    naive_cov = np.mean(np.abs(p_hat - P_TRUE) <= naive_hw)
    cluster_cov = np.mean(np.abs(p_hat - P_TRUE) <= cluster_hw)

    deff = 1.0 + (M_RUNS - 1) * rho
    n_eff = total_rows / deff

    out: dict[str, float] = {
        "rho": rho,
        "deff": deff,
        "n_eff": n_eff,
        "mean_p_hat": float(p_hat.mean()),
        "naive_cov": float(naive_cov),
        "cluster_cov": float(cluster_cov),
        "naive_hw_pp": float(naive_hw.mean() * 100.0),
        "cluster_hw_pp": float(cluster_hw.mean() * 100.0),
    }

    if rho == 0.8:
        # Find the first simulated eval where naive misses true p but cluster-robust covers it.
        naive_misses = np.abs(p_hat - P_TRUE) > naive_hw
        cluster_covers = np.abs(p_hat - P_TRUE) <= cluster_hw
        idx = int(np.flatnonzero(naive_misses & cluster_covers)[0])
        out["example_idx"] = float(idx)
        out["example_p_hat"] = float(p_hat[idx])
        out["example_naive_lo"] = float(p_hat[idx] - naive_hw[idx])
        out["example_naive_hi"] = float(p_hat[idx] + naive_hw[idx])
        out["example_cluster_lo"] = float(p_hat[idx] - cluster_hw[idx])
        out["example_cluster_hi"] = float(p_hat[idx] + cluster_hw[idx])

    return out


def main() -> None:
    rng = np.random.default_rng(SEED)
    print(f"Monte Carlo simulation: {N_EVALS:,} evals x ({M_TASKS} tasks x {M_RUNS} runs = {M_TASKS * M_RUNS:,} rows), true p = {P_TRUE:.0%}\n")
    header = (
        f"{'rho':>4}  {'DEFF':>5}  {'n_eff':>6}  {'mean p_hat':>10}  "
        f"{'naive cov':>10}  {'cluster cov':>11}  {'naive +/-':>10}  {'cluster +/-':>11}"
    )
    print(header)
    print("-" * len(header))

    example = None
    for rho in RHOS:
        res = simulate_regime(rng, rho)
        print(
            f"{res['rho']:4.1f}  {res['deff']:5.1f}  {res['n_eff']:6.0f}  "
            f"{res['mean_p_hat'] * 100:9.2f}%  {res['naive_cov'] * 100:9.1f}%  "
            f"{res['cluster_cov'] * 100:10.1f}%  {res['naive_hw_pp']:8.2f}pp  "
            f"{res['cluster_hw_pp']:9.2f}pp"
        )
        if rho == 0.8:
            example = res

    assert example is not None
    print("\nRepresentative coding-agent run (rho = 0.8):")
    print(f"  Run index:     {int(example['example_idx'])}")
    print(f"  Observed p_hat: {example['example_p_hat'] * 100:.1f}%")
    print(
        f"  Naive 95% CI:   [{example['example_naive_lo'] * 100:.1f}%, "
        f"{example['example_naive_hi'] * 100:.1f}%] (misses true {P_TRUE * 100:.1f}%)"
    )
    print(
        f"  Cluster 95% CI: [{example['example_cluster_lo'] * 100:.1f}%, "
        f"{example['example_cluster_hi'] * 100:.1f}%] (covers true {P_TRUE * 100:.1f}%)"
    )


if __name__ == "__main__":
    main()
