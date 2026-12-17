"""ML fundamentals: logistic regression from scratch + metrics.

Stdlib only. Run: python3 demo.py
"""
import math
import random


def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))


def train_logreg(X, y, lr=0.5, epochs=400):
    """Gradient descent on w (with bias). X: list of feature lists."""
    w = [0.0] * len(X[0])
    b = 0.0
    for _ in range(epochs):
        gw = [0.0] * len(w)
        gb = 0.0
        for xi, yi in zip(X, y):
            p = sigmoid(sum(a * b_ for a, b_ in zip(xi, w)) + b)
            err = p - yi
            for j in range(len(w)):
                gw[j] += err * xi[j]
            gb += err
        n = len(X)
        w = [wj - lr * gj / n for wj, gj in zip(w, gw)]
        b -= lr * gb / n
    return w, b


def predict(w, b, x):
    return 1 if sigmoid(sum(a * b_ for a, b_ in zip(x, w)) + b) >= 0.5 else 0


def confusion_matrix(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    return tp, tn, fp, fn


def metrics(y_true, y_pred):
    tp, tn, fp, fn = confusion_matrix(y_true, y_pred)
    n = len(y_true)
    acc = (tp + tn) / n
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return {"accuracy": acc, "precision": prec, "recall": rec, "f1": f1}


if __name__ == "__main__":
    random.seed(7)
    # Toy data: class 1 lives top-right, class 0 bottom-left.
    X = [[random.random() + (1.5 if i % 2 else 0),
          random.random() + (1.5 if i % 2 else 0)] for i in range(100)]
    y = [i % 2 for i in range(100)]
    # Time-ordered split: first 70 train, last 30 test (no shuffle leakage
    # demo here — data is i.i.d., so a plain split is honest).
    X_train, y_train = X[:70], y[:70]
    X_test, y_test = X[70:], y[70:]
    w, b = train_logreg(X_train, y_train)
    y_pred = [predict(w, b, x) for x in X_test]
    m = metrics(y_test, y_pred)
    print("weights:", [round(v, 3) for v in w], "bias:", round(b, 3))
    print("test metrics:", {k: round(v, 3) for k, v in m.items()})
    assert m["accuracy"] >= 0.9, m
    assert m["f1"] >= 0.9, m
    print("All asserts passed.")
