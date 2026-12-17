# 01 — Python & DSA for AI interviews

## Why interviewers ask it
Every AI role still starts with a coding round. The patterns below appear
again and again: hash maps for lookups, heaps for top-k, sliding windows
for chunking and context. If you can write these cold, the coding round
stops being the risk.

## Key concepts (simple language)
- **Hash map (`dict`)**: O(1) average lookup. The answer to "have I seen
  this before?" — two-sum, dedupe, frequency counts, caches.
- **Heap (`heapq`)**: keeps the smallest (or, with negatives, largest)
  item on top in O(log n). Top-k frequent items without sorting everything.
- **Sliding window**: two pointers that move across a list once, O(n).
  Chunking text with overlap is a sliding window over characters.
- **Generators (`yield`)**: produce one item at a time, no big list in
  memory. How you stream LLM tokens and read huge files.
- **Recursion vs iteration**: recursion is clean for trees/graphs but
  Python's default recursion limit is 1000 — know it exists.

## Must-know questions (one-line answers)
1. **Two-sum in O(n)?** — One pass with a dict: for each number, check if
   `target - x` is already seen; if yes, return both indices.
2. **Top-k frequent elements?** — Count with a dict, then keep a min-heap
   of size k; O(n log k), not O(n log n).
3. **Why is `list(set(items))` wrong for dedupe?** — It loses order; use
   `dict.fromkeys(items)` to keep first-seen order.
4. **Sliding window vs two pointers?** — Sliding window keeps a window
   that grows/shrinks (subarrays, chunks); two pointers usually move from
   both ends (palindromes, pairs).
5. **When do generators beat lists?** — When the data is huge or
   streaming: memory stays flat because only one item exists at a time.
6. **What is the time cost of `x in list` vs `x in set`?** — List is O(n),
   set/dict is O(1) average — that is why membership tests use sets.
7. **How do you reverse a string / sentence in place?** — Slice
   `s[::-1]` for a copy; for a list, swap from both ends toward the middle.
8. **What does `@lru_cache` do and when is it dangerous?** — It memoises
   function results; dangerous with unhashable args, unbounded growth, or
   when the function has side effects.

## Study links (verified Dec 2026)
- HF LLM Course — Python + Transformers basics, Chapters 1–4:
  https://huggingface.co/learn/llm-course
- HF Open-Source AI Cookbook — runnable notebooks (start with the LLM ones):
  https://huggingface.co/learn/cookbook/en/index
- Deep Q&A + more coding problems live in the companion repo
  `ai-engineer-interview-prep`, Round 2 (`round-2-coding.md`).

## Run the demo
```bash
python3 demo.py
```
It runs two-sum, top-k frequent and a sliding-window chunker, with
asserts on every answer.
