
import math
from typing import Dict, Any

PASSAGES = {
    1: {"rel": 3},
    2: {"rel": 2},
    3: {"rel": 0},
    4: {"rel": 1},
    5: {"rel": 2},
}

IDEAL_ORDER = [1, 2, 5, 4, 3]  # sorted by relevance


def compute_dcg(order):
    dcg = 0.0
    for idx, pid in enumerate(order):
        rel = PASSAGES[pid]["rel"]
        dcg += rel / math.log2(idx + 2)
    return dcg


def grade_answer(ans: Dict[str, Any]) -> bool:
    if "ranking" not in ans or "ndcg" not in ans:
        return False

    try:
        parts = ans["ranking"].replace("[", "").replace("]", "").split(">")
        order = [int(x.strip()) for x in parts]
    except:
        return False

    if sorted(order) != [1, 2, 3, 4, 5]:
        return False

    dcg = compute_dcg(order)
    idcg = compute_dcg(IDEAL_ORDER)
    true_ndcg = dcg / idcg

    return abs(true_ndcg - ans["ndcg"]) <= 0.02
