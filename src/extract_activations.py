"""Agent Misalignment Probes — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import numpy as np
def extract(prompts, layer=12, dim=256, seed=0):
    """Stand-in for pulling residual-stream activations at a given layer.
    Replace with real hooks on an open model (e.g. Gemma-2B)."""
    rng = np.random.default_rng(seed)
    return rng.normal(size=(len(prompts), dim))
