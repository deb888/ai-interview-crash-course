# 10 — MLOps & LLM Ops / deployment

## Why interviewers ask it
Shipping is half the job. Interviewers ask how a model gets from a
notebook to production, how you roll it back, and how you know it is
still working a month later.

## Key concepts (simple language)
- **Model registry**: versioned storage for models (name, version, metrics,
  artefacts). Every deploy points at a version, never at "latest".
- **Blue-green deployment**: run the new version (green) beside the old
  (blue), switch traffic over, keep blue ready to roll back instantly.
- **Canary rollout**: send a small slice of traffic (say 5%) to the new
  version first, watch errors/latency, then ramp up.
- **CI/CD for ML**: tests run on every change — unit tests, eval golden
  set, prompt evals — and a failing eval blocks the deploy.
- **Containerisation**: ship the model + code + dependencies as one image
  (Docker) so dev, staging and prod run the same thing.
- **Monitoring**: track latency (p50/p95), error rate, token usage, cost
  per request, and output quality over time. Alert on drift, not just
  downtime.
- **Drift**: inputs or user behaviour change after deployment, so a model
  that was accurate slowly gets worse. Detect it with evals on live
  samples; retrain or re-tune on a schedule.
- **Scaling LLM serving**: batching, caching (exact + semantic), smaller
  models for easy tasks (routing), and keeping the model close to users.
- **Inference endpoints**: managed hosting (e.g. HF Inference Endpoints)
  that autoscale a model behind an API, so you don't run GPUs yourself.

## Must-know questions (one-line answers)
1. **How do you deploy a new model version safely?** — Canary a small
   traffic slice, watch metrics, then ramp; keep the old version for
   instant rollback.
2. **What is blue-green deployment?** — Two identical environments; the
   new version runs in green, traffic switches over, blue stays as the
   rollback.
3. **How do you know a deployed model is degrading?** — Monitor eval
   pass rate on live samples, latency, error rate and cost; alert on
   drift, not just crashes.
4. **What belongs in a model registry?** — Version, artefact, training
   data reference, metrics, and who approved it — so any deploy is
   reproducible.
5. **Why containerise a model?** — Same image everywhere: no "works on
   my machine", reproducible deploys, easy rollback.
6. **What is a canary, and what do you watch?** — 5% of traffic on the
   new version; watch error rate, p95 latency, cost and eval pass rate.
7. **How do you cut LLM serving cost?** — Cache repeated questions
   (exact + semantic), route easy tasks to a smaller model, shorten
   prompts and retrieved context.
8. **What is the difference between MLOps and LLMOps?** — MLOps covers
   data, training, versioning and monitoring for ML; LLMOps adds prompt
   versioning, evals, guardrails, tracing and cost control for LLM apps.

## Study links (verified Dec 2026)
- HF Cookbook — MLOps recipes (deployment, serving, monitoring):
  https://huggingface.co/learn/cookbook/en/index
- HF Hub docs — model cards, repos, Inference Endpoints:
  https://huggingface.co/docs/hub/en/model-cards
- HF Accelerate docs — running the same training script on 1 or N GPUs:
  https://huggingface.co/docs/accelerate
- HF Agents Course, bonus unit on observability (tracing in production):
  https://huggingface.co/learn/agents-course
- Deep Q&A (cost/latency control, inference latency) lives in the
  companion repo `ai-engineer-interview-prep`, Round 1 Q1.14 and Q1.29.

## Run the demo
```bash
python3 demo.py
```
A miniature model registry: register versions with metrics, deploy
blue-green, canary 5% of traffic, and roll back when the canary's
error rate breaches the threshold.
