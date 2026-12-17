"""Python + DSA patterns for AI interviews: hash map, heap, sliding window.

Stdlib only. Run: python3 demo.py
"""
import heapq


def two_sum(nums, target):
    """Return indices (i, j) with nums[i] + nums[j] == target, or None."""
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
    return None


def top_k_frequent(items, k):
    """Return the k most frequent items, most frequent first."""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    heap = []  # min-heap of (count, item), capped at k
    for item, c in counts.items():
        heapq.heappush(heap, (c, item))
        if len(heap) > k:
            heapq.heappop(heap)
    return [item for _, item in sorted(heap, reverse=True)]


def sliding_window_chunks(text, size, overlap):
    """Split text into chunks of `size` chars with `overlap` chars shared."""
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(1, len(text) - overlap), step)
            if text[i:i + size]]


def token_stream(text):
    """Generator: yield one word at a time (how LLM tokens stream)."""
    for word in text.split():
        yield word


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([1, 2, 3], 7) is None
    print("two_sum([2,7,11,15], 9) ->", two_sum([2, 7, 11, 15], 9))

    assert top_k_frequent(["a", "b", "a", "c", "b", "a"], 2) == ["a", "b"]
    print("top_k_frequent(..., 2) ->", top_k_frequent(["a", "b", "a", "c", "b", "a"], 2))

    chunks = sliding_window_chunks("abcdefghij", 4, 1)
    assert chunks == ["abcd", "defg", "ghij"], chunks
    print("chunks of 'abcdefghij' (size 4, overlap 1) ->", chunks)

    streamed = list(token_stream("the cat sat down"))
    assert streamed == ["the", "cat", "sat", "down"]
    print("streamed tokens ->", streamed)
    print("All asserts passed.")
