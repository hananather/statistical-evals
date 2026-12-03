# Statistical Evaluation of AI Systems

Statistical methods for evaluating LLMs, agents, and generative AI systems from first principles.

## Contents

1. [Motivation](#motivation)
2. [The Binomial Model](#the-binomial-model)
3. [Point Estimates](#point-estimates)
4. [Sampling Variability](#sampling-variability)
5. [Sample Size and the Square-Root Law](#sample-size-and-the-square-root-law)

## Motivation

A benchmark comes out for a new model or agent and reports 78% vs. 84%. Before we can draw any conclusions from those two numbers, we need to ask two basic questions: how much could those numbers change if we simply reran the evaluation, and did we compare the two models in a fair way?

We do not need to invent new mathematics to answer this. Over a century of statistics, experimental design, and measurement theory already solves these problems. The trick is to start from the simplest possible mechanism and build up one piece at a time.

## The Binomial Model

Strip an evaluation down to its simplest case: we run Model A on $n = 10$ independent pass/fail tasks and get 7 passes (`1`) and 3 failures (`0`). Each task is a binary outcome (a Bernoulli trial) governed by some hidden probability $p$ that Model A passes a single task (the estimand we actually want to know).

If the tasks are independent and each has the same pass probability $p$, then counting the total passes $X$ gives a binomial distribution:

$$X \sim \mathrm{Binomial}(n = 10, p)$$

![Binomial model of binary evaluation trials](diagrams/binomial-eval.png)

## Point Estimates

We never get to see the true $p$ directly. All we observe is the fraction of tasks that passed in one run (a point estimate, written $\hat{p}$):

$$\hat{p} = \frac{\text{successes}}{\text{trials}} = \frac{X}{n}$$

That is all 78% and 84% really are: point estimates. And a bare percentage throws away critical information because it hides $n$. Getting 7 out of 10, 70 out of 100, and 7,000 out of 10,000 all print out as $\hat{p} = 70\%$, even though they carry completely different amounts of evidence. As $n$ grows, $\hat{p}$ settles closer and closer to the true $p$ (the law of large numbers).

![Point estimates across sample sizes](diagrams/point-estimates.png)

## Sampling Variability

Because $\hat{p}$ is measured from a finite sample, running the exact same model again gives a different number (sampling variability). Suppose we run Model A three times on $n = 50$ cases and get 41/50 (82%), 38/50 (76%), and 43/50 (86%).

Model A did not get worse on run 2 and suddenly recover on run 3. Nothing changed about the model. All three numbers are just different draws estimating the exact same underlying success rate $p$.

![Sampling variability across three evaluation runs](diagrams/sampling-variability.png)

Zooming into individual tasks shows why this happens in LLM and agentic evaluations. Even when we feed the model the exact same set of questions, stochastic decoding, tool calls, and multi-turn trajectories can flip a single task between pass and fail from one run to the next (within-item rollout variance).

![Task-level outcomes flipping across two evaluation runs](diagrams/task-level-variability.png)

## Sample Size and the Square-Root Law

Why does a small evaluation jump around so much while a large one barely budges? Look at what happens when a single task flips from fail to pass.

On $n = 10$ tasks, going from 8/10 to 9/10 moves the score from 80% to 90%, a 10 percentage point jump. On $n = 1{,}000$ tasks, going from 800/1,000 to 801/1,000 moves the score from 80.0% to 80.1%, a 0.1 percentage point nudge. Every individual task carries weight $1/n$ in the average (its single-observation influence, or bounded difference).

![Effect of flipping one task at n = 10 vs. n = 1,000](diagrams/sample-size-sensitivity.png)

Here is the subtle catch. Making $n$ 100 times larger shrinks the impact of one flipped task by 100x, from 10% down to 0.1%, yet the overall run-to-run noise does not shrink by 100x. With 100 times as many tasks, there are also 100 times as many chances for random flips. Independent flips partially cancel each other out like steps in a random walk, so the variance of the average shrinks as $1/n$:

$$\mathrm{Var}(\hat{p}) = \frac{p(1 - p)}{n}, \qquad \mathrm{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{n}}$$

The typical size of a random fluctuation from run to run (the standard error, $\mathrm{SE}(\hat{p})$) shrinks at rate $1/\sqrt{n}$. Increasing $n$ by 100x only cuts the error bars by 10x, and cutting uncertainty in half always requires 4x as many tasks.

## License

MIT
