"""Agent interface shared by all EventMem baselines."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from eventmem.env.observation import Observation


class BaseAgent(ABC):
    """Observation -> memory -> action."""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}

    @abstractmethod
    def remember(self, observation: Observation) -> None:
        """Update internal memory from a new observation."""

    @abstractmethod
    def act(self, observation: Observation) -> Dict[str, Any]:
        """Choose the next action and return an AI2-THOR action dict."""

    def on_event(self, event_meta: Dict[str, Any]) -> None:
        """Hook called when the environment is perturbed (optional)."""

    def reset(self) -> None:
        """Clear all episode state."""
