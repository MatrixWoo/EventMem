"""Frontier-based exploration for memory-less baselines."""

from __future__ import annotations

from typing import Any, Dict, List, Set, Tuple

Point = Tuple[float, float]


class FrontierExplorer:
    """Walks to unseen reachable positions until it finds the goal.

    TODO: maintain an occupancy/frontier map and plan with
    :mod:`eventmem.navigation.astar`.
    """

    def __init__(self, reachable: List[Dict[str, float]]):
        self.reachable = reachable
        self.visited: Set[Point] = set()

    def mark_visited(self, position: Point) -> None:
        self.visited.add(position)

    def frontier(self) -> List[Point]:
        """Unvisited reachable positions."""
        return [
            (cell["x"], cell["z"])
            for cell in self.reachable
            if (cell["x"], cell["z"]) not in self.visited
        ]

    def next_action(self, position: Point, heading: float) -> Dict[str, Any]:
        """Return the next exploration action (``Rotate``/``MoveAhead``)."""
        raise NotImplementedError
