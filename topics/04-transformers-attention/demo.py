"""Transformers: scaled dot-product attention in pure Python.

Stdlib only. Run: python3 demo.py
"""
import math


def softmax(row):
    m = max(row)
    exps = [math.exp(v - m) for v in row]
    total = sum(exps)
    return [e / total for e in exps]


def matvec(matrix, vec):
    return [sum(a * b for a, b in zip(row, vec)) for row in matrix]


def attention(queries, keys, values):
    """Attention(Q, K, V) = softmax(QK^T / sqrt(d)) V. One head."""
    d = len(keys[0])
    scale = math.sqrt(d)
    out = []
    for q in queries:
        scores = [sum(a * b for a, b in zip(q, k)) / scale for k in keys]
        weights = softmax(scores)
        out.append([sum(w * v[i] for w, v in zip(weights, values))
                    for i in range(len(values[0]))])
    return out


def positional_encoding(pos, d_model):
    """Sinusoidal encoding: even dims sin, odd dims cos, different rates."""
    pe = []
    for i in range(d_model):
        denom = 10000 ** (2 * (i // 2) / d_model)
        pe.append(math.sin(pos / denom) if i % 2 == 0 else math.cos(pos / denom))
    return pe


if __name__ == "__main__":
    # 3 tokens: "the", "cat", "sat" as tiny 2-D embeddings.
    tokens = {"the": [1.0, 0.0], "cat": [0.0, 1.0], "sat": [1.0, 1.0]}
    names = list(tokens)
    vecs = list(tokens.values())
    # Identity projections: Q = K = V = embeddings (teaching demo).
    out = attention(vecs, vecs, vecs)
    for name, vec in zip(names, out):
        print(f"attended '{name}':", [round(v, 3) for v in vec])
    # "cat" attends mostly to itself and "sat" (shared 1.0 dim), not "the".
    assert out[1][1] > out[1][0], "cat should weight its own dim most"
    # Attention weights for one query sum to 1.
    scores = [sum(a * b for a, b in zip(vecs[0], k)) / math.sqrt(2) for k in vecs]
    assert abs(sum(softmax(scores)) - 1.0) < 1e-9
    print("attention weights sum to 1.0: OK")

    pe0, pe1 = positional_encoding(0, 4), positional_encoding(1, 4)
    print("pos 0 encoding:", [round(v, 3) for v in pe0])
    print("pos 1 encoding:", [round(v, 3) for v in pe1])
    assert pe0 != pe1, "different positions must differ"
    print("All asserts passed.")
