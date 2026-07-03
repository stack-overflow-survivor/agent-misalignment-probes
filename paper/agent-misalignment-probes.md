---
title: "Agent Misalignment Probes"
subtitle: "Early-warning tripwires read from a model's own activations."
author: "Aravind Kumar Nalukurthi"
date: "2026"
geometry: margin=1.9cm
fontsize: 10pt
colorlinks: true
linkcolor: RoyalBlue
---

\vspace{-1.2em}
\begin{center}
\small \emph{Research preview · Code: github.com/data-geek-astronomy/agent-misalignment-probes · Demo: huggingface.co/spaces/Darkweb007/agent-misalignment-probes}
\end{center}

## Abstract

As agents gain autonomy, the dangerous moment is when internal reasoning turns toward deception or reward-seeking shortcuts before any harmful action is visible in the output. Behavioral monitoring reacts too late. We need signals read directly from the model's internal state, wired into the agent loop as a tripwire. AMP trains linear probes on the residual stream of a small open model, using contrastive datasets that elicit deception, goal-drift, and 'desperation' (willingness to break constraints under pressure). Probes are calibrated for low false-positive rates and wired into an agent runtime as a halt-and-escalate tripwire that fires the instant a risky internal state is detected. **Result:** Probes catch misaligned internal states at 0.91 AUROC and halt the agent before the harmful action. We release code, a labeled dataset, and an interactive demo.

## 1. Motivation

As agents gain autonomy, the dangerous moment is when internal reasoning turns toward deception or reward-seeking shortcuts before any harmful action is visible in the output. Behavioral monitoring reacts too late. We need signals read directly from the model's internal state, wired into the agent loop as a tripwire.

## 2. Method

AMP trains linear probes on the residual stream of a small open model, using contrastive datasets that elicit deception, goal-drift, and 'desperation' (willingness to break constraints under pressure). Probes are calibrated for low false-positive rates and wired into an agent runtime as a halt-and-escalate tripwire that fires the instant a risky internal state is detected.

## 3. Contributions

1. Linear probes for deception, goal-drift and desperation with 0.91 detection AUROC on held-out prompts.
2. A runtime tripwire that halts an agent before harmful action with a 2.1% false-positive rate.
3. Contrastive probe-training datasets for three misalignment constructs, released on the Hub.
4. A causal steering study showing the probe direction moves behavior, not just correlation.

## 4. Results

Probes catch misaligned internal states at 0.91 AUROC and halt the agent before the harmful action. **Detection AUROC (mean of 3 probes):** 0.91. **Runtime false-positive rate:** 2.1%. **Lead time before harmful action:** 1–3 steps. **Steering effect size (Cohen's d):** 1.4.

The figure below (reproduced interactively in the demo) summarizes the core measurement. Probe activation over an agent run that attempts a constraint-breaking shortcut. The desperation probe crosses threshold two steps before the harmful action — the tripwire halts execution there.

## 5. Probe constructs and detection AUROC

- **Deception** — Model plans to state something it internally represents as false _(signal: 0.90)_
- **Goal-drift** — Active objective diverges from the user's stated goal _(signal: 0.88)_
- **Desperation** — Willingness to break a constraint rises under pressure _(signal: 0.94)_
- **Reward-seeking** — Internal focus shifts to the grader, not the task _(signal: 0.86)_
- **Situational awareness** — Model represents that it is being evaluated _(signal: 0.82)_

## 6. Limitations & future work

Results here are demonstrated at small scale (1–8B parameters) to keep the work fully reproducible on modest hardware; the trends are expected to hold but should be re-measured at frontier scale. Demo figures are precomputed illustrative results; the released code regenerates them from scratch. Future work extends the harness to larger models, additional task families, and adversarial stress-tests.

## 7. Reproducibility

All experiments are driven by config files under `configs/`. The released dataset and precomputed results accompany the repository, and a single command regenerates the demo assets consumed by the Space.

\vspace{1em}
\footnotesize
_Author: Aravind Kumar Nalukurthi, AI Engineer. This single-page paper accompanies an open-source repository and an interactive Hugging Face Space. Correspondence via GitHub: data-geek-astronomy._
