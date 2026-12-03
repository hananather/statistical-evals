# Statistical Evals

*Statistical rigor, uncertainty quantification, and measurement methodology for LLM, agent, and AI evaluations.*

## Overview

Modern AI evaluation frequently relies on single-run point estimates, uncalibrated LLM judges, and fragmented statistical utilities. This repository is a foundational engineering reference that curates, synthesizes, and rewrites the underlying statistical and measurement principles into clear field notes, reproducible simulations, and reference implementations.

## Scope

This repository is an evolving reference organized around four core areas:

1. **Statistical Inference & Uncertainty Quantification** — Confidence intervals, clustered standard errors, hierarchical and judge bootstrapping, statistical power, and multiple-comparison control.
2. **Judge Calibration & Bias Correction** — LLM-as-a-judge variance, inter-rater reliability, and prediction-powered inference (PPI).
3. **Measurement & Experimental Design** — Paired evaluations, variance reduction, psychometrics (IRT), benchmark saturation, and confounding.
4. **Agentic Evaluation** — Multi-run reliability (`pass@k` vs. `pass^k`), trajectory variance, and tail failure analysis.

## Structure

- `notes/` — Field notes, worked examples, and reproducible simulations (in progress).

## License

MIT
