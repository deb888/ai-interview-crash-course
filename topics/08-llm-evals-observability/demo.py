"""LLM evals: a tiny eval-as-code harness with a CI-style gate.

Stdlib only. Run: python3 demo.py
"""
import sys
import time

# Golden set: (question, must_contain, must_not_contain)
GOLDEN = [
    ("How do I get a refund?", ["30 days"], ["90 days", "no refund"]),
    ("What is the delivery time?", ["business days"], ["tomorrow"]),
    ("How do I change my address?", ["support"], ["delete account"]),
]


def fake_system_answer(question):
    """Stand-in for the real RAG system under test."""
    answers = {
        "How do I get a refund?": "You can get a refund within 30 days.",
        "What is the delivery time?": "Delivery takes 3 to 5 business days.",
        "How do I change my address?": "Contact support to change it.",
    }
    return answers.get(question, "I don't know.")


def score(answer, must_contain, must_not_contain):
    """Deterministic scorer: required phrases present, banned absent."""
    low = answer.lower()
    missing = [p for p in must_contain if p.lower() not in low]
    banned = [p for p in must_not_contain if p.lower() in low]
    return not missing and not banned, missing, banned


def run_evals():
    results = []
    for question, must, banned in GOLDEN:
        start = time.perf_counter()
        answer = fake_system_answer(question)
        latency_ms = (time.perf_counter() - start) * 1000
        passed, missing, bad = score(answer, must, banned)
        results.append({"q": question, "pass": passed,
                        "latency_ms": round(latency_ms, 2),
                        "missing": missing, "banned": bad})
    return results


if __name__ == "__main__":
    results = run_evals()
    passed = sum(1 for r in results if r["pass"])
    for r in results:
        status = "PASS" if r["pass"] else "FAIL"
        print(f"[{status}] {r['q']}  ({r['latency_ms']} ms)")
        if not r["pass"]:
            print(f"       missing={r['missing']} banned={r['banned']}")
    rate = passed / len(results)
    print(f"pass rate: {passed}/{len(results)} = {rate:.0%}")
    assert passed == len(results), "golden set must be 100% to ship"
    # A broken answer fails the gate: prove the scorer catches it.
    ok, _, _ = score("Refunds take 90 days.", ["30 days"], ["90 days"])
    assert not ok
    print("All asserts passed — gate is green.")
    sys.exit(0 if rate == 1.0 else 1)
