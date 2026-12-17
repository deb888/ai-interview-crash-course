"""MLOps: a miniature model registry + blue-green + canary + rollback.

Stdlib only. Run: python3 demo.py
"""
import hashlib
import json


class Registry:
    """Versioned models: {name: {version: {metrics, artefact_hash}}}."""

    def __init__(self):
        self.models = {}

    def register(self, name, version, metrics, artefact):
        digest = hashlib.sha256(artefact.encode()).hexdigest()[:12]
        self.models.setdefault(name, {})[version] = {
            "metrics": metrics, "artefact_sha": digest}
        return digest

    def get(self, name, version):
        return self.models[name][version]


class Deployment:
    """Blue-green with canary: traffic splits, rollback on error breach."""

    def __init__(self, live_version):
        self.live = live_version
        self.canary = None
        self.canary_traffic = 0.0

    def start_canary(self, version, traffic=0.05):
        self.canary = version
        self.canary_traffic = traffic
        return f"canary {version} at {traffic:.0%} traffic"

    def report_canary(self, error_rate, threshold=0.02):
        if self.canary is None:
            return "no canary running"
        if error_rate > threshold:
            dropped = self.canary
            self.canary, self.canary_traffic = None, 0.0
            return f"ROLLBACK: canary {dropped} error {error_rate:.1%} > {threshold:.0%}"
        return f"canary healthy at error {error_rate:.1%}"

    def promote(self):
        if self.canary is None:
            return "nothing to promote"
        self.live, self.canary = self.canary, None
        self.canary_traffic = 0.0
        return f"promoted; live is now {self.live}"


if __name__ == "__main__":
    reg = Registry()
    h1 = reg.register("support-bot", "v1", {"eval_pass": 0.94}, "weights-v1")
    h2 = reg.register("support-bot", "v2", {"eval_pass": 0.97}, "weights-v2")
    print("registered v1 sha:", h1, "| v2 sha:", h2)
    assert h1 != h2 and reg.get("support-bot", "v2")["metrics"]["eval_pass"] == 0.97

    dep = Deployment("v1")
    print(dep.start_canary("v2", traffic=0.05))
    print(dep.report_canary(0.05))  # bad canary -> rollback
    assert dep.live == "v1" and dep.canary is None

    print(dep.start_canary("v2", traffic=0.05))
    print(dep.report_canary(0.005))  # healthy canary
    print(dep.promote())
    assert dep.live == "v2"
    print("All asserts passed.")
