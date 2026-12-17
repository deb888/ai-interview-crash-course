# 07 — Agents & multi-agent systems

## Why interviewers ask it
Agents are the 2026 interview topic: every AI Engineer listing now asks
for them (LangGraph, tool use, multi-agent). Interviewers probe the loop,
the failure modes, and when *not* to use an agent.

## Key concepts (simple language)
- **Agent = loop, not one call**: the model reasons, calls a tool, reads
  the result, reasons again — until it can answer or hits a step cap.
- **ReAct (Reason + Act)**: thought → action → observation, repeated.
  Grounding each thought in a real observation cuts hallucination.
- **Tools**: functions the model can request (search, calculator, DB
  lookup). The model only *requests* a call; your code validates and
  executes it — that split is "function calling vs tool use".
- **State**: the shared object (messages, decisions, retrieved docs) that
  travels through the graph. In LangGraph, nodes return partial updates
  and reducers decide how they merge.
- **Checkpoints**: saved state per run, so an agent can pause for human
  approval and resume later.
- **Human-in-the-loop**: pause before irreversible actions (refunds,
  deletes, sends) and let a human approve.
- **Single vs multi-agent**: start with one agent. Split only when roles
  genuinely differ (different tools, permissions or models) — each extra
  agent adds hand-off errors, latency and cost.
- **Failure modes**: wrong tool, invented tool, bad arguments, infinite
  loops, trusting poisoned tool output. Defences: schema validation, step
  caps, idempotent writes, approval gates.

## Must-know questions (one-line answers)
1. **What is an agent?** — An LLM in a loop: reason, call a tool, read
   the result, repeat until done — not a single model call.
2. **What is ReAct?** — Reason + Act: thought, tool call, observation,
   repeated, so each step is grounded in a real result.
3. **Function calling vs tool use?** — Function calling is the model
   *requesting* a call with structured arguments; tool use is your code
   validating, executing and returning the result.
4. **When is a workflow better than an agent?** — When the steps are
   known in advance: workflows are predictable, cheaper and easier to
   test; agents are for open-ended tasks.
5. **How do you stop an agent looping forever?** — Cap steps, time and
   cost per run; return a clear "gave up, here is what I found" answer.
6. **Single agent or multi-agent?** — One first; split only when roles,
   tools or permissions genuinely differ, and justify it with a measured
   failure of the single agent.
7. **How does LangGraph manage state?** — One shared state object flows
   through nodes; reducers merge partial updates; checkpoints persist it
   per thread for pause/resume.
8. **What is MCP?** — Model Context Protocol: a standard for exposing
   tools as servers any MCP-compatible agent can discover and call.

## Study links (verified Dec 2026)
- HF Agents Course (Units 1–5 + bonus on observability) — the core path:
  https://huggingface.co/learn/agents-course
- HF smolagents docs — the lightweight agent framework from the course:
  https://huggingface.co/docs/smolagents
- HF MCP Course — Model Context Protocol, built with Anthropic:
  https://huggingface.co/learn/mcp-course
- LangGraph docs (non-HF — HF has no equivalent orchestrator):
  https://langchain-ai.github.io/langgraph/
- Deep Q&A (ReAct, LangGraph state, single vs multi-agent) lives in the
  companion repo `ai-engineer-interview-prep`, Round 1 Q1.22, Q1.28,
  Q1.34–Q1.36, Q1.42.

## Run the demo
```bash
python3 demo.py
```
A deterministic ReAct loop with two tools (calculator, doc search) and a
step cap: the "model" is a tiny rule-based decider so the demo runs
offline and always finishes.
