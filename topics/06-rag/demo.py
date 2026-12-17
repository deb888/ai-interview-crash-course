"""RAG: TF-IDF retrieval + cosine ranking + chunking + RRF merge.

Stdlib only. Run: python3 demo.py
"""
import math
import re
from collections import Counter


def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def tfidf_vectors(docs):
    """Return (vocab, vectors): simple TF-IDF, one vector per doc."""
    token_docs = [tokenize(d) for d in docs]
    vocab = sorted({t for d in token_docs for t in d})
    idx = {t: i for i, t in enumerate(vocab)}
    n = len(docs)
    df = Counter(t for d in token_docs for t in set(d))
    vecs = []
    for d in token_docs:
        counts = Counter(d)
        vec = [0.0] * len(vocab)
        for t, c in counts.items():
            tf = c / len(d)
            idf = math.log(n / df[t])
            vec[idx[t]] = tf * idf
        vecs.append(vec)
    return vocab, vecs


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def retrieve(query, docs, k=2):
    vocab, vecs = tfidf_vectors(docs + [query])
    q = vecs[-1]
    scored = sorted(((cosine(q, v), i) for i, v in enumerate(vecs[:-1])),
                    reverse=True)
    return [(docs[i], round(s, 3)) for s, i in scored[:k]]


def chunk(text, size=40, overlap=10):
    step = size - overlap
    return [text[i:i + size] for i in range(0, len(text) - overlap, step)]


def rrf(rankings, k=60):
    """Reciprocal Rank Fusion over lists of doc ids (best rank first)."""
    scores = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            scores[doc] = scores.get(doc, 0.0) + 1.0 / (k + rank)
    return sorted(scores.items(), key=lambda kv: -kv[1])


if __name__ == "__main__":
    docs = [
        "Refunds are allowed within 30 days of purchase.",
        "Exchange your item within 14 days at any store.",
        "Delivery takes 3 to 5 business days across Australia.",
        "Your refund is processed within 5 business days.",
        "Warranty covers manufacturing defects for 12 months.",
        "Contact support to change your delivery address.",
    ]
    top = retrieve("how long do refunds take", docs, k=2)
    print("query: 'how long do refunds take'")
    for doc, score in top:
        print(f"  {score:.3f}  {doc}")
    assert "refund" in top[0][0].lower(), top

    chunks = chunk("abcdefghijklmnopqrstuvwxyz" * 3, size=20, overlap=5)
    print("chunks:", len(chunks), "first:", chunks[0])
    assert chunks[0] == "abcdefghijklmnopqrst"

    merged = rrf([["d1", "d2", "d3"], ["d2", "d1", "d4"]])
    print("RRF merge:", [(d, round(s, 4)) for d, s in merged])
    assert merged[0][0] in ("d1", "d2"), merged
    print("All asserts passed.")
