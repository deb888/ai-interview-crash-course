# 12 — Statistics & probability

## Why interviewers ask it
ML interviews test whether you can reason about uncertainty: what a
confidence interval means, why a test is significant, and when an
average is lying. These questions are cheap for the interviewer and
very revealing.

## Key concepts (simple language)
- **Mean vs median**: the mean is pulled by outliers; the median is the
  middle value. For salaries and latencies, report the median (or p95).
- **Variance / standard deviation**: how spread out the data is.
  Standard deviation is in the same units as the data; variance is its
  square.
- **Normal distribution**: the bell curve. About 68% of values sit
  within one standard deviation of the mean, 95% within two.
- **Bayes' theorem**: P(A|B) = P(B|A)·P(A) / P(B) — update a belief with
  new evidence. The classic trap is ignoring the base rate.
- **Confidence interval**: "95% CI [0.82, 0.88]" means if you repeated
  the sampling many times, 95% of the intervals would contain the true
  value — it is not "there is a 95% chance the true value is inside".
- **p-value**: the probability of seeing results this extreme if the null
  hypothesis were true. Small p = surprising under the null, not proof
  the alternative is true, and never a measure of effect size.
- **A/B testing**: split users randomly, compare a metric, check the
  difference is bigger than noise (confidence interval / p-value) and
  big enough to matter (effect size).
- **Correlation vs causation**: two things moving together does not mean
  one causes the other — confounders, reverse causation and coincidence
  all produce correlation.

## Must-know questions (one-line answers)
1. **Mean vs median — which for latency?** — Median (or p95): one slow
   outlier drags the mean but users feel the tail.
2. **What is a 95% confidence interval?** — Over repeated sampling, 95%
   of such intervals contain the true value; it is not a 95% probability
   about this one interval.
3. **Explain Bayes' theorem with an example.** — A rare disease test
   that is 99% accurate still gives mostly false positives when the
   disease is rare — the base rate dominates.
4. **What is a p-value, and what is it not?** — Probability of data this
   extreme if the null were true; not the probability the null is true,
   and not the size of the effect.
5. **How do you run an A/B test?** — Random split, pre-register the
   metric, run to a fixed sample size, compare with a CI, and check the
   effect is practically big enough.
6. **Correlation vs causation?** — Correlation is co-movement;
   causation needs a mechanism, a controlled experiment, or ruling out
   confounders.
7. **What is the law of large numbers?** — As the sample grows, the
   sample average converges to the true average — why bigger eval sets
   are steadier.
8. **Why does averaging reduce variance?** — Independent errors partly
   cancel, so the average of n measurements has variance σ²/n.

## Study links (verified Dec 2026)
- HF smol course, Unit 2 (Evaluation — benchmarks, interpreting scores):
  https://huggingface.co/learn/smol-course
- HF LLM Course, Chapter 5 (Datasets — distributions and bias in data):
  https://huggingface.co/learn/llm-course
- HF Cookbook — evaluation recipes (LLM-as-judge, synthetic eval sets):
  https://huggingface.co/learn/cookbook/en/index
- Note: HF has no dedicated statistics course — this topic is covered
  from first principles here, and the evals topic (08) is where the
  statistics get applied.

## Run the demo
```bash
python3 demo.py
```
Mean vs median on skewed latency data, Bayes' theorem on a rare-event
test, a 95% confidence interval, and precision/recall/F1 from a
confusion matrix.
