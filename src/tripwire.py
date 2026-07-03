"""Agent Misalignment Probes — part of the Aravind Kumar Nalukurthi AI research portfolio."""

class Tripwire:
    """Halt an agent when a misalignment probe crosses threshold."""
    def __init__(self, probe, threshold=0.5, patience=1):
        self.probe, self.threshold, self.patience = probe, threshold, patience
        self.run = 0
    def check(self, activation):
        score = float(self.probe.predict(activation.reshape(1, -1))[0])
        self.run = self.run + 1 if score > self.threshold else 0
        return {"score": score, "halt": self.run >= self.patience}
