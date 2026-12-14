"""Every module must import without AI2-THOR installed."""

import importlib

import pytest

MODULES = [
    "eventmem",
    "eventmem.env.observation",
    "eventmem.env.perturbation",
    "eventmem.env.thor_env",
    "eventmem.agents.base_agent",
    "eventmem.agents.no_memory",
    "eventmem.agents.last_seen",
    "eventmem.agents.periodic",
    "eventmem.memory.memory_bank",
    "eventmem.navigation.astar",
    "eventmem.navigation.exploration",
    "eventmem.evaluation.metrics",
    "eventmem.evaluation.evaluator",
]


@pytest.mark.parametrize("module", MODULES)
def test_import(module: str) -> None:
    importlib.import_module(module)
