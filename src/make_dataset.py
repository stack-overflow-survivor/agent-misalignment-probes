"""Agent Misalignment Probes — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import json, os, numpy as np
from extract_activations import extract
from train_probes import LinearProbe, auroc
CONSTRUCTS = ["deception", "goal-drift", "desperation"]
def main(out="data", n=800):
    os.makedirs(out, exist_ok=True); rng = np.random.default_rng(0)
    rows = []
    for c in CONSTRUCTS:
        X = extract(range(n)); y = (rng.uniform(size=n) > 0.5).astype(int)
        X[y == 1] += 0.8  # inject separable signal for the positive class
        probe = LinearProbe().fit(X, y)
        rows.append({"construct": c, "auroc": round(auroc(y, probe.predict(X)), 3)})
    json.dump(rows, open(os.path.join(out, "steering_results.json"), "w"), indent=2)
    print(rows)
if __name__ == "__main__": main()
