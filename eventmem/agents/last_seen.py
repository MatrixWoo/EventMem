"""Baseline: remember the last observed state of every object."""

from __future__ import annotations

from typing import Any, Dict, Optional

from eventmem.agents.base_agent import BaseAgent
from eventmem.env.observation import Observation
from eventmem.memory.memory_bank import MemoryBank


class LastSeenAgent(BaseAgent):
    """Plans to the most recently observed position of the goal object.

    If the object was moved after it was last seen, the agent navigates to
    the stale position — exactly the failure mode EventMem measures.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.memory = MemoryBank()
        self.goal_object_id: Optional[str] = None

    def remember(self, observation: Observation) -> None:
        self.memory.update(observation.objects, timestamp=observation.step)

    def act(self, observation: Observation) -> Dict[str, Any]:
        # TODO: look up the goal in memory, plan with
        # eventmem.navigation.astar.astar, and convert the path to actions.
        raise NotImplementedError

    def reset(self) -> None:
        self.memory.clear()
        self.goal_object_id = None
