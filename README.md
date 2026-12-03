# Statistical Evaluation of AI Systems

Statistical methods for evaluating LLMs, agents, and generative AI systems.

## Contents

1. [Motivation](#motivation)
2. [The Binomial Model](#the-binomial-model)
3. [Point Estimates](#point-estimates)
4. [Sampling Variability](#sampling-variability)

## Motivation

A benchmark comes out for a new model or agent and reports 78% vs. 84%. Before we can draw any conclusions from those two numbers, we need to know two things: how much those scores could change if we simply reran the evaluation, and whether we compared the two models in a fair way.

We do not need to reinvent the wheel to answer this. Over a century of statistics, experimental design, and measurement theory already provides the tools we need. We start from the ground up with the simplest statistical model of an evaluation.

## The Binomial Model

Suppose we run Model A on $n = 10$ independent pass/fail tasks and observe 7 passes (`1`) and 3 failures (`0`). Each task has a binary outcome (a Bernoulli trial) with some unknown underlying probability $p$ of passing (the estimand we actually want to know).

If the tasks are independent and share that same pass probability $p$, the total number of passes $X$ follows a binomial distribution:

$$X \sim \mathrm{Binomial}(n = 10, p)$$

![Binomial model of binary evaluation trials](diagrams/binomial-eval.png)

## Point Estimates

When an evaluation reports 78% vs. 84%, each reported number is not the true pass rate $p$. It is a single-number summary computed from one sample (a point estimate, written $\hat{p}$):

$$\hat{p} = \frac{\text{successes}}{\text{trials}} = \frac{X}{n}$$

A percentage on its own hides the sample size behind it. Observing 7 out of 10, 70 out of 100, and 7,000 out of 10,000 all produce the exact same point estimate $\hat{p} = 70\%$, yet as $n$ grows, our estimate concentrates more tightly around the true $p$ (a consequence of the law of large numbers).

![Point estimates across sample sizes](diagrams/point-estimates.png)

## Sampling Variability

Because $\hat{p}$ comes from a finite sample of trials, rerunning the exact same model produces different scores (sampling variability). Suppose we evaluate Model A three times on $n = 50$ cases and observe 41/50 (82%), 38/50 (76%), and 43/50 (86%).

Model A did not get worse on run 2 and better on run 3. All three numbers are estimates of the same underlying success rate $p$.

![Sampling variability across three evaluation runs](diagrams/sampling-variability.png)

Zooming in to individual tasks shows why this happens in LLM and agentic evaluations. Even when we run the exact same questions each time, stochastic decoding, tool calls, and multi-turn trajectories mean the model can flip between pass and fail on the very same task across runs (within-item rollout variance).

![Task-level outcomes flipping across two evaluation runs](diagrams/task-level-variability.png)

One pattern stands out right away: the fewer tasks we evaluate on, the more the score will shift from run to run (the spread of $\hat{p}$ is governed by the standard error, which shrinks at rate $1/\sqrt{n}$ as sample size grows). Next, we will quantify that spread formally.

## License

MIT
