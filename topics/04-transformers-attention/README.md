# 04 — Transformers & attention

## Why interviewers ask it
The transformer is the architecture behind every LLM. "Explain attention"
is the single most-asked question in AI interviews — it is also the one
most candidates fumble.

## Key concepts (simple language)
- **Self-attention**: every token looks at every other token and decides
  how much each matters, in one step. That is how "it" finds "animal"
  across a sentence.
- **Query, Key, Value (Q/K/V)**: for each token, the query asks "what am
  I looking for?", the key says "what do I contain?", the value is the
  content passed on. Score = query·key; the scores weight the values.
- **Scaled dot-product attention**: softmax(QKᵀ / √d) · V. The √d scaling
  stops the scores from growing so large that softmax saturates.
- **Multi-head attention**: run attention several times in parallel with
  different learned projections, then combine — each head can track a
  different kind of relationship (syntax, coreference, position).
- **Positional encoding**: attention itself has no sense of order, so a
  position signal is added to each token embedding (learned or sinusoidal).
- **Encoder vs decoder**: encoders read the whole input at once (BERT —
  good for classification); decoders generate left-to-right, each token
  seeing only the past (GPT — good for generation).
- **Why transformers beat LSTMs**: attention is parallel across positions
  (fast on GPUs) and long-range links are one step away, not passed
  through a fading recurrent state. Cost: attention is quadratic in
  sequence length.

## Must-know questions (one-line answers)
1. **What is attention, in one sentence?** — A weighted average of all
   tokens' values, where the weights come from how well each token's key
   matches the current token's query.
2. **Why divide by √d?** — Without scaling, dot products grow with
   dimension, softmax saturates, and gradients vanish.
3. **What are Q, K, V actually?** — Learned linear projections of the
   same token embeddings, playing three roles: asking, matching, carrying
   content.
4. **Why multi-head instead of one big head?** — Different heads can
   specialise (one tracks subject-verb, another tracks position), and
   their outputs are combined.
5. **How does a transformer know word order?** — It doesn't, inherently —
   positional encodings are added to embeddings to inject order.
6. **Encoder vs decoder — when is each used?** — Encoder (BERT) for
   understanding/classification; decoder (GPT) for generation; both for
   translation (encoder-decoder).
7. **Why is attention O(n²)?** — Every token scores against every other
   token, so doubling the sequence quadruples the attention work.
8. **What is the "lost in the middle" effect?** — In very long contexts
   models attend less to information in the middle, so retrieving only
   the relevant chunks (RAG) beats stuffing everything in.

## Study links (verified Dec 2026)
- HF LLM Course, Chapter 1 (Transformer models) — the canonical walkthrough:
  https://huggingface.co/learn/llm-course
- HF Transformers docs — attention internals, `AutoModel` classes:
  https://huggingface.co/docs/transformers
- HF Tokenizers docs — how text becomes tokens before attention sees it:
  https://huggingface.co/docs/tokenizers
- Deep Q&A (transformers vs LSTMs, LLM architecture) lives in the
  companion repo `ai-engineer-interview-prep`, Round 1 Q1.15 and Q1.25.

## Run the demo
```bash
python3 demo.py
```
Scaled dot-product attention in pure Python: 3 tokens, hand-computed
scores, plus a tiny positional-encoding demo. No torch needed.
