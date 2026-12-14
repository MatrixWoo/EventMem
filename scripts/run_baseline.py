"""Run a baseline agent over generated episodes."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import yaml

AGENTS = {
    "no_memory": "eventmem.agents.no_memory:NoMemoryAgent",
    "last_seen": "eventmem.agents.last_seen:LastSeenAgent",
    "periodic": "eventmem.agents.periodic:PeriodicAgent",
}


def build_agent(name: str, config: dict):
    module_path, cls_name = AGENTS[name].split(":")
    module = __import__(module_path, fromlist=[cls_name])
    return getattr(module, cls_name)(config)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="configs/baseline.yaml")
    parser.add_argument("--agent", choices=sorted(AGENTS), required=True)
    parser.add_argument("--episodes", default=None, help="override episodes dir")
    args = parser.parse_args()

    with open(args.config) as f:
        config = yaml.safe_load(f)

    episodes_dir = Path(args.episodes or config["episodes"]["dir"])
    print(f"config:       {args.config}")
    print(f"agent:        {args.agent}")
    print(f"episodes dir: {episodes_dir.resolve()}")

    # TODO: load episode JSONs from ``episodes_dir``, build the agent with
    # its entry from config["agents"], run Evaluator, and save results to
    # config["evaluation"]["output_dir"].
    raise NotImplementedError("baseline runner not implemented yet")


if __name__ == "__main__":
    main()
