# 08 — LLM evals & observability

## Why interviewers ask it
The 2026 listings name it explicitly: LangSmith, Promptfoo, Weights &
Biases, Langfuse, "evaluations as code". Teams now hire for it, and the
interview question is always "how do you *know* it works?"

## Key concepts (simple language)
- **Evals as code**: the evaluation is versioned, runnable code in the
  repo — a golden set of test cases plus scorers — not a spreadsheet.
  A pull request that drops the pass rate fails CI.
- **Golden dataset**: real user questions + the right answer or a
  checkable property (must contain X, must not contain Y). Built from
  production logs and human review.
- **Deterministic scorers first**: exact match, contains, regex, JSON
  validity — fast, free, no judge bias. Use them wherever possible.
- **LLM-as-judge**: a second model scores against a rubric. Useful for
  open-ended quality, but biased (prefers long, confident, first-shown
  answers) — calibrate with a human sample and score pairwise in both
  orders.
- **Retrieval vs generation metrics**: recall@k for "did we fetch the
  right chunk?"; faithfulness and relevance for "is the answer grounded
  and on-topic?"
- **Offline vs online evals**: offline = golden set before release;
  online = live-traffic monitoring after release (drift, cost, latency).
- **Observability**: traces (every LLM call, tool call, token count and
  latency logged per request) so you can debug one bad answer and see
  cost/latency trends. Tools: LangSmith, Langfuse, Weights & Biases.
- **Regression gates**: ship only if the golden-set pass rate is at
  threshold; track the trend, not just today's number.

## Must-know questions (one-line answers)
1. **What are evals as code?** — Golden test cases + scorers in the repo,
   run in CI, pass rate as a release gate.
2. **What goes in a golden dataset?** — Real questions, the expected
   answer or checkable property, and edge cases from production failures.
3. **When is LLM-as-judge OK, and what is its bias?** — For open-ended
   quality; it prefers long/confident/first answers — mitigate with a
   rubric, pairwise order-swapping and human calibration.
4. **How do you evaluate retrieval separately from generation?** —
   Retrieval: recall@k against known gold passages. Generation:
   faithfulness and relevance of the answer.
5. **What is faithfulness?** — Every claim in the answer follows from the
   retrieved chunks; a claim with no support is a failure.
6. **Offline vs online evals?** — Offline tests before release on a golden
   set; online monitors live traffic for drift, cost and latency.
7. **What do you trace in production?** — Per request: prompts, tool
   calls, tokens, latency, cost, and the final answer — so one bad answer
   is debuggable.
8. **What is a regression in LLM terms?** — A prompt/model/retrieval
   change that drops the golden-set pass rate; CI catches it before users
   do.

## Study links (verified Dec 2026)
- HF Agents Course, bonus unit: Agent Observability & Evaluation:
  https://huggingface.co/learn/agents-course
- HF smol course, Unit 2 (Evaluation — benchmarks and custom evaluation):
  https://huggingface.co/learn/smol-course
- HF Cookbook — LLM-as-judge and synthetic eval-set recipes:
  https://huggingface.co/learn/cookbook/en/index
- LangSmith evaluation concepts (non-HF — HF has no LangSmith equivalent):
  https://docs.langchain.com/langsmith/evaluation-concepts
- LangSmith evaluation quickstart:
  https://docs.langchain.com/langsmith/evaluation-quickstart
- Promptfoo docs — evals in CI, exit code 100 on failure (non-HF):
  https://promptfoo.dev/docs/intro
- Deep Q&A (evals as code, LLM-as-judge) lives in the companion repo
  `ai-engineer-interview-prep`, Round 1 Q1.6, Q1.12 and Q1.38.

## Run the demo
```bash
python3 demo.py
```
A tiny eval harness: golden set, deterministic scorers (contains /
must-not-contain), pass rate, per-case latency logging, and a non-zero
exit code unless the pass rate is 100% — the CI gate, in miniature.
