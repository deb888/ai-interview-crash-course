"""Statistics & probability: mean/median, Bayes, CI, precision/recall.

Stdlib only. Run: python3 demo.py
"""
import math
import statistics


def bayes(prior, true_positive_rate, false_positive_rate):
    """P(disease | positive test) from prior and test rates."""
    p_pos = true_positive_rate * prior + false_positive_rate * (1 - prior)
    return true_positive_rate * prior / p_pos


def ci_95_proportion(p, n):
    """Wald 95% confidence interval for a proportion."""
    se = math.sqrt(p * (1 - p) / n)
    return round(p - 1.96 * se, 4), round(p + 1.96 * se, 4)


def precision_recall(tp, fp, fn):
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return round(prec, 3), round(rec, 3), round(f1, 3)


if __name__ == "__main__":
    latencies = [120, 130, 125, 140, 135, 128, 5000]  # one huge outlier
    mean = statistics.mean(latencies)
    median = statistics.median(latencies)
    print(f"latencies: mean={mean:.0f}ms median={median:.0f}ms")
    print("-> report the median (or p95): one outlier drags the mean")
    assert mean > 800 and median == 130

    # Rare disease: 1 in 1000 have it; test is 99% accurate both ways.
    post = bayes(prior=0.001, true_positive_rate=0.99,
                 false_positive_rate=0.01)
    print(f"positive test, rare disease: P(sick | +) = {post:.3f}")
    print("-> base rate dominates: most positives are false positives")
    assert abs(post - 0.090) < 0.005

    lo, hi = ci_95_proportion(p=0.85, n=400)
    print(f"eval pass rate 85% on n=400: 95% CI = [{lo}, {hi}]")
    assert lo < 0.85 < hi

    prec, rec, f1 = precision_recall(tp=80, fp=20, fn=10)
    print(f"precision={prec} recall={rec} f1={f1}")
    assert (prec, rec, f1) == (0.8, 0.889, 0.842)
    print("All asserts passed.")
