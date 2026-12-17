# 03 — Deep learning

## Why interviewers ask it
Transformers are neural networks. If you cannot explain a gradient, an
activation or why training diverges, transformer questions become
reciting, not understanding.

## Key concepts (simple language)
- **Neuron**: weighted sum of inputs + bias, passed through an activation
  function. A network is many of these stacked in layers.
- **Activation functions**: ReLU (0 below zero, linear above — the
  default), sigmoid (squashes to 0–1, used for binary outputs), tanh
  (-1 to 1), GELU (the smooth one transformers use).
- **Backpropagation**: the chain rule applied layer by layer — the loss
  gradient flows backwards so every weight knows how much it contributed
  to the error.
- **Vanishing / exploding gradients**: in deep nets, gradients shrink or
  grow exponentially through layers; ReLU, careful initialisation and
  normalisation are the fixes.
- **Dropout**: randomly switch off neurons during training so the network
  cannot rely on any single one — a regulariser.
- **Batch / layer normalisation**: rescale activations so training is
  stable and faster; transformers use layer norm.
- **Optimisers**: SGD is plain gradient descent; Adam keeps a moving
  average of gradients and their squares, so each weight gets its own
  adaptive step — the default for transformers.

## Must-know questions (one-line answers)
1. **Why ReLU instead of sigmoid in hidden layers?** — Sigmoid saturates
   and its gradient vanishes; ReLU keeps a gradient of 1 for positive
   inputs, so deep nets train.
2. **What is backpropagation, in one sentence?** — The chain rule: the
   error gradient is passed backwards layer by layer to update every
   weight in proportion to its contribution.
3. **Why does a deep network fail to train?** — Usually vanishing or
   exploding gradients; fix with ReLU/GELU, good initialisation,
   normalisation and residual connections.
4. **What is a residual connection and why does it help?** — It adds the
   input of a layer to its output, giving gradients a shortcut past the
   layer so very deep nets still train.
5. **Dropout at test time?** — No: dropout is training-only; at test time
   all neurons are on (weights are effectively scaled to match).
6. **Adam vs SGD?** — Adam adapts the step per weight and usually trains
   faster out of the box; tuned SGD can generalise slightly better.
7. **Why normalise inputs?** — Features on wildly different scales make
   the loss surface stretched, so gradient descent zig-zags; normalised
   inputs train faster and stabler.
8. **What is the loss for classification?** — Cross-entropy: it penalises
   confident wrong answers heavily and rewards the true class.

## Study links (verified Dec 2026)
- HF LLM Course, Chapter 1 (Transformer models) and Chapter 3 (fine-tuning):
  https://huggingface.co/learn/llm-course
- HF Deep RL Course — neural nets in RL agents, Units 1–3:
  https://huggingface.co/learn/deep-rl-course
- HF Transformers docs — model classes and Trainer:
  https://huggingface.co/docs/transformers

## Run the demo
```bash
python3 demo.py
```
A tiny MLP (2 inputs → 4 hidden ReLU units → 1 sigmoid output) trained
from scratch with backprop learns XOR — the classic problem a single
linear layer cannot solve.
