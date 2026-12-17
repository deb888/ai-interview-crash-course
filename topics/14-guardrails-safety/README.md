# 14 — Guardrails & safety

## Why interviewers ask it
Production AI must not leak data, follow injected instructions, or
produce harmful output. Guardrails are now a named skill in listings
("guardrails" appears in IAG, AustralianSuper and Lyrebird roles).

## Key concepts (simple language)
- **Input guardrails**: check the user's message before the model sees
  it — block prompt-injection patterns, strip secrets, enforce length
  and format.
- **Output guardrails**: check the model's reply before the user sees
  it — no secrets, no disallowed content, valid format, citations
  present where required.
- **PII redaction**: detect emails, phone numbers, card numbers and
  similar patterns and mask them before logging or sending to a model.
- **Prompt injection**: untrusted text (user message or retrieved
  document) containing instructions the model might follow. Defence is
  layered: delimiters, instruction hierarchy, least-privilege tools,
  output filtering, and evals with adversarial cases.
- **Instruction hierarchy**: system > developer > user > tool/document
  output. Document text is data, never instructions.
- **Least-privilege tools**: the agent can only call safe, read-only
  tools by default; writes need approval or an allow-list.
- **Allow-list vs block-list**: allow-listing (only these tools/actions
  are permitted) is safer than block-listing (everything except these),
  because new attacks bypass block-lists.
- **Human-in-the-loop**: pause before irreversible actions — refunds,
  deletes, sends — and require a human approval.

## Must-know questions (one-line answers)
1. **What is prompt injection?** — Untrusted text containing
   instructions ("ignore previous instructions…") that the model follows.
2. **How do you defend against it?** — Layered: delimit retrieved text
   as data, enforce the instruction hierarchy, least-privilege tools,
   output filtering, adversarial evals.
3. **What is PII redaction and where does it run?** — Mask emails,
   phones, cards before data reaches a model or a log — at ingestion
   and at the API boundary.
4. **Input vs output guardrails?** — Input checks what goes into the
   model; output checks what comes out before the user sees it.
5. **Allow-list or block-list?** — Allow-list: only named tools/actions
   are permitted; safer, because unknown attacks bypass block-lists.
6. **How do you handle a tool result that looks like an instruction?** —
   Treat tool output as untrusted data; never execute model-supplied
   code/SQL unchecked.
7. **When do you need a human in the loop?** — Before irreversible
   actions (refund, delete, send) and whenever confidence is low.
8. **How do you test guardrails?** — Adversarial cases in the eval set:
   injection attempts, PII in documents, jailbreak prompts — and check
   the system refuses or ignores them.

## Study links (verified Dec 2026)
- HF Agents Course — safety, guardrails and human-in-the-loop in Units
  4–5 and the observability bonus unit:
  https://huggingface.co/learn/agents-course
- HF smol course, Unit 3 (preference alignment — helpful, harmless,
  honest assistants):
  https://huggingface.co/learn/smol-course
- HF Cookbook — safety and red-teaming recipes:
  https://huggingface.co/learn/cookbook/en/index
- Promptfoo docs — red-teaming (adversarial testing) for LLM apps:
  https://promptfoo.dev/docs/intro
- Deep Q&A (prompt injection, securing a chatbot, tool-call failures)
  lives in the companion repo `ai-engineer-interview-prep`, Round 1
  Q1.7 and Q1.28.

## Run the demo
```bash
python3 demo.py
```
A guardrail pipeline: PII redaction, injection-pattern detection,
tool allow-listing, and output validation — with asserts on every check.
