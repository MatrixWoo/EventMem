"""Episode-level metrics for EventMem."""

from __future__ import annotations

from typing import Dict, Sequence


def success(final_distance: float, threshold: float = 1.0) -> bool:
    """Success: the agent ends within ``threshold`` meters of the target."""
    return final_distance <= threshold


def spl(
    successes: Sequence[bool],
    shortest_paths: Sequence[float],
    paths_taken: Sequence[float],
) -> float:
    """Success weighted by path length (Anderson et al., 2018).

    SPL = mean_i [ success_i * (l_i / max(p_i, l_i)) ]
    """
    if not successes:
        return 0.0
    terms = [
        (1.0 if s else 0.0) * (l / max(p, l)) if max(p, l) > 0 else 0.0
        for s, l, p in zip(successes, shortest_paths, paths_taken)
    ]
    return sum(terms) / len(terms)


def memory_accuracy(predicted: Dict[str, str], ground_truth: Dict[str, str]) -> float:
    """Fraction of post-event object states reported correctly.

    ``predicted`` and ``ground_truth`` map object_id -> state string
    (e.g. a location id, or ``"On"/"Off"``).
    """
    if not ground_truth:
        return 0.0
    correct = sum(
        1 for obj_id, state in ground_truth.items() if predicted.get(obj_id) == state
    )
    return correct / len(ground_truth)
