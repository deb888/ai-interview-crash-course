# 06 — RAG (Retrieval-Augmented Generation)

## Why interviewers ask it
RAG is the most-built system in GenAI interviews. Interviewers ask the
whole pipeline: chunking, embeddings, retrieval, reranking, grounding —
and how you know it works.

## Key concepts (simple language)
- **Pipeline**: ingest (chunk → embed → store) then query (embed question
  → retrieve top chunks → prompt LLM with chunks → answer with citations).
- **Chunking**: split documents into pieces the model can use; chunk size
  and overlap are the first knobs. Too small loses context; too big dilutes
  relevance. A common starting point is a few hundred tokens with overlap.
- **Embeddings**: vectors that capture meaning; similar meaning = small
  angle between vectors, measured by cosine similarity.
- **Dense vs sparse retrieval**: dense (embeddings) matches meaning;
  sparse (BM25) matches exact words. Hybrid runs both and merges.
- **RRF (Reciprocal Rank Fusion)**: merge two ranked lists by rank, not
  raw score, so different scoring systems never need direct comparison.
- **Reranking**: a cross-encoder reads query + candidate together and
  scores relevance more accurately; run it on the top 20–50, keep 3–5.
- **Grounding / faithfulness**: every claim in the answer must follow
  from a retrieved chunk; otherwise the model must abstain ("I don't know
  from the documents").
- **Evaluation**: recall@k for retrieval (is the gold passage in the top
  k?), faithfulness and answer relevance for generation.

## Must-know questions (one-line answers)
1. **What is RAG, in one sentence?** — Fetch the relevant documents
   first, then let the LLM answer using them, instead of from memory.
2. **How do you pick chunk size?** — Start with a few hundred tokens and
   overlap; measure recall@k on a golden set and tune from there.
3. **BM25 vs embeddings?** — BM25 matches exact words (great for codes
   and names); embeddings match meaning (great for synonyms); use both.
4. **What is RRF?** — Merge ranked lists by rank with 1/(k + rank), so a
   document ranked well by both methods wins.
5. **Why rerank?** — First-stage retrieval is fast but approximate; a
   cross-encoder re-scores the top candidates much more accurately.
6. **How do you stop hallucinations in RAG?** — Cite chunks per claim,
   verify claims against their chunks, and abstain when nothing supports
   an answer.
7. **How do you evaluate a RAG system?** — Retrieval: recall@k on a
   golden set. Generation: faithfulness and relevance, often LLM-as-judge
   plus a human-reviewed sample.
8. **When is RAG the wrong tool?** — When the knowledge is stable and
   small enough to fine-tune in, or when answers need no source and the
   model's own knowledge is enough.

## Study links (verified Dec 2026)
- HF LLM Course, Chapters 5–8 (Datasets, tokenizers, classic NLP tasks):
  https://huggingface.co/learn/llm-course
- HF Cookbook — RAG recipes (basic RAG, multimodal RAG, rerankers):
  https://huggingface.co/learn/cookbook/en/index
- HF Datasets docs — building and versioning the corpus:
  https://huggingface.co/docs/datasets
- **Deep Q&A (40+ RAG questions with answers and code) lives in the
  companion repo `ai-engineer-interview-prep`, Round 1
  (`round-1-genai-rag.md`) — read that before re-studying RAG here.**

## Run the demo
```bash
python3 demo.py
```
TF-IDF retrieval over 6 toy documents, cosine ranking, chunking with
overlap, and an RRF merge of a keyword list with a dense list.
