# AI Interview Crash Course — 14 topics, in depth, with code

A complete, runnable study index for cracking **AI / GenAI Engineer**
and **Full-Stack + AI** interviews — built for the Melbourne market
(TCS / AEMO background; targets: AI Engineer $170k–$230k, Full-Stack + AI
$150k–$178k). Every topic has: key concepts in simple language, 5–8
must-know interview questions with one-line answers, verified
Hugging Face study links, and one small runnable Python demo
(stdlib only — no installs, no API keys, no GPU).

## How this repo relates to `ai-engineer-interview-prep`
That repo (private) holds deep interview Q&A organised by interview
round — RAG, coding, system design — built from real shared interview
experiences. **This repo is the foundations underneath it**: the
concepts, the maths, and the runnable code for each topic, plus the
Hugging Face study path. Topics 06 (RAG) and 07 (Agents) link into
that repo's Round 1 instead of repeating its 40+ questions.

## Index

| # | Topic | What it covers | Why interviewers ask it | Study links | Code |
|---|---|---|---|---|---|
| 01 | [Python & DSA for AI](topics/01-python-dsa-for-ai/) | Hash maps, heaps, sliding windows, generators | The coding round is the first filter; these patterns recur in chunking, retrieval and streaming | [HF LLM Course](https://huggingface.co/learn/llm-course) · [HF Cookbook](https://huggingface.co/learn/cookbook/en/index) | [demo.py](topics/01-python-dsa-for-ai/demo.py) |
| 02 | [ML fundamentals](topics/02-ml-fundamentals/) | Train/val/test, overfitting, precision/recall/F1, gradient descent, regularisation | Everything downstream is meaningless if you cannot explain a metric or spot leakage | [HF LLM Course](https://huggingface.co/learn/llm-course) · [HF Datasets docs](https://huggingface.co/docs/datasets) · [HF smol course Unit 2](https://huggingface.co/learn/smol-course) | [demo.py](topics/02-ml-fundamentals/demo.py) |
| 03 | [Deep learning](topics/03-deep-learning/) | Neurons, activations, backprop, vanishing gradients, dropout, Adam | Transformers are neural nets — without this, transformer answers are reciting | [HF LLM Course](https://huggingface.co/learn/llm-course) · [HF Deep RL Course](https://huggingface.co/learn/deep-rl-course) · [HF Transformers docs](https://huggingface.co/docs/transformers) | [demo.py](topics/03-deep-learning/demo.py) |
| 04 | [Transformers & attention](topics/04-transformers-attention/) | Self-attention, Q/K/V, scaling, multi-head, positional encoding, encoder vs decoder | "Explain attention" is the most-asked AI interview question | [HF LLM Course Ch.1](https://huggingface.co/learn/llm-course) · [HF Transformers docs](https://huggingface.co/docs/transformers) · [HF Tokenizers docs](https://huggingface.co/docs/tokenizers) | [demo.py](topics/04-transformers-attention/demo.py) |
| 05 | [LLM fine-tuning & PEFT](topics/05-llm-fine-tuning-peft/) | Full FT, LoRA, QLoRA, SFT, DPO, catastrophic forgetting, FT vs RAG | "When would you fine-tune instead of RAG?" — LoRA is the expected answer | [HF smol course](https://huggingface.co/learn/smol-course) · [HF PEFT docs](https://huggingface.co/docs/peft) · [HF TRL docs](https://huggingface.co/docs/trl) · [HF Cookbook](https://huggingface.co/learn/cookbook/en/index) | [demo.py](topics/05-llm-fine-tuning-peft/demo.py) |
| 06 | [RAG](topics/06-rag/) | Chunking, embeddings, BM25 vs dense, RRF, reranking, grounding, recall@k | RAG is the most-built system in GenAI interviews | [HF LLM Course](https://huggingface.co/learn/llm-course) · [HF Cookbook](https://huggingface.co/learn/cookbook/en/index) · [HF Datasets docs](https://huggingface.co/docs/datasets) | [demo.py](topics/06-rag/demo.py) |
| 07 | [Agents & multi-agent](topics/07-agents-multi-agent/) | ReAct loop, tools, state, checkpoints, HITL, single vs multi-agent, failure modes | Every 2026 AI Engineer listing asks for agents (LangGraph, tool use) | [HF Agents Course](https://huggingface.co/learn/agents-course) · [HF smolagents docs](https://huggingface.co/docs/smolagents) · [HF MCP Course](https://huggingface.co/learn/mcp-course) · [LangGraph docs](https://langchain-ai.github.io/langgraph/) *(non-HF)* | [demo.py](topics/07-agents-multi-agent/demo.py) |
| 08 | [LLM evals & observability](topics/08-llm-evals-observability/) | Evals as code, golden sets, deterministic scorers, LLM-as-judge, tracing (LangSmith/Langfuse/W&B) | Listings now name LangSmith, Promptfoo, W&B, Langfuse explicitly — "how do you *know* it works?" | [HF Agents Course bonus unit](https://huggingface.co/learn/agents-course) · [HF smol course Unit 2](https://huggingface.co/learn/smol-course) · [LangSmith eval concepts](https://docs.langchain.com/langsmith/evaluation-concepts) *(non-HF)* · [LangSmith quickstart](https://docs.langchain.com/langsmith/evaluation-quickstart) *(non-HF)* · [Promptfoo docs](https://promptfoo.dev/docs/intro) *(non-HF)* | [demo.py](topics/08-llm-evals-observability/demo.py) |
| 09 | [Prompt engineering & structured outputs](topics/09-prompt-engineering-structured-outputs/) | Roles/hierarchy, few-shot, CoT, JSON schemas, temperature/top-p, context engineering | Prompting is the cheapest lever — and the first thing tested | [HF LLM Course](https://huggingface.co/learn/llm-course) · [HF Cookbook](https://huggingface.co/learn/cookbook/en/index) · [HF smol course Unit 1](https://huggingface.co/learn/smol-course) | [demo.py](topics/09-prompt-engineering-structured-outputs/demo.py) |
| 10 | [MLOps & LLM Ops / deployment](topics/10-mlops-llmops-deployment/) | Registry, blue-green, canary, CI/CD, containers, monitoring, drift, serving cost | Shipping is half the job; interviewers ask how a model reaches prod and stays working | [HF Cookbook (MLOps)](https://huggingface.co/learn/cookbook/en/index) · [HF Hub docs](https://huggingface.co/docs/hub/en/model-cards) · [HF Accelerate docs](https://huggingface.co/docs/accelerate) | [demo.py](topics/10-mlops-llmops-deployment/demo.py) |
| 11 | [ML system design](topics/11-ml-system-design/) | Clarify → draw boxes → latency budget → throughput math → access control → failure modes | The senior round: vague product, defend trade-offs with numbers | [HF LLM Course](https://huggingface.co/learn/llm-course) · [HF Agents Course](https://huggingface.co/learn/agents-course) · [HF Cookbook](https://huggingface.co/learn/cookbook/en/index) | [demo.py](topics/11-ml-system-design/demo.py) |
| 12 | [Statistics & probability](topics/12-statistics-probability/) | Mean/median, variance, Bayes, confidence intervals, p-values, A/B tests | Cheap questions that reveal whether you can reason about uncertainty | [HF smol course Unit 2](https://huggingface.co/learn/smol-course) · [HF LLM Course Ch.5](https://huggingface.co/learn/llm-course) | [demo.py](topics/12-statistics-probability/demo.py) |
| 13 | [SQL, data & cloud](topics/13-sql-data-cloud/) | JOINs, GROUP BY/HAVING, window functions, CTEs, NULLs, indexes, lake vs warehouse | AI engineers live on data — you must query what your model learns from | [HF Datasets docs](https://huggingface.co/docs/datasets) · [HF LLM Course Ch.5](https://huggingface.co/learn/llm-course) | [demo.py](topics/13-sql-data-cloud/demo.py) |
| 14 | [Guardrails & safety](topics/14-guardrails-safety/) | Input/output guardrails, PII redaction, prompt injection, hierarchy, allow-lists, HITL | "Guardrails" is now a named skill in IAG, AustralianSuper and Lyrebird listings | [HF Agents Course](https://huggingface.co/learn/agents-course) · [HF smol course Unit 3](https://huggingface.co/learn/smol-course) · [Promptfoo red-teaming](https://promptfoo.dev/docs/intro) *(non-HF)* | [demo.py](topics/14-guardrails-safety/demo.py) |

## Hugging Face study path (verified 17 Dec 2026)
Start here, in this order:
1. **LLM Course** (formerly NLP Course, 12 chapters) — the foundations:
   https://huggingface.co/learn/llm-course
2. **Agents Course** (5 units + bonus, free certificate) — agents,
   LangGraph, observability:
   https://huggingface.co/learn/agents-course
3. **smol course** (SFT → eval → DPO, runs on a laptop) — fine-tuning:
   https://huggingface.co/learn/smol-course
4. **MCP Course** (with Anthropic, free certificate) — tool protocols:
   https://huggingface.co/learn/mcp-course
5. **Open-Source AI Cookbook** (70+ runnable notebooks) — recipes for
   RAG, fine-tuning, evals, deployment:
   https://huggingface.co/learn/cookbook/en/index
6. Deeper dives: **Deep RL Course**
   https://huggingface.co/learn/deep-rl-course ·
   **Diffusion Course** https://huggingface.co/learn/diffusion-course ·
   **Computer Vision Course**
   https://huggingface.co/learn/computer-vision-course ·
   **ML for 3D Course** https://huggingface.co/learn/ml-for-3d-course

Core docs: [Transformers](https://huggingface.co/docs/transformers) ·
[Datasets](https://huggingface.co/docs/datasets) ·
[Tokenizers](https://huggingface.co/docs/tokenizers) ·
[PEFT](https://huggingface.co/docs/peft) ·
[TRL](https://huggingface.co/docs/trl) ·
[Accelerate](https://huggingface.co/docs/accelerate) ·
[smolagents](https://huggingface.co/docs/smolagents) ·
[Hub](https://huggingface.co/docs/hub/en/model-cards)

Non-HF (only where HF has no equivalent): [LangGraph docs](https://langchain-ai.github.io/langgraph/) ·
[LangSmith evals](https://docs.langchain.com/langsmith/evaluation-concepts) ·
[Promptfoo docs](https://promptfoo.dev/docs/intro)

**Verification note (17 Dec 2026):** every link above was verified live
via Hugging Face's own indexed pages and multiple independent sources.
Direct fetches of `huggingface.co/learn/*` returned HTTP 429
(rate-limited crawler) rather than 404 — the pages exist; the slugs are
confirmed by HF's own search results and by two independent course
guides. No URL in this repo was guessed.

## Run everything
```bash
for d in topics/*/; do (cd "$d" && python3 demo.py); done
```
All 14 demos run with Python 3.12, stdlib only, no installs, no keys,
no GPU. Each prints its result and ends with "All asserts passed."
(verified 17 Dec 2026 — see `test-output.txt`).

## Study order (if time is short)
1. **Week 1:** 01, 02, 04, 06 — code, metrics, attention, RAG.
2. **Week 2:** 05, 07, 08, 09 — fine-tuning, agents, evals, prompts.
3. **Week 3:** 03, 10, 11, 14 — deep learning, shipping, system design,
   guardrails.
4. **Ongoing:** 12, 13 — stats and SQL, a little every day.
Then work through the companion repo `ai-engineer-interview-prep`
(Rounds 1–3) and say every answer out loud in your own words.
