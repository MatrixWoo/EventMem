"""A* path planning on the AI2-THOR navigation grid."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

Point = Tuple[float, float]


def astar(
    reachable: List[Dict[str, float]],
    start: Point,
    goal: Point,
    allow_diagonal: bool = False,
) -> Optional[List[Point]]:
    """Plan a shortest path between two reachable positions.

    Args:
        reachable: ``GetReachablePositions`` output: list of {"x", "z"} dicts.
        start: (x, z) start position (must be in ``reachable``).
        goal: (x, z) goal position (snapped to the nearest reachable cell).
        allow_diagonal: Whether diagonal moves are allowed.

    Returns:
        Ordered list of (x, z) waypoints including start and goal, or
        ``None`` if the goal is unreachable.

    TODO: build the grid index, snap ``start``/``goal`` to the nearest
    cell, and run A* with a Euclidean heuristic.
    """
    raise NotImplementedError


def path_to_actions(
    path: List[Point],
    heading: float,
    rotate_step_degrees: float = 90.0,
) -> List[Dict[str, Any]]:
    """Convert waypoints into AI2-THOR ``Rotate``/``MoveAhead`` actions."""
    raise NotImplementedError
