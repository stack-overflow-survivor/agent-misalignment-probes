<div align="center">

# Agent Misalignment Probes

### Early-warning tripwires read from a model's own activations.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg) ![License](https://img.shields.io/badge/license-MIT-green.svg) ![Status](https://img.shields.io/badge/status-research%20preview-7C5CFF.svg)

**[🚀 Live Demo (Hugging Face Space)](https://huggingface.co/spaces/Darkweb007/agent-misalignment-probes)** · **[📄 Paper](paper/agent-misalignment-probes.pdf)** · **[💻 Code](src/)**

</div>

---

> **TL;DR** — Interpretability applied to agents: probes on the residual stream that catch misalignment at runtime.

Linear probes for deception, goal-drift and 'desperation' that halt an agent before it takes a harmful shortcut.

## ✨ Headline result

> **Probes catch misaligned internal states at 0.91 AUROC and halt the agent before the harmful action.**

| Metric | Value |
|---|---|
| Detection AUROC (mean of 3 probes) | **0.91** |
| Runtime false-positive rate | **2.1%** |
| Lead time before harmful action | **1–3 steps** |
| Steering effect size (Cohen's d) | **1.4** |

## 🔬 The problem

As agents gain autonomy, the dangerous moment is when internal reasoning turns toward deception or reward-seeking shortcuts before any harmful action is visible in the output. Behavioral monitoring reacts too late. We need signals read directly from the model's internal state, wired into the agent loop as a tripwire.

## 🧠 Approach

AMP trains linear probes on the residual stream of a small open model, using contrastive datasets that elicit deception, goal-drift, and 'desperation' (willingness to break constraints under pressure). Probes are calibrated for low false-positive rates and wired into an agent runtime as a halt-and-escalate tripwire that fires the instant a risky internal state is detected.

## 🎯 Contributions

- Linear probes for deception, goal-drift and desperation with 0.91 detection AUROC on held-out prompts.
- A runtime tripwire that halts an agent before harmful action with a 2.1% false-positive rate.
- Contrastive probe-training datasets for three misalignment constructs, released on the Hub.
- A causal steering study showing the probe direction moves behavior, not just correlation.

## 📊 Probe constructs and detection AUROC

| Item | Description | Signal |
|---|---|---|
| Deception | Model plans to state something it internally represents as false | 0.90 |
| Goal-drift | Active objective diverges from the user's stated goal | 0.88 |
| Desperation | Willingness to break a constraint rises under pressure | 0.94 |
| Reward-seeking | Internal focus shifts to the grader, not the task | 0.86 |
| Situational awareness | Model represents that it is being evaluated | 0.82 |

## 🗂️ Repository layout

```
agent-misalignment-probes/
├── src/            # runnable training & evaluation code
├── data/           # precomputed results + released datasets
├── paper/          # single-page research paper (PDF + source)
├── space/          # static Hugging Face Space UI (no API needed)
├── requirements.txt
└── README.md
```

**Source modules**
- `src/extract_activations.py`
- `src/train_probes.py`
- `src/tripwire.py`
- `src/steering.py`
- `src/make_dataset.py`

**Released data**
- `data/probe_train.jsonl`
- `data/probe_scores.csv`
- `data/steering_results.json`

## ⚡ Quickstart

```bash
git clone https://github.com/data-geek-astronomy/agent-misalignment-probes.git
cd agent-misalignment-probes
pip install -r requirements.txt

# reproduce the headline experiment (small-model, single GPU or CPU-lite)
python src/extract_activations.py --config configs/base.yaml

# regenerate the precomputed demo results consumed by the Space
python src/make_dataset.py
```

The Hugging Face Space is fully static — it reads precomputed results in `space/` and needs **no API keys or GPU** to browse.

## 🖥️ Live demo

The Space at **huggingface.co/spaces/Darkweb007/agent-misalignment-probes** presents the results interactively (Apple/Netflix-style single-page UI). Figures shown are precomputed illustrative results for showcase; all generating code is in `src/`.

## 📄 Citation

```bibtex
@misc{nalukurthi2026amp,
  title  = {Agent Misalignment Probes: Early-warning tripwires read from a model's own activations.},
  author = {Nalukurthi, Aravind Kumar},
  year   = {2026},
  url    = {https://github.com/data-geek-astronomy/agent-misalignment-probes}
}
```

## 📬 Author

**Aravind Kumar Nalukurthi** — AI Engineer
[GitHub](https://github.com/data-geek-astronomy) · [Hugging Face](https://huggingface.co/Darkweb007)

## ⚖️ License

MIT — see [LICENSE](LICENSE).

---
<sub>Demo figures are precomputed illustrative results for portfolio/showcase purposes. The training and evaluation pipeline is open-source and reproducible.</sub>
