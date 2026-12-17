# 05 — LLM fine-tuning & PEFT (LoRA / QLoRA)

## Why interviewers ask it
"When would you fine-tune instead of RAG?" is a standard question, and
LoRA is the standard answer for doing it cheaply. Interviewers want the
trade-off, not the API call.

## Key concepts (simple language)
- **Full fine-tuning**: update every weight of the model. Best quality,
  most GPU memory, risk of catastrophic forgetting (the model forgets
  general skills while learning the new task).
- **LoRA (Low-Rank Adaptation)**: freeze the base weights and train two
  small matrices A and B whose product is the update: W' = W + BA, with
  rank r far smaller than the weight size. Trainable parameters drop by
  100x or more; adapters are small files you can swap per task.
- **QLoRA**: LoRA plus a 4-bit quantised frozen base model — fine-tuning
  that fits on one consumer GPU.
- **Rank r and alpha**: r sets the adapter's capacity (commonly 8–64);
  alpha scales the update. Higher r = more capacity, more parameters.
- **SFT (supervised fine-tuning)**: train on prompt → correct-response
  pairs so the model follows instructions in your format.
- **DPO (Direct Preference Optimisation)**: align with human preference
  using chosen/rejected response pairs, no separate reward model.
- **Catastrophic forgetting**: heavy fine-tuning overwrites general
  knowledge; LoRA limits it because most weights never move.
- **When to fine-tune vs RAG**: fine-tune for stable behaviour, style and
  format; RAG for fresh, changing or very large facts that must be cited.

## Must-know questions (one-line answers)
1. **What is LoRA, in one sentence?** — Freeze the model, train two tiny
   low-rank matrices whose product is added to the frozen weights.
2. **Why does LoRA save memory?** — Only the adapter weights get
   gradients and optimiser state; the frozen base needs none of that.
3. **What is QLoRA?** — LoRA on a 4-bit quantised base model, so the
   base fits in far less GPU memory.
4. **What do rank r and alpha do?** — r sets adapter capacity; alpha
   scales how strongly the adapter's update is applied.
5. **Fine-tune or RAG?** — Fine-tune for stable style/format/behaviour;
   RAG for changing facts and answers that must cite a source.
6. **What is catastrophic forgetting?** — Fine-tuning overwrites general
   knowledge; mitigate with low learning rates, LoRA, or mixing in
   general data.
7. **What is DPO?** — Preference alignment from chosen/rejected pairs
   without training a separate reward model.
8. **Can you merge a LoRA adapter back into the base model?** — Yes:
   W' = W + BA is a plain weight update, so you can bake it in and serve
   one model with no adapter overhead.

## Study links (verified Dec 2026)
- HF smol course — SFT (Unit 1), evaluation (Unit 2), DPO (Unit 3),
  the most hands-on fine-tuning path, runs on a laptop:
  https://huggingface.co/learn/smol-course
  (code: https://github.com/huggingface/smol-course)
- HF PEFT docs — `LoraConfig`, `get_peft_model`, merging adapters:
  https://huggingface.co/docs/peft
- HF TRL docs — `SFTTrainer`, `DPOTrainer`, `GRPOTrainer`:
  https://huggingface.co/docs/trl
- HF Cookbook — SFT/DPO/GRPO recipes with TRL:
  https://huggingface.co/learn/cookbook/en/index
- Deep Q&A (LoRA/QLoRA, fine-tune vs RAG) lives in the companion repo
  `ai-engineer-interview-prep`, Round 1 Q1.11 and Q1.21.

## Run the demo
```bash
python3 demo.py
```
LoRA maths on a toy weight matrix: full fine-tuning trains 10,000
parameters; a rank-4 LoRA adapter trains 160 — same shape, 60x fewer.
