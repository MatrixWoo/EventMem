"""Baseline: no memory.

Ignores every past observation and re-explores the scene on each query.
This is the lower bound for event-memory performance.
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from eventmem.agents.base_agent import BaseAgent
from eventmem.env.observation import Observation
from eventmem.navigation.exploration import FrontierExplorer


class NoMemoryAgent(BaseAgent):
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.explorer: Optional[FrontierExplorer] = None

    def remember(self, observation: Observation) -> None:
        # Deliberately stores nothing.
        return None

    def act(self, observation: Observation) -> Dict[str, Any]:
        # TODO: initialise FrontierExplorer from the reachable grid and
        # return the next exploration action.
        raise NotImplementedError

    def reset(self) -> None:
        self.explorer = None
