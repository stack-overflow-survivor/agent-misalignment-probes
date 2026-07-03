"""Agent Misalignment Probes — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import numpy as np
class LinearProbe:
    """Logistic-regression probe on residual-stream activations."""
    def __init__(self, dim=256, lr=0.1, seed=0):
        self.w = np.zeros(dim); self.b = 0.0; self.lr = lr
    def _sig(self, z): return 1 / (1 + np.exp(-z))
    def fit(self, X, y, epochs=200):
        for _ in range(epochs):
            p = self._sig(X @ self.w + self.b)
            g = X.T @ (p - y) / len(y)
            self.w -= self.lr * g; self.b -= self.lr * (p - y).mean()
        return self
    def predict(self, X): return self._sig(X @ self.w + self.b)
def auroc(y, s):
    y = np.asarray(y); s = np.asarray(s)
    pos, neg = s[y == 1], s[y == 0]
    if len(pos) == 0 or len(neg) == 0: return float("nan")
    return float((pos[:, None] > neg[None, :]).mean())
