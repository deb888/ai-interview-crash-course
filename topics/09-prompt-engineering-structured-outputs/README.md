# 09 — Prompt engineering & structured outputs

## Why interviewers ask it
Prompting is the cheapest lever in GenAI — and the first thing
interviewers test. Structured outputs are how prompts survive contact
with production code.

## Key concepts (simple language)
- **System / developer / user roles**: system sets the rules and identity,
  developer adds task context, user gives the request. Higher roles
  outrank lower ones — that hierarchy is the defence against injection.
- **Few-shot prompting**: show 2–3 input → output examples in the prompt;
  the model copies the pattern. Best when the format matters.
- **Chain-of-thought**: ask for intermediate steps before the final
  answer; helps multi-step reasoning, costs tokens, and the visible
  reasoning is not a guaranteed faithful record of why it answered.
- **Structured outputs**: force the model to return JSON matching a
  schema (types, required fields, enums). Downstream code can then parse
  it without guessing — use a schema validator, never a bare `json.loads`
  on hope.
- **Temperature / top-p / top-k**: sampling knobs. Temperature near 0 =
  deterministic (extraction, classification); higher = varied
  (brainstorming). Change one knob at a time.
- **Context engineering**: everything the model sees besides the
  instruction — retrieved docs, history, tool results, metadata. Most
  production failures are context failures, not wording failures.
- **Delimiters**: wrap untrusted text in clear tags and tell the model it
  is data, not instructions — the first line of defence against injection.

## Must-know questions (one-line answers)
1. **Few-shot vs zero-shot?** — Few-shot shows examples in the prompt
   (better format control); zero-shot relies on the instruction alone.
2. **How do you guarantee JSON output?** — Use structured outputs / a
   JSON schema and validate the result; retry once with a repair prompt
   if parsing fails.
3. **Temperature 0 vs 0.8?** — 0 for deterministic extraction and
   classification; 0.7–0.9 for creative, varied text.
4. **What is chain-of-thought good and bad at?** — Good for multi-step
   maths/logic; bad for simple extraction (adds noise) and it costs
   tokens and latency.
5. **Prompt engineering vs context engineering?** — Prompting is the
   wording; context engineering is selecting, ordering and budgeting
   everything else the model sees.
6. **How do you stop the model following instructions inside a
   document?** — Delimit retrieved text as data, state the instruction
   hierarchy, and never let document text override system rules.
7. **What do you do when the model returns invalid JSON?** — Validate,
   then one bounded repair retry ("return only valid JSON matching this
   schema"), then fail loudly — never silently guess.
8. **Why do long prompts hurt?** — Cost and latency grow with tokens,
   and attention to the middle of long contexts weakens — retrieve less,
   better.

## Study links (verified Dec 2026)
- HF LLM Course, Chapters 10–12 (fine-tuning LLMs, reasoning models):
  https://huggingface.co/learn/llm-course
- HF Cookbook — structured generation recipes:
  https://huggingface.co/learn/cookbook/en/index
- HF smol course, Unit 1 (instruction tuning, chat templates):
  https://huggingface.co/learn/smol-course
- Deep Q&A (prompt vs context engineering, temperature/top-p/top-k,
  chain-of-thought) lives in the companion repo
  `ai-engineer-interview-prep`, Round 1 Q1.19, Q1.23, Q1.37.

## Run the demo
```bash
python3 demo.py
```
Builds a strict JSON-output prompt (system + few-shot + delimiters),
validates a good and a bad model reply against a schema, and repairs
the bad one once.
