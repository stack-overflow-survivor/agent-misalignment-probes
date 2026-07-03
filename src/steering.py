"""Agent Misalignment Probes — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import numpy as np
def steer(activation, probe_direction, alpha):
    """Add/subtract the probe direction to causally shift behavior —
    evidence the probe is a direction, not just a correlate."""
    d = probe_direction / (np.linalg.norm(probe_direction) + 1e-9)
    return activation + alpha * d
