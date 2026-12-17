"""Deep learning: a tiny MLP trained from scratch learns XOR.

Stdlib only. Run: python3 demo.py
"""
import math
import random


def relu(z):
    return max(0.0, z)


def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))


class MLP:
    """2 inputs -> 4 hidden ReLU units -> 1 sigmoid output."""

    def __init__(self, seed=1):
        random.seed(seed)
        self.W1 = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(4)]
        # Small positive bias: keeps ReLU units alive at the start.
        # With b1 = 0, units whose weights are all negative never fire,
        # get zero gradient, and the net stalls in a bad local minimum.
        self.b1 = [0.1] * 4
        self.W2 = [random.uniform(-1, 1) for _ in range(4)]
        self.b2 = 0.0

    def forward(self, x):
        h = [relu(sum(w * xi for w, xi in zip(row, x)) + b)
             for row, b in zip(self.W1, self.b1)]
        return sigmoid(sum(w * hi for w, hi in zip(self.W2, h)) + self.b2), h

    def train(self, X, y, lr=0.5, epochs=5000):
        for _ in range(epochs):
            for x, target in zip(X, y):
                out, h = self.forward(x)
                # Output layer gradient (sigmoid + binary cross-entropy).
                d_out = out - target
                gW2 = [d_out * hi for hi in h]
                gb2 = d_out
                # Hidden layer: chain rule through ReLU.
                dh = [d_out * w for w in self.W2]
                dh = [g if hi > 0 else 0.0 for g, hi in zip(dh, h)]
                gW1 = [[g * xi for xi in x] for g in dh]
                gb1 = dh
                self.W2 = [w - lr * g for w, g in zip(self.W2, gW2)]
                self.b2 -= lr * gb2
                self.W1 = [[w - lr * g for w, g in zip(row, grow)]
                           for row, grow in zip(self.W1, gW1)]
                self.b1 = [b - lr * g for b, g in zip(self.b1, gb1)]


if __name__ == "__main__":
    X = [[0, 0], [0, 1], [1, 0], [1, 1]]
    y = [0, 1, 1, 0]  # XOR: same inputs -> 0, different -> 1
    net = MLP()
    net.train(X, y)
    preds = [round(net.forward(x)[0], 3) for x in X]
    print("XOR predictions:", preds, "(want ~0, ~1, ~1, ~0)")
    assert preds[0] < 0.1 and preds[3] < 0.1
    assert preds[1] > 0.9 and preds[2] > 0.9
    print("All asserts passed — the MLP learned XOR.")
