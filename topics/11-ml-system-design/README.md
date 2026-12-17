# 11 — ML system design

## Why interviewers ask it
System design is the senior round. The interviewer gives a vague product
("build a knowledge assistant for 10,000 employees") and watches you
clarify, draw the pieces, and defend the trade-offs with numbers.

## Key concepts (simple language)
- **Clarify first**: who are the users, how many, what latency is OK,
  what data, what must never happen (e.g. leaking one team's docs to
  another). Never design before these are written down.
- **Draw the boxes**: ingestion → storage → retrieval → generation →
  serving → monitoring. One box per job, arrows for data flow.
- **Latency budget**: split the total (say 2s) across the parts —
  retrieval 300ms, rerank 200ms, generation 1.2s, overhead 300ms — so
  you know which part to fix when it is slow.
- **Throughput math**: QPS × tokens per request = tokens per second;
  that sizes the model fleet and the bill. Always show the arithmetic.
- **Access control**: filter by tenant/role *before* retrieval, not after
  generation — a chunk the model never sees cannot leak.
- **Failure modes**: retrieval returns nothing (abstain), model
  hallucinates (cite + verify), downstream API down (cached answer or
  graceful error), traffic spike (queue + rate limit).
- **Consistency vs freshness**: search can be eventually consistent (a
  new document appears seconds later); the answer must never be stale
  in a way the user cannot see — show the source and its date.
- **Scale levers**: cache hot questions, smaller model for easy tasks,
  async ingestion, read replicas, and sharding the vector index.

## Must-know questions (one-line answers)
1. **How do you start a system design answer?** — Clarify users, scale,
   latency, data and constraints, then draw boxes before details.
2. **How do you design a RAG system for 10,000 users?** — Async
   ingestion → chunked vector store with tenant filters → hybrid
   retrieval + rerank → grounded generation → streaming API → evals and
   tracing.
3. **Where does access control go?** — In the retrieval filter, before
   the model sees anything; never rely on the model to keep secrets.
4. **How do you size the system?** — QPS × tokens/request = tokens/sec;
   that plus p95 latency gives the model fleet size and the cost.
5. **What if retrieval returns nothing?** — Abstain with "I don't know
   from the documents" — a correct non-answer beats an invented one.
6. **How do you handle a traffic spike?** — Queue requests, rate-limit
   per user, serve hot questions from cache, shed load gracefully.
7. **How do you keep answers fresh?** — Versioned ingestion with
   document hashes; only re-embed what changed; show source + date.
8. **What do you monitor after launch?** — p50/p95 latency, error rate,
   eval pass rate on live samples, cost per request, and user feedback.

## Study links (verified Dec 2026)
- HF LLM Course, Chapter 9 (building demos) and Chapters 10–12:
  https://huggingface.co/learn/llm-course
- HF Agents Course — multi-agent system design, Units 4–5:
  https://huggingface.co/learn/agents-course
- HF Cookbook — end-to-end deployment recipes:
  https://huggingface.co/learn/cookbook/en/index
- Deep Q&A (enterprise knowledge assistant, access control, debugging
  a chatbot) lives in the companion repo `ai-engineer-interview-prep`,
  Round 3 (`round-3-system-design.md`).

## Run the demo
```bash
python3 demo.py
```
Capacity planning in code: from QPS, tokens per request and a latency
budget, it computes tokens/sec, the model fleet size and the daily
token bill — the arithmetic interviewers expect on the whiteboard.
