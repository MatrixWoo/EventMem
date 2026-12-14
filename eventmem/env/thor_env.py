"""AI2-THOR environment wrapper with a perturbation (event) hook."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional


@dataclass
class EnvConfig:
    platform: str = "CloudRendering"  # Local | CloudRendering | Docker
    scene: str = "FloorPlan1"
    width: int = 300
    height: int = 300
    grid_size: float = 0.25
    rotate_step_degrees: int = 90
    render_depth: bool = False


class ThorEnv:
    """Minimal wrapper around ``ai2thor.controller.Controller``.

    ``ai2thor`` is imported lazily so the rest of the package can be used
    (and tested) on machines without the simulator installed.
    """

    def __init__(self, config: Optional[EnvConfig] = None):
        self.config = config or EnvConfig()
        self.controller = None

    def start(self) -> "ThorEnv":
        from ai2thor.controller import Controller

        self.controller = Controller(
            agentMode="default",
            scene=self.config.scene,
            gridSize=self.config.grid_size,
            rotateStepDegrees=self.config.rotate_step_degrees,
            width=self.config.width,
            height=self.config.height,
            renderDepthImage=self.config.render_depth,
            platform=self.config.platform,
        )
        return self

    def reset(self, scene: Optional[str] = None) -> Any:
        """Reset the scene and return the initial AI2-THOR event."""
        if self.controller is None:
            raise RuntimeError("ThorEnv.start() must be called first")
        self.controller.reset(scene=scene or self.config.scene)
        return self.current_event()

    def step(self, action: str, **kwargs: Any) -> Any:
        """Execute one AI2-THOR action and return the resulting event."""
        if self.controller is None:
            raise RuntimeError("ThorEnv.start() must be called first")
        return self.controller.step(action=action, **kwargs)

    def current_event(self) -> Any:
        return self.controller.last_event

    def stop(self) -> None:
        if self.controller is not None:
            self.controller.stop()
            self.controller = None

    def __enter__(self) -> "ThorEnv":
        return self.start()

    def __exit__(self, *exc: Any) -> None:
        self.stop()
