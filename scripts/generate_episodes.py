"""Generate EventMem episodes: observation phase -> perturbation -> query."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import yaml


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="configs/baseline.yaml")
    parser.add_argument("--num-episodes", type=int, default=None)
    parser.add_argument("--output-dir", default=None)
    args = parser.parse_args()

    config_path = Path(args.config)
    with open(config_path) as f:
        config = yaml.safe_load(f)

    output_dir = Path(args.output_dir or config["episodes"]["dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    num_episodes = args.num_episodes or config["episodes"]["num_episodes"]

    print(f"config:       {config_path}")
    print(f"output dir:   {output_dir.resolve()}")
    print(f"num episodes: {num_episodes}")

    # TODO: for each episode:
    #   1. start ThorEnv on config["environment"]["scene"]
    #   2. run the observation phase and record object states
    #   3. sample perturbations and apply them
    #   4. record the query (goal object) and ground-truth state
    #   5. dump the episode JSON into ``output_dir``
    raise NotImplementedError("episode generation not implemented yet")


if __name__ == "__main__":
    main()
