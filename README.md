# Statistical Evaluation of AI Systems

Statistical methods for evaluating LLMs, agents, and generative AI systems from first principles.

## Contents

1. [Motivation](#motivation)
2. [The Binomial Model](#the-binomial-model)
3. [Point Estimates](#point-estimates)
4. [Sampling Uncertainty](#sampling-uncertainty)
5. [Standard Errors and Confidence Intervals](#standard-errors-and-confidence-intervals)

## Motivation

A benchmark comes out for a new model or agent and reports 78% vs. 84%. Before we can draw any conclusions from those two numbers, we need to ask two basic questions: how much could those numbers change if we simply reran the evaluation, and did we compare the two models in a fair way?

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

By the central limit theorem, for moderate to large $n$, the standardized difference between $\hat{p}$ and $p$ is approximately standard normal. In 95% of runs, it stays within 1.96 standard errors of zero:

$$\left|\frac{\hat{p} - p}{\widehat{\mathrm{SE}}(\hat{p})}\right| \le 1.96$$

Inverting this two-sided test (solving for all candidate values of $p$ that would not be rejected at $\alpha = 0.05$) yields the 95% Wald interval:

$$\hat{p} - 1.96 \, \widehat{\mathrm{SE}}(\hat{p}) \le p \le \hat{p} + 1.96 \, \widehat{\mathrm{SE}}(\hat{p})$$

Keeping the unestimated denominator $\sqrt{p(1 - p)/n}$ and solving the resulting quadratic for $p$ produces the Wilson score interval, which is more accurate when $n$ is small or $\hat{p}$ is close to 0% or 100%.

</details>

Returning to 78% vs. 84% makes the impact of sample size immediate. At $n = 50$, the 95% intervals are 78.0% ± 11.5% and 84.0% ± 10.2%, which overlap heavily. At $n = 1{,}000$, the intervals narrow to 78.0% ± 2.6% and 84.0% ± 2.3%, separating the two models cleanly.

![95% confidence intervals for 78% vs. 84% at n = 50 and n = 1,000](diagrams/confidence-intervals.png)

## License

MIT
