"""Observation utilities.

An observation is the agent's view of the scene at one timestep:
the captured frame plus the set of objects the agent can currently see.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class ObjectView:
    """State of one object as seen by the agent."""

    object_id: str
    object_type: str
    position: Dict[str, float]  # {"x": ..., "y": ..., "z": ...}
    visible: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Observation:
    """Everything the agent perceives at one timestep."""

    step: int
    frame: Any = None  # RGB frame (numpy array or path)
    objects: List[ObjectView] = field(default_factory=list)


def extract_objects(event: Any) -> List[ObjectView]:
    """Convert an AI2-THOR ``event`` into ``ObjectView`` records.

    TODO: read ``event.metadata["objects"]``, keep objects whose
    ``visible`` flag is set, and copy position plus relevant state
    (isToggled / isOpen / parentReceptacles).
    """
    raise NotImplementedError


def object_in_view(event: Any, object_id: str, fov: float = 90.0) -> bool:
    """Check whether ``object_id`` falls inside the agent's field of view."""
    raise NotImplementedError
