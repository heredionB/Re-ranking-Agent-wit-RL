
PROMPT = """
You are given:
1. A search query.
2. Five passages.
3. An initial ranking produced by BM25.
4. Relevance labels (0–3).

Task:
1. Re-rank the 5 passages by relevance desc.
2. Compute DCG@5 using rel / log2(rank+1).
3. Compute IDCG@5.
4. Compute NDCG@5 = DCG / IDCG.
5. Return JSON:

{
  "ranking": "[2] > [5] > [1] > [4] > [3]",
  "ndcg": 0.84
}

Rules:
- Break ties by earlier BM25 position.
- Use python_expression to compute values if needed.
"""
