# EventMem

Event-centric memory benchmark for embodied agents in [AI2-THOR](https://ai2thor.allenai.org/).

EventMem tests whether an agent's memory of the world survives *events* —
changes applied to the scene after the agent has observed it. Agents are
scored on whether they act on the **current** state of the world, not a
stale snapshot from the observation phase.

## Episode structure

```
observation phase          event (perturbation)        query phase
┌──────────────────┐      ┌────────────────────┐      ┌───────────────────┐
│ agent explores   │  →   │ object moved /     │  →   │ agent is asked to │
│ scene, may store │      │ toggled / removed  │      │ reach a target;   │
│ object states    │      │ out of view        │      │ scored on state   │
└──────────────────┘      └────────────────────┘      └───────────────────┘
```

## Baselines

| Agent        | Memory strategy                                              |
| ------------ | ------------------------------------------------------------ |
| `no_memory`  | Stores nothing; re-explores on every query                    |
| `last_seen`  | Remembers the most recent observation of each object          |
| `periodic`   | Refreshes a memory bank every `interval_steps` observations   |

## Quick start

```bash
pip install -r requirements.txt
python scripts/smoke_test.py --skip-thor   # import check, no AI2-THOR needed
python scripts/smoke_test.py               # launches AI2-THOR (CloudRendering)
python scripts/generate_episodes.py --config configs/baseline.yaml
python scripts/run_baseline.py --config configs/baseline.yaml --agent last_seen
python -m pytest tests/
```

## Layout

```
EventMem/
├── configs/                 # YAML experiment configs
├── scripts/                 # entry points (smoke test, episode gen, evaluation)
├── eventmem/
│   ├── env/                 # AI2-THOR wrapper, observations, perturbations (events)
│   ├── agents/              # baseline agents
│   ├── memory/              # time-stamped memory bank
│   ├── navigation/          # A* and frontier exploration
│   └── evaluation/          # metrics and episode runner
├── data/episodes/           # generated episodes (JSON)
├── tests/                   # pytest suite
├── results/                 # evaluation outputs
└── notebooks/               # analysis notebooks
```

## Status

Scaffolding only — environment/agent interfaces are stubbed with
`NotImplementedError` and `TODO` markers. Deterministic pieces (memory
bank, metrics, frontier bookkeeping) are already implemented.
