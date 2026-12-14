"""Event definitions and application.

The perturbation is the *event* in EventMem: a change to the scene that
happens after the agent's observation phase and before the query phase.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class EventType(str, Enum):
    MOVE = "move"
    TOGGLE = "toggle"
    REMOVE = "remove"


@dataclass
class Perturbation:
    """A single scene change applied between observation and query."""

    event_type: EventType
    object_id: str
    # MOVE: target position on the navigation grid, e.g. {"x": 1.0, "z": -2.5}
    target_position: Optional[Dict[str, float]] = None
    # TOGGLE: target state, e.g. "On"/"Off" or "Open"/"Closed"
    target_state: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


def sample_perturbations(
    event: Any,
    event_types: List[EventType],
    num_events: int = 1,
    visible_only: bool = True,
    rng: Optional[random.Random] = None,
) -> List[Perturbation]:
    """Sample perturbations for the current scene state.

    Args:
        event: Current AI2-THOR event (source of object metadata).
        event_types: Which event types may be sampled.
        num_events: How many perturbations to sample.
        visible_only: Restrict candidates to objects visible to the agent.
        rng: Optional seeded generator for reproducibility.

    TODO: filter to manipulable objects, sample targets, and validate that
    the perturbed state is still reachable by the agent.
    """
    raise NotImplementedError


def apply_perturbations(
    controller: Any, perturbations: List[Perturbation]
) -> List[Dict[str, Any]]:
    """Apply ``perturbations`` and return the resulting event metadata."""
    raise NotImplementedError
