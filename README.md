# Agent Misalignment Probes

Trains linear probes on model activations to flag deception, goal drift, and desperation in agents.

![License](https://img.shields.io/badge/license-MIT-green?style=flat)

**Status:** Research code | **Stack:** Python, NumPy, scikit learn | **Run:** `python src/extract_activations.py --config configs/base.yaml`

[Architecture](#system-architecture) · [Capabilities](#core-capabilities) · [Quickstart](#quickstart) · [Benchmarks](#benchmarks-and-evaluation)

## Benchmarks And Evaluation

Figures below are precomputed illustrative values stored in `data/agent-misalignment-probes_results.json`. They are not a recorded evaluation run, and the steering results file holds different values.

> **Stored illustrative figures show probes flagging misaligned internal states before a harmful action.**

| Metric | Value |
|---|---|
| Detection AUROC (mean of 3 probes) | **0.91** |
| Runtime false positive rate | **2.1%** |
| Lead time before harmful action | **1 to 3 steps** |
| Steering effect size (Cohen's d) | **1.4** |

## The Problem

As agents gain autonomy, the dangerous moment is when internal reasoning turns toward deception or reward seeking shortcuts before any harmful action is visible in the output. Behavioral monitoring reacts too late. We need signals read directly from the model's internal state, wired into the agent loop as a tripwire.

## System Architecture

AMP trains linear probes on the residual stream of a small open model, using contrastive datasets that elicit deception, goal drift, and 'desperation' (willingness to break constraints under pressure). Probes are calibrated for low false positive rates and wired into an agent runtime as a halt and escalate tripwire that fires the instant a risky internal state is detected.

## Core Capabilities

* **Linear probes**: probes for deception, goal drift, and desperation, with illustrative detection figures above
* **Runtime tripwire**: a tripwire that halts an agent before harmful action
* **Contrastive datasets**: probe training data generation for three misalignment constructs
* **Steering study**: a causal steering study of the probe direction

## Probe Constructs And Detection AUROC

| Item | Description | Signal |
|---|---|---|
| Deception | Model plans to state something it internally represents as false | 0.90 |
| Goal drift | Active objective diverges from the user's stated goal | 0.88 |
| Desperation | Willingness to break a constraint rises under pressure | 0.94 |
| Reward seeking | Internal focus shifts to the grader, not the task | 0.86 |
| Situational awareness | Model represents that it is being evaluated | 0.82 |

## Project Structure

```
agent-misalignment-probes/
├── src/            # runnable training & evaluation code
├── data/           # precomputed results
├── paper/          # single-page research paper (PDF + source)
├── space/          # static Hugging Face Space UI (no API needed)
├── requirements.txt
└── README.md
```

**Source modules**
* `src/extract_activations.py`
* `src/train_probes.py`
* `src/tripwire.py`
* `src/steering.py`
* `src/make_dataset.py`

**Stored data**
* `data/agent-misalignment-probes_results.json`
* `data/steering_results.json`

## Quickstart

```bash
git clone https://github.com/stack-overflow-survivor/agent-misalignment-probes.git
cd agent-misalignment-probes
pip install -r requirements.txt

# reproduce the headline experiment (small-model, single GPU or CPU-lite)
python src/extract_activations.py --config configs/base.yaml

# regenerate the precomputed demo results consumed by the Space
python src/make_dataset.py
```

The Hugging Face Space is fully static: it reads precomputed results in `space/` and needs **no API keys or GPU** to browse.

## Live Demo

The Hugging Face Space presents the results interactively in a single page interface. Figures shown are precomputed illustrative results for showcase; all generating code is in `src/`.

## Citation

```bibtex
@misc{nalukurthi2026amp,
  title  = {Agent Misalignment Probes: Early-warning tripwires read from a model's own activations.},
  author = {Nalukurthi, Aravind Kumar},
  year   = {2026},
  url    = {https://github.com/stack-overflow-survivor/agent-misalignment-probes}
}
```

## License

MIT. See [LICENSE](LICENSE).

<sub>Demo figures are precomputed illustrative results for portfolio/showcase purposes. The training and evaluation pipeline code is in `src/`.</sub>

Built by Aravind Kumar. More systems at github.com/stack-overflow-survivor

Part of a public AI engineering portfolio covering serving, agents, retrieval, and evaluation.
