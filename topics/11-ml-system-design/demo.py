"""ML system design: capacity planning with real arithmetic.

Stdlib only. Run: python3 demo.py
"""
import math


def plan_capacity(qps, tokens_per_request, price_per_1k_tokens,
                  tokens_per_sec_per_gpu=50):
    """Return tokens/sec, GPUs needed, and daily cost for a serving fleet."""
    tps = qps * tokens_per_request
    gpus = math.ceil(tps / tokens_per_sec_per_gpu)
    daily_tokens = tps * 86400
    daily_cost = daily_tokens / 1000 * price_per_1k_tokens
    return {"tokens_per_sec": tps, "gpus": gpus,
            "daily_tokens": daily_tokens, "daily_cost_usd": round(daily_cost, 2)}


def latency_budget(total_ms=2000):
    """Split a total latency budget across pipeline stages."""
    parts = {"retrieval_ms": 300, "rerank_ms": 200,
             "generation_ms": 1200, "overhead_ms": 300}
    assert sum(parts.values()) == total_ms
    return parts


def storage_estimate(num_chunks, dims, bytes_per_float=4):
    """Vector index size: chunks x dims x bytes, plus ~30% index overhead."""
    raw = num_chunks * dims * bytes_per_float
    return {"raw_gb": round(raw / 1e9, 2),
            "with_index_gb": round(raw * 1.3 / 1e9, 2)}


if __name__ == "__main__":
    plan = plan_capacity(qps=20, tokens_per_request=1500,
                         price_per_1k_tokens=0.002)
    print("20 QPS x 1500 tokens/req:")
    print("  tokens/sec:", plan["tokens_per_sec"])
    print("  GPUs needed (50 tok/s each):", plan["gpus"])
    print("  daily cost: $", plan["daily_cost_usd"])
    assert plan["tokens_per_sec"] == 30000
    assert plan["gpus"] == 600
    assert plan["daily_cost_usd"] == 5184.0

    print("latency budget (2s total):", latency_budget())

    store = storage_estimate(num_chunks=1_000_000, dims=768)
    print("1M chunks x 768 dims:", store)
    assert store["raw_gb"] == 3.07
    print("All asserts passed.")
