"""Bộ khung đánh giá cho đề tài (chưa có dữ liệu thật).

Các hàm thuần Python, không phụ thuộc thư viện ngoài.
- qrels: dict {doc_id: gain} cho một truy vấn (gain 0 = không liên quan).
- ranking: danh sách doc_id theo thứ tự xếp hạng.
"""
import math
from typing import Dict, Iterable, List, Sequence, Tuple


def ndcg_at_k(ranking: Sequence[str], qrels: Dict[str, int], k: int = 10) -> float:
    def dcg(gains: Iterable[int]) -> float:
        return sum((2 ** g - 1) / math.log2(i + 2) for i, g in enumerate(gains))

    got = dcg(qrels.get(d, 0) for d in ranking[:k])
    ideal = dcg(sorted(qrels.values(), reverse=True)[:k])
    return got / ideal if ideal > 0 else 0.0


def recall_at_k(ranking: Sequence[str], qrels: Dict[str, int], k: int = 10) -> float:
    relevant = {d for d, g in qrels.items() if g > 0}
    if not relevant:
        return 0.0
    return len(relevant & set(ranking[:k])) / len(relevant)


def reciprocal_rank(ranking: Sequence[str], qrels: Dict[str, int]) -> float:
    for i, d in enumerate(ranking, 1):
        if qrels.get(d, 0) > 0:
            return 1.0 / i
    return 0.0


def rrf(rankings: List[Sequence[str]], k: int = 60) -> List[str]:
    """Reciprocal rank fusion (Cormack et al., SIGIR 2009)."""
    score: Dict[str, float] = {}
    for r in rankings:
        for i, d in enumerate(r, 1):
            score[d] = score.get(d, 0.0) + 1.0 / (k + i)
    return sorted(score, key=lambda d: (-score[d], d))


def convex_fusion(a: Dict[str, float], b: Dict[str, float], alpha: float) -> List[str]:
    """Tổ hợp tuyến tính alpha*a + (1-alpha)*b sau min-max chuẩn hóa từng nhánh."""
    def norm(s: Dict[str, float]) -> Dict[str, float]:
        if not s:
            return {}
        lo, hi = min(s.values()), max(s.values())
        return {d: (v - lo) / (hi - lo) if hi > lo else 0.0 for d, v in s.items()}

    na, nb = norm(a), norm(b)
    docs = set(na) | set(nb)
    score = {d: alpha * na.get(d, 0.0) + (1 - alpha) * nb.get(d, 0.0) for d in docs}
    return sorted(score, key=lambda d: (-score[d], d))


def threshold_tradeoff(tags: Sequence[Tuple[float, bool]], tau: float) -> Dict[str, float]:
    """tags: (điểm tin cậy, thẻ đúng?). Thẻ có điểm >= tau được tự áp dụng.

    Trả về độ chính xác và độ phủ của thẻ tự áp dụng, và tỷ lệ thẻ vào hàng đợi duyệt.
    """
    n = len(tags)
    auto = [ok for s, ok in tags if s >= tau]
    correct_total = sum(1 for _, ok in tags if ok)
    return {
        "tau": tau,
        "auto_applied": len(auto),
        "precision": (sum(auto) / len(auto)) if auto else float("nan"),
        "coverage": (sum(auto) / correct_total) if correct_total else float("nan"),
        "review_fraction": (n - len(auto)) / n if n else float("nan"),
    }


def expected_calibration_error(tags: Sequence[Tuple[float, bool]], bins: int = 10) -> float:
    n = len(tags)
    if n == 0:
        return float("nan")
    ece = 0.0
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        members = [(s, ok) for s, ok in tags if lo <= s < hi or (b == bins - 1 and s == 1.0)]
        if members:
            conf = sum(s for s, _ in members) / len(members)
            acc = sum(ok for _, ok in members) / len(members)
            ece += len(members) / n * abs(conf - acc)
    return ece
