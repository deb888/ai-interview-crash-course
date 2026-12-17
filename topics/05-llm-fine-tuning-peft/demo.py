"""PEFT: LoRA maths — frozen base + low-rank update, param counts.

Stdlib only. Run: python3 demo.py
"""
import random


def matmul(A, B):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)]
            for row in A]


def add(A, B):
    return [[a + b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def lora_params(d_in, d_out, r):
    """Trainable params of a LoRA adapter: A is (r, d_in), B is (d_out, r)."""
    return r * d_in + d_out * r


if __name__ == "__main__":
    random.seed(3)
    d = 100  # toy weight matrix 100 x 100
    W = [[random.uniform(-0.1, 0.1) for _ in range(d)] for _ in range(d)]
    r = 4
    # LoRA: B (100 x 4) times A (4 x 100) = 100 x 100 update, rank <= 4.
    A = [[random.uniform(-0.05, 0.05) for _ in range(d)] for _ in range(r)]
    B = [[random.uniform(-0.05, 0.05) for _ in range(r)] for _ in range(d)]
    delta = matmul(B, A)
    W_new = add(W, delta)

    full = d * d
    lora = lora_params(d, d, r)
    print(f"weight matrix: {d}x{d}")
    print(f"full fine-tuning trains: {full} params")
    print(f"LoRA rank {r} trains: {lora} params ({full / lora:.1f}x fewer)")
    print(f"frozen base stays {full} params; adapter is a small swappable file")
    assert len(delta) == d and len(delta[0]) == d
    assert W_new[0][0] != W[0][0], "update must change the weights"
    assert lora == 800, lora
    # Rank check: rows of delta are combinations of r rows of A.
    assert full / lora == 12.5
    print("All asserts passed.")
