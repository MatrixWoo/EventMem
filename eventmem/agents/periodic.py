"""Baseline: refresh the memory bank at fixed intervals."""

from __future__ import annotations

from typing import Any, Dict, Optional

from eventmem.agents.base_agent import BaseAgent
from eventmem.env.observation import Observation
from eventmem.memory.memory_bank import MemoryBank


class PeriodicAgent(BaseAgent):
    """Writes to memory only every ``interval_steps`` observations."""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.interval = int(self.config.get("interval_steps", 10))
        self.memory = MemoryBank()
        self._step = 0

    def remember(self, observation: Observation) -> None:
        self._step += 1
        if self._step % self.interval == 0:
            self.memory.update(observation.objects, timestamp=observation.step)

    def act(self, observation: Observation) -> Dict[str, Any]:
        # TODO: same planning routine as LastSeenAgent, but over a
        # snapshot refreshed only every ``interval`` steps.
        raise NotImplementedError

    def reset(self) -> None:
        self.memory.clear()
        self._step = 0
