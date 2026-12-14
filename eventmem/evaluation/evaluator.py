"""Runs agents over generated episodes and aggregates metrics."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from eventmem.agents.base_agent import BaseAgent


class Evaluator:
    """Episode runner: feed observations to an agent, collect metrics."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.results: List[Dict[str, Any]] = []

    def run_episode(self, episode: Dict[str, Any], agent: BaseAgent) -> Dict[str, Any]:
        """Run one episode.

        TODO: launch ThorEnv, replay the observation phase, apply the
        episode's perturbations, run the query phase, and compute metrics.
        """
        raise NotImplementedError

    def run(self, episodes: List[Dict[str, Any]], agent: BaseAgent) -> Dict[str, Any]:
        self.results = [self.run_episode(ep, agent) for ep in episodes]
        return self.aggregate()

    def aggregate(self) -> Dict[str, Any]:
        """Average episode results into a summary dict."""
        raise NotImplementedError

    def save(self, path: str) -> None:
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(self.results, indent=2))
