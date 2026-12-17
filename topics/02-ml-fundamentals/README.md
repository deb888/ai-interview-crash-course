# 02 — ML fundamentals

## Why interviewers ask it
Before LLMs, interviewers check you understand the basics that every
model sits on: train/test splits, overfitting, precision/recall, and why
accuracy can lie. Get these wrong and nothing downstream is credible.

## Key concepts (simple language)
- **Train / validation / test**: train fits, validation picks settings,
  test is used once at the end. Touching test during tuning is leakage.
- **Overfitting vs underfitting**: overfitting memorises training noise
  (train score high, test score low); underfitting is too simple for the
  pattern. More data and regularisation fight overfitting.
- **Precision / recall / F1**: precision = of the items flagged positive,
  how many were right; recall = of the truly positive items, how many
  were found. F1 is their harmonic mean. Use them when classes are
  imbalanced — accuracy lies there.
- **Confusion matrix**: a 2x2 table of true/false positives and negatives.
  Every classification metric comes from it.
- **Gradient descent**: nudge the weights a little against the slope of
  the loss, repeat. Learning rate too big = diverges; too small = crawls.
- **Regularisation (L1/L2)**: a penalty on large weights that keeps the
  model simpler and less likely to memorise noise.
- **Cross-validation**: split the data into k folds, train on k-1 and test
  on the held-out fold, rotate — a steadier estimate than one split.

## Must-know questions (one-line answers)
1. **Why not evaluate on training data?** — A model can memorise training
   data, so training score says nothing about new data.
2. **Accuracy 99% — is the model good?** — Not if 99% of the data is one
   class; a model that always predicts the majority class scores 99%.
3. **Precision vs recall — when does each matter?** — Precision when false
   alarms are costly (spam filter); recall when missing one is costly
   (fraud, disease screening).
4. **What is data leakage?** — Information from the test set or the
   future sneaks into training (e.g. scaling before the split), so offline
   scores look great and production fails.
5. **Bias vs variance?** — Bias is systematic error from a too-simple
   model; variance is error from memorising noise. Tune on validation.
6. **What does the learning rate do?** — It sets the step size in
   gradient descent; too large overshoots the minimum, too small is slow.
7. **L1 vs L2 regularisation?** — L2 shrinks all weights smoothly; L1 can
   push some weights to exactly zero, doing feature selection.
8. **Why split by time for time-series data?** — Random splits leak the
   future into training; only past data may predict future data.

## Study links (verified Dec 2026)
- HF LLM Course, Chapters 1–4 (Transformers, fine-tuning, sharing):
  https://huggingface.co/learn/llm-course
- HF Datasets docs — loading, mapping, streaming data:
  https://huggingface.co/docs/datasets
- HF smol course, Unit 2 (Evaluation — benchmarks and custom evaluation):
  https://huggingface.co/learn/smol-course
- Deep Q&A on leakage, imbalance and bias-variance lives in the companion
  repo `ai-engineer-interview-prep`, Round 1 Q1.33.

## Run the demo
```bash
python3 demo.py
```
Trains a tiny logistic regression from scratch (gradient descent, stdlib
only) on a toy 2-D dataset, then reports accuracy, precision, recall
and F1 on a held-out test set.
