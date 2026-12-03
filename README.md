# Statistical Evaluation of AI Systems

Statistical methods for evaluating LLMs, agents, and generative AI systems from first principles.

## Contents

1. [Motivation](#motivation)
2. [The Binomial Model](#the-binomial-model)
3. [Point Estimates](#point-estimates)
4. [Sampling Uncertainty](#sampling-uncertainty)
5. [Standard Errors and Confidence Intervals](#standard-errors-and-confidence-intervals)
6. [Coverage and the Wilson Interval](#coverage-and-the-wilson-interval)
7. [Clustered Data and Effective Sample Size](#clustered-data-and-effective-sample-size)

## Motivation

A benchmark comes out for a new model or agent and reports 78% vs. 84%. Before we can draw any conclusions from those two numbers, we need to ask two basic questions: how much could those numbers change if we simply reran the evaluation, and did we compare the two models in a fair way?

Every model or agent has an unknown true pass rate $p$ across the tasks we care about. Running an evaluation produces one finite-sample estimate $\hat{p}$ of that unknown rate, and rerunning the evaluation produces a different estimate.

![Unknown true pass rate vs. observed evaluation estimate](diagrams/parameter-vs-estimate.png)

We do not need to invent new mathematics to answer this. Over a century of statistics, experimental design, and measurement theory already solves these problems. We start from the simplest case and build up one piece at a time.

## The Binomial Model

Consider running Model A on $n = 10$ independent pass/fail tasks and observing 7 passes (`1`) and 3 failures (`0`). Each task is a binary outcome (a Bernoulli trial) with an unknown probability $p$ that Model A passes a single task (the estimand).

When the tasks are independent and share the same pass probability $p$, the total number of passes $X$ follows a binomial distribution:

$$X \sim \mathrm{Binomial}(n = 10, p)$$

![Binomial model of binary evaluation trials](diagrams/binomial-eval.png)

## Point Estimates

We never observe the true probability $p$ directly. We only observe the fraction of tasks that passed in a run (a point estimate, denoted $\hat{p}$):

$$\hat{p} = \frac{\text{successes}}{\text{trials}} = \frac{X}{n}$$

Both 78% and 84% are point estimates. A bare percentage hides the sample size $n$. Observing 7 out of 10, 70 out of 100, and 7,000 out of 10,000 all yield $\hat{p} = 70\%$, even though they carry very different amounts of evidence. As $n$ grows, $\hat{p}$ converges to the true $p$ (the law of large numbers).

![Point estimates across sample sizes](diagrams/point-estimates.png)

## Sampling Uncertainty

Because $\hat{p}$ comes from a finite sample, it differs from the unknown $p$ on any given run (sampling error). Rerunning the exact same model therefore produces different point estimates across runs (sampling variability, or sampling uncertainty).

Suppose we run Model A three times on $n = 50$ cases and observe 41/50 (82%), 38/50 (76%), and 43/50 (86%). Model A did not get worse on run 2 and improve on run 3. All three numbers estimate the same underlying pass rate $p$.

![Sampling variability across three evaluation runs](diagrams/sampling-variability.png)

Zooming into individual tasks shows why this happens in LLM and agentic evaluations. Even on the exact same set of questions, stochastic decoding, tool calls, and multi-turn trajectories can flip a task between pass and fail across runs (within-item rollout variance).

![Task-level outcomes flipping across two evaluation runs](diagrams/task-level-variability.png)

The size of the evaluation determines how much a single task changes the score. On $n = 10$ tasks, moving from 8/10 (80%) to 9/10 (90%) is a 10 percentage point change. On $n = 1{,}000$ tasks, moving from 800/1,000 (80.0%) to 801/1,000 (80.1%) is a 0.1 percentage point change. Each task carries weight $1/n$ in the average (its single-observation influence).

![Effect of flipping one task at n = 10 vs. n = 1,000](diagrams/sample-size-sensitivity.png)

This brings us back to 78% vs. 84%. A single model just swung 10 percentage points (76% to 86%) on 50 cases. Could a 6 percentage point gap between two models just be ordinary sampling variability?

## Standard Errors and Confidence Intervals

To quantify sampling uncertainty, statisticians use standard errors and confidence intervals.

Return to Model A from run 1 above: 41 passes out of $n = 50$ tasks gives $\hat{p} = 41/50 = 82\%$. For $n$ independent Bernoulli trials, the estimated standard error of $\hat{p}$ is:

$$\widehat{\mathrm{SE}}(\hat{p}) = \sqrt{\frac{\hat{p}(1 - \hat{p})}{n}} = \sqrt{\frac{0.82 \times 0.18}{50}} \approx 0.054$$

That is 5.4 percentage points. Because $n$ sits inside the square root, the standard error shrinks at rate $1/\sqrt{n}$. Increasing $n$ by 100x cuts the standard error by 10x. Cutting uncertainty in half requires 4x as many tasks.

<details>
<summary><strong>Derivation: where the standard error formula comes from</strong></summary>

Each binary task has variance $p(1 - p)$. Adding $n$ independent trials multiplies the variance by $n$, and dividing by $n$ to form the average divides the variance by $n^2$. Taking the square root gives the standard error.

![First-principles derivation of the binomial standard error](diagrams/se-derivation.png)

</details>

Research papers usually report a confidence interval rather than a standard error alone. A confidence interval gives a plausible range around $\hat{p}$ that captures its sampling uncertainty. The simplest starting point is the 95% Wald interval:

$$\hat{p} \pm 1.96 \, \widehat{\mathrm{SE}}(\hat{p})$$

For Model A (41/50 = 82%), the 95% Wald interval is 0.82 ± 0.106, or `[0.71, 0.93]`. The unknown true pass rate $p$ is fixed, and the interval shifts with each new evaluation run. Across many repeated evaluations under the same setup, 95% of these intervals cover $p$ and 5% miss it.

![Wald 95% confidence interval calculation and repeated-run coverage](diagrams/wald-coverage.png)

<details>
<summary><strong>Aside: from standard error to a 95% confidence interval (test inversion)</strong></summary>

Under the central limit theorem, inverting the two-sided test at $\alpha = 0.05$ produces the 95% Wald interval.

![Central limit theorem and test inversion for the 95% Wald interval](diagrams/clt-test-inversion.png)

</details>

Returning to 78% vs. 84% makes the impact of sample size immediate. At $n = 50$, the 95% intervals are 78.0% ± 11.5% and 84.0% ± 10.2%, which overlap heavily. At $n = 1{,}000$, the intervals narrow to 78.0% ± 2.6% and 84.0% ± 2.3%, separating the two models cleanly.

![95% confidence intervals for 78% vs. 84% at n = 50 and n = 1,000](diagrams/confidence-intervals.png)

## Coverage and the Wilson Interval

A 95% confidence interval promises 95% nominal coverage across repeated runs. Different interval formulas achieve different actual coverage. When actual coverage falls below 95%, the interval suffers from undercoverage and produces false confidence. When actual coverage exceeds 95%, it suffers from overcoverage and is wider than necessary.

The Wald interval suffers from severe undercoverage when $n$ is small or when $\hat{p}$ is close to 0% or 100%. Consider running the same model and prompt across $n = 20$ repeated trials (each trial is one fresh rollout on that fixed prompt, distinct from running once across $n$ different questions). At 19/20 passes (95%), the Wald interval reaches 104.6%, outside the valid probability range. At 20/20 passes (100%), the estimated standard error becomes zero and the Wald interval collapses to `[100%, 100%]`.

![Comparison of Wald and Wilson 95% confidence intervals near 100%](diagrams/wald-vs-wilson.png)

The Wilson score interval fixes both failures by inverting the binomial test without plugging $\hat{p}$ into the denominator first. For a 95% interval ($z = 1.96$), it pulls the center slightly toward 50% (similar to adding about 2 passes and 2 failures), adds a small $z^2 / (4n^2)$ floor so width never collapses to zero, and keeps both endpoints strictly inside `[0%, 100%]`.

![Intuition and anatomy of the Wilson 95% confidence interval](diagrams/wilson-intuition.png)

<details>
<summary><strong>Q&A: What if we observe 0 failures in our eval? (The Rule of Three)</strong></summary>

Observing 0 failures in $n$ independent trials does not prove the true failure rate $f$ is zero. Asking what failure rate $f$ still has a 5% chance of producing 0 failures gives a quick one-sided 95% upper bound of $3 / n$ (the rule of three). For 0 failures in 200 trials, the true failure rate can still be as high as 1.5%.

![Rule of three derivation and zero-failure probability curve for 200 trials](diagrams/rule-of-three.png)

</details>

## Clustered Data and Effective Sample Size

Suppose we evaluate a model on 100 benchmark questions and run each question 10 times. That produces 1,000 rows, but it is not a sample of 1,000 independent observations.

The 10 runs on the same question share the same prompt and difficulty, so their outcomes are correlated (clustered data). Treating all 1,000 rows as independent understates the standard error and produces intervals that are too narrow.

To measure how many independent observations the dataset is actually worth, statisticians divide total rows by the design effect:

$$\mathrm{DEFF} = 1 + (m - 1)\rho, \qquad n_{\mathrm{eff}} = \frac{\text{total rows}}{\mathrm{DEFF}}$$

Here $m$ is the number of runs per question and $\rho$ is the correlation between runs on the same question (the intraclass correlation coefficient, or ICC). At $m = 10$ and $\rho = 0.2$, the design effect is 2.8, so 1,000 rows carry the statistical weight of only 357 independent observations.

![Clustered evaluation runs and effective sample size](diagrams/effective-sample-size.png)

When every question gets the same number of runs ($m = 10$), the overall pass rate $\hat{p}$ remains an unbiased estimate of the true pass rate $p$. Treating all 1,000 rows as independent does not bias $\hat{p}$, but it understates the standard error and causes severe undercoverage.

To measure that breakdown across realistic agentic regimes, [simulations/clustered_coverage.py](simulations/clustered_coverage.py) runs 5,000 simulated evaluations of 100 tasks $\times$ 10 runs at a true pass rate of 78%. Across every correlation level, the mean $\hat{p}$ stays at 78.0%. Naive 1,000-row 95% confidence intervals hold at 94.7% coverage when runs are independent ($\rho = 0.0$), then drop to 75.7% for noisy rollouts ($\rho = 0.2$), 59.5% for tool-use agents ($\rho = 0.5$), and 51.3% for deterministic coding agents ($\rho = 0.8$). Cluster-robust 95% confidence intervals stay near the 95% target across all four regimes (95.0%, 94.8%, 94.5%, and 94.2%).

![Monte Carlo simulation of naive versus cluster-robust 95% confidence interval coverage](diagrams/clustered-simulation.png)

<details>
<summary><strong>In practice: computing clustered standard errors without guessing correlation</strong></summary>

You do not need to guess $\rho$ to compute a valid standard error on clustered evaluation runs. Average the $m$ binary outcomes inside each question $q = 1, \dots, M$ to get one score $\bar{y}_q \in [0, 1]$ per question, then compute the standard error across those $M$ independent question means:

$$\hat{p} = \frac{1}{M}\sum_{q=1}^{M} \bar{y}_q, \qquad \widehat{\mathrm{SE}}_{\mathrm{cluster}}(\hat{p}) = \sqrt{\frac{1}{M(M - 1)} \sum_{q=1}^{M} (\bar{y}_q - \hat{p})^2}$$

If you use the bootstrap, resample questions with replacement (keeping all $m$ runs of each sampled question together) rather than resampling individual rows. Adding more runs per question ($m$) shrinks within-question rollout noise, but only adding more distinct questions ($M$) shrinks between-question difficulty variance.

</details>

## License

MIT
