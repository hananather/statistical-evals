# Further Reading and Research Roadmap

This document curates high-signal papers in statistics, econometrics, psychometrics, and machine learning that build directly on the foundations in [README.md](README.md).

## 1. Anthropic's Statistical Evals Paper and How It Differs

The closest practical companion to this repository is Evan Miller (2024), "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations" (Anthropic, https://arxiv.org/abs/2411.00640).

Both documents treat LLM evaluations as finite-sample statistical experiments rather than deterministic leaderboards. The table below summarizes where Miller (2024) extends beyond the introductory scope of our README.

| Topic | This Guide (README) | Miller (2024) |
| :--- | :--- | :--- |
| Population framing | Introduces an unknown true pass rate $p$ estimated by $\hat{p}$ | Formalizes benchmark questions as a random sample from a super-population of tasks |
| Score types | Starts with binary pass/fail Bernoulli trials | Covers general bounded and continuous question scores $s_i$ alongside binary outcomes |
| Clustering structure | Focuses on repeated runs $m$ per question using Kish's design effect and question-mean standard errors | Derives general cluster-robust sandwich standard errors for groups of related questions (shared reading passages, contexts, or templates) |
| Paired comparisons | Introduces McNemar's test on single-run binary disagreements | Uses paired question-level differences $s_{A,i} - s_{B,i}$ combined directly with cluster-robust standard errors |
| Repeated runs | Treats repeated runs primarily as clustering that shrinks effective sample size | Frames resampling answers and next-token log-probabilities as variance-reduction levers without temperature hacks |
| Sample-size planning | Lists power analysis as a future direction | Gives explicit power analysis and minimum detectable effect ($\delta$) formulas for benchmark sizing |

The single highest-leverage extension from Miller (2024) is combining Section 7 (clustering) and Section 10 (pairing) into one estimator: compute per-cluster mean differences between Model A and Model B, then apply a paired cluster-robust standard error.

## 2. Foundational Papers in Statistics and Econometrics

These papers establish the mathematical guarantees behind the intervals, clustering adjustments, and sampling warnings in this repository.

### Binomial Confidence Intervals and Coverage

- **Lawrence D. Brown, T. Tony Cai, and Anirban DasGupta (2001)**, "Interval Estimation for a Binomial Proportion", Statistical Science, 16(2), 101-133. Proves why the Wald interval exhibits erratic coverage even at moderate sample sizes and shows why the Wilson score and Agresti-Coull intervals dominate in practice.
- **Edwin B. Wilson (1927)**, "Probable Inference, the Law of Succession, and Statistical Inference", Journal of the American Statistical Association, 22(158), 209-212. Original four-page derivation of the Wilson score interval by inverting the binomial test without plugging $\hat{p}$ into the standard error first.

### Clustered Data and Cluster-Robust Resampling

- **Leslie Kish (1965)**, Survey Sampling, John Wiley & Sons. Classical source of the design effect $\mathrm{DEFF} = 1 + (m - 1)\rho$ and effective sample size $n_{\mathrm{eff}}$ for clustered sampling designs.
- **A. Colin Cameron, Jonah B. Gelbach, and Douglas L. Miller (2008)**, "Bootstrap-Based Improvements for Inference with Clustered Errors", Review of Economics and Statistics, 90(3), 414-427. Explains why naive row-level resampling fails under clustering and analyzes cluster-level bootstrap methods when the number of clusters is moderate or small.

### Sequential Testing and Optional Stopping

- **Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, and Jasjeet Sekhon (2021)**, "Time-uniform, nonparametric, nonasymptotic confidence sequences", The Annals of Statistics, 49(2), 1055-1080 (https://arxiv.org/abs/1810.08240). Develops time-uniform confidence sequences that remain valid at arbitrary stopping times, solving the peeking problem when engineers monitor evaluations continuously and stop early.

### Adaptive Overfitting and Benchmark Reuse

- **Cynthia Dwork, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, and Aaron Roth (2015)**, "The reusable holdout: Preserving validity in adaptive data analysis", Science, 349(6248), 636-638. Formalizes how repeated prompt, scaffold, or model iteration against one static test set breaks statistical validity and introduces reusable holdout mechanisms inspired by differential privacy.

## 3. High-Impact ML, NLP, and AI Evaluation Papers

These papers connect classical statistical theory directly to modern LLM benchmarks, automated judges, and multi-model leaderboards.

### Debiasing LLM-as-a-Judge with Prediction-Powered Inference

- **Anastasios N. Angelopoulos, Stephen Bates, Clara Fannjiang, Michael I. Jordan, and Tijana Zrnic (2023)**, "Prediction-powered inference", Science, 382(6671), 669-674. Shows how to combine abundant biased machine-learning predictions with a small gold-standard labeled set to obtain provably valid confidence intervals and hypothesis tests.
- **Pierre Boyeau, Anastasios N. Angelopoulos, Tianle Li, Nir Yosef, Jitendra Malik, and Michael I. Jordan (2024)**, "AutoEval Done Right: Using Synthetic Data for Model Evaluation" (https://arxiv.org/abs/2403.07008). Applies prediction-powered inference directly to LLM-as-a-judge evaluation, correcting judge bias with a small human-graded calibration split to tighten confidence intervals at lower labeling cost.

### Psychometrics and Item Response Theory for Efficient Benchmarks

- **Felipe Maia Polo, Lucas Weber, Leshem Choshen, Yuekai Sun, Gongjun Xu, and Mikhail Yurochkin (2024)**, "tinyBenchmarks: evaluating LLMs with fewer examples", ICML 2024 (https://arxiv.org/abs/2402.14992). Uses Item Response Theory (IRT) difficulty and discrimination parameters to estimate full-benchmark scores from roughly 100 anchor questions.
- **Pedro Rodriguez, Joe Barrow, Alexander Hoyle, John P. Lalor, Robin Jia, and Jordan Boyd-Graber (2021)**, "Evaluation Examples Are Not Equally Informative: How Should That Change NLP Leaderboards?", ACL-IJCNLP 2021. Applies Bayesian IRT to NLP leaderboards to weight informative items, flag noisy annotations, and improve model ranking reliability.

### Statistical Power and Paired Significance Testing in ML and NLP

- **Dallas Card, Peter Henderson, Urvashi Khandelwal, Robin Jia, Kyle Mahowald, and Dan Jurafsky (2020)**, "With Little Power Comes Great Responsibility", EMNLP 2020. Audits statistical power across flagship NLP benchmarks and shows how frequently standard evaluation sets are too small to detect realistic gains.
- **Rotem Dror, Gili Baumer, Segev Shlomov, and Roi Reichart (2018)**, "The Hitchhiker's Guide to Testing Statistical Significance in Natural Language Processing", ACL 2018. Practical decision protocol for choosing significance tests across binary, continuous, and multi-run NLP evaluation setups.
- **Thomas G. Dietterich (1998)**, "Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms", Neural Computation, 10(7), 1895-1923. Classic empirical study of McNemar's test versus paired $t$-tests and cross-validation tests, showing where naive tests inflate Type I error.

### Pairwise Preference Arenas and Multi-Model Rankings

- **Ralph Allan Bradley and Milton E. Terry (1952)**, "Rank Analysis of Incomplete Block Designs: I. The Method of Paired Comparisons", Biometrika, 39(3/4), 324-345. Foundational probability model mapping pairwise win/loss outcomes among three or more competitors into latent skill scores.
- **Wei-Lin Chiang et al. (2024)**, "Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference", ICML 2024 (https://arxiv.org/abs/2403.04132). Applies the Bradley-Terry model and bootstrap confidence intervals to large-scale pairwise human preference evaluations of LLMs.

## 4. Roadmap for Future Additions to This Repository

These six modules represent the natural next chapters building on Sections 1 through 10 of [README.md](README.md):

1. **Paired clustered standard errors:** Combine Section 7 (clustering) and Section 10 (pairing) to compare two agents across $M$ shared tasks with $m$ runs per task using per-task differences $d_q = \bar{y}_{q,B} - \bar{y}_{q,A}$.
2. **Power analysis and minimum detectable effect:** Add sample-size curves showing how many tasks $M$ are needed to detect a 2, 4, or 6 percentage point gain at 80% power under paired vs. unpaired designs.
3. **Prediction-powered inference for LLM judges:** Add a simulation and diagram showing how a small human-graded calibration split removes LLM-judge bias while preserving valid 95% coverage.
4. **Always-valid confidence sequences:** Contrast fixed-horizon intervals against time-uniform confidence sequences when peeking at an evaluation as tasks stream in.
5. **Item Response Theory and benchmark design:** Visualize how item difficulty and discrimination affect how much information each benchmark question contributes.
6. **Multi-model comparisons and multiple testing:** Cover Bradley-Terry ratings for three or more models alongside Holm-Bonferroni and Benjamini-Hochberg false discovery rate control.
